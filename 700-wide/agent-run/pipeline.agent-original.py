"""Bronze -> silver -> gold pipeline, DuckDB throughout.

  raw/course_events_raw.csv  --(land as-is)-->  bronze/course_events_bronze.parquet
  bronze  --(parse dates, cast types, dedupe on event_id, drop nulls)-->  silver/course_events_silver.parquet
  silver  --(aggregate)-->  gold/daily_completions_by_category.parquet
                            gold/dropout_rate.parquet

Each layer reads the previous layer's parquet file, and row counts are verified
against independent counts after every layer. Any mismatch raises AssertionError.
Run generate.py first.
"""

import csv
from pathlib import Path

import duckdb

BASE = Path(__file__).resolve().parent
RAW = BASE / "raw" / "course_events_raw.csv"
BRONZE = BASE / "bronze" / "course_events_bronze.parquet"
SILVER = BASE / "silver" / "course_events_silver.parquet"
GOLD_DAILY = BASE / "gold" / "daily_completions_by_category.parquet"
GOLD_DROPOUT = BASE / "gold" / "dropout_rate.parquet"


def lit(path: Path) -> str:
    """SQL string literal for a file path."""
    return "'" + path.as_posix().replace("'", "''") + "'"


def scalar(con, sql: str):
    return con.execute(sql).fetchone()[0]


def verify(label: str, actual, expected) -> None:
    ok = actual == expected
    print(f"  [{'OK' if ok else 'FAIL'}] {label}: actual={actual} expected={expected}")
    if not ok:
        raise AssertionError(f"{label}: actual={actual}, expected={expected}")


def bronze(con) -> None:
    print("[bronze] land raw CSV as-is (every column VARCHAR, no cleaning)")
    con.execute(
        f"""
        CREATE OR REPLACE TABLE bronze_raw AS
        SELECT * FROM read_csv({lit(RAW)}, header = true, all_varchar = true)
        """
    )
    con.execute(f"COPY bronze_raw TO {lit(BRONZE)} (FORMAT PARQUET)")

    with RAW.open(newline="", encoding="utf-8") as f:
        raw_rows = sum(1 for _ in csv.reader(f)) - 1  # minus header
    verify("bronze rows == raw CSV data rows", scalar(con, f"SELECT count(*) FROM read_parquet({lit(BRONZE)})"), raw_rows)


SILVER_TYPED_SQL = """
CREATE OR REPLACE TABLE silver_typed AS
WITH cleaned AS (
    SELECT
        trim(event_id)                AS event_id,
        TRY_CAST(trim(student_id) AS INTEGER)            AS student_id,
        trim(event_date)              AS event_date_raw,
        trim(course_category)         AS course_category,
        TRY_CAST(trim(completion_pct) AS DOUBLE)         AS completion_pct,
        TRY_CAST(trim(time_spent_minutes) AS INTEGER)    AS time_spent_minutes,
        lower(trim(status))           AS status
    FROM read_parquet(?)
),
dated AS (
    SELECT
        * EXCLUDE (event_date_raw),
        CASE
            WHEN regexp_matches(event_date_raw, '^[0-9]{4}-[0-9]{2}-[0-9]{2}$')
                THEN strptime(event_date_raw, '%Y-%m-%d')
            WHEN regexp_matches(event_date_raw, '^[0-9]{2}/[0-9]{2}/[0-9]{4}$')
                THEN strptime(event_date_raw, '%m/%d/%Y')
            WHEN regexp_matches(event_date_raw, '^[A-Za-z]+ [0-9]{2} [0-9]{4}$')
                THEN strptime(event_date_raw, '%B %d %Y')
        END::DATE AS event_date
    FROM cleaned
)
SELECT * FROM dated
"""

# Exact duplicates share event_id and every other column, so keeping any one row is safe.
# The pipeline verifies that duplicates really are identical before relying on this.
SILVER_DEDUP_SQL = """
CREATE OR REPLACE TABLE silver_dedup AS
SELECT DISTINCT ON (event_id) *
FROM silver_typed
ORDER BY event_id
"""

SILVER_SQL = """
CREATE OR REPLACE TABLE silver AS
SELECT *
FROM silver_dedup
WHERE event_id IS NOT NULL
  AND student_id IS NOT NULL
  AND event_date IS NOT NULL
  AND course_category IS NOT NULL
  AND completion_pct IS NOT NULL
  AND time_spent_minutes IS NOT NULL
  AND status IS NOT NULL
"""


def silver(con) -> None:
    print("[silver] parse mixed dates, cast types, dedupe on event_id, drop rows with nulls")
    con.execute(SILVER_TYPED_SQL, [BRONZE.as_posix()])

    bronze_src = f"read_parquet({lit(BRONZE)})"
    typed_rows = scalar(con, "SELECT count(*) FROM silver_typed")
    verify("silver_typed rows == bronze rows", typed_rows, scalar(con, f"SELECT count(*) FROM {bronze_src}"))
    verify(
        "unparseable event_date values",
        scalar(con, "SELECT count(*) FROM silver_typed WHERE event_date IS NULL"),
        0,
    )

    # Duplicates must be exact copies for the DISTINCT ON choice to be safe.
    conflicting = scalar(
        con,
        """
        SELECT count(*) FROM (
            SELECT event_id FROM silver_typed
            GROUP BY event_id
            HAVING count(DISTINCT (student_id, event_date, course_category, completion_pct,
                                   time_spent_minutes, status)) > 1
        )
        """,
    )
    verify("event_ids whose duplicate rows disagree", conflicting, 0)

    con.execute(SILVER_DEDUP_SQL)
    distinct_ids = scalar(con, f"SELECT count(DISTINCT event_id) FROM {bronze_src}")
    verify("silver_dedup rows == distinct event_id in bronze", scalar(con, "SELECT count(*) FROM silver_dedup"), distinct_ids)

    con.execute(SILVER_SQL)
    expected_silver = scalar(
        con,
        f"SELECT count(DISTINCT event_id) FROM {bronze_src} WHERE completion_pct IS NOT NULL",
    )
    null_dropped = scalar(con, "SELECT count(*) FROM silver_dedup WHERE completion_pct IS NULL")
    print(f"  dropped after dedup for null completion_pct: {null_dropped}")
    verify("silver rows == distinct events with non-null completion_pct", scalar(con, "SELECT count(*) FROM silver"), expected_silver)
    verify(
        "reconciliation: bronze = silver + duplicates removed + null-dropped",
        scalar(con, f"SELECT count(*) FROM {bronze_src}"),
        scalar(con, "SELECT count(*) FROM silver") + (typed_rows - distinct_ids) + null_dropped,
    )

    con.execute(f"COPY silver TO {lit(SILVER)} (FORMAT PARQUET)")
    verify("silver parquet rows == silver table rows", scalar(con, f"SELECT count(*) FROM read_parquet({lit(SILVER)})"), scalar(con, "SELECT count(*) FROM silver"))


GOLD_DAILY_SQL = """
CREATE OR REPLACE TABLE gold_daily AS
SELECT
    event_date,
    course_category,
    ROUND(AVG(completion_pct), 2)                      AS avg_completion_pct,
    COUNT(*) FILTER (WHERE status = 'completed')       AS completion_count
FROM read_parquet(?)
GROUP BY event_date, course_category
ORDER BY event_date, course_category
"""

# total_enrollments follows the spec literally: completed + in_progress + dropped.
GOLD_DROPOUT_SQL = """
CREATE OR REPLACE TABLE gold_dropout AS
SELECT
    event_date,
    COUNT(*) FILTER (WHERE status IN ('completed', 'in_progress', 'dropped')) AS total_enrollments,
    COUNT(*) FILTER (WHERE status = 'dropped')                               AS dropped_count,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE status = 'dropped')
        / NULLIF(COUNT(*) FILTER (WHERE status IN ('completed', 'in_progress', 'dropped')), 0),
        2
    )                                                                        AS dropout_rate_pct
FROM read_parquet(?)
GROUP BY event_date
ORDER BY event_date
"""


def gold(con) -> None:
    print("[gold] aggregate to business metrics")
    con.execute(GOLD_DAILY_SQL, [SILVER.as_posix()])
    con.execute(GOLD_DROPOUT_SQL, [SILVER.as_posix()])
    con.execute(f"COPY gold_daily TO {lit(GOLD_DAILY)} (FORMAT PARQUET)")
    con.execute(f"COPY gold_dropout TO {lit(GOLD_DROPOUT)} (FORMAT PARQUET)")

    silver_src = f"read_parquet({lit(SILVER)})"
    silver_rows = scalar(con, f"SELECT count(*) FROM {silver_src}")
    completed = scalar(con, f"SELECT count(*) FROM {silver_src} WHERE status = 'completed'")
    dropped = scalar(con, f"SELECT count(*) FROM {silver_src} WHERE status = 'dropped'")
    silver_days = scalar(con, f"SELECT count(DISTINCT event_date) FROM {silver_src}")
    silver_daily_groups = scalar(con, f"SELECT count(*) FROM (SELECT DISTINCT event_date, course_category FROM {silver_src})")

    verify("gold_daily rows == distinct (event_date, category) in silver", scalar(con, f"SELECT count(*) FROM read_parquet({lit(GOLD_DAILY)})"), silver_daily_groups)
    verify("gold_daily sum(completion_count) == completed events in silver", scalar(con, f"SELECT sum(completion_count) FROM read_parquet({lit(GOLD_DAILY)})"), completed)
    verify("gold_dropout rows == distinct event_date in silver", scalar(con, f"SELECT count(*) FROM read_parquet({lit(GOLD_DROPOUT)})"), silver_days)
    verify("gold_dropout sum(total_enrollments) == silver rows", scalar(con, f"SELECT sum(total_enrollments) FROM read_parquet({lit(GOLD_DROPOUT)})"), silver_rows)
    verify("gold_dropout sum(dropped_count) == dropped events in silver", scalar(con, f"SELECT sum(dropped_count) FROM read_parquet({lit(GOLD_DROPOUT)})"), dropped)


def main() -> None:
    for folder in (BRONZE.parent, SILVER.parent, GOLD_DAILY.parent):
        folder.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect()  # in-memory; each layer is persisted as parquet
    bronze(con)
    silver(con)
    gold(con)

    print("Row counts per layer:")
    for label, path in [
        ("bronze", BRONZE),
        ("silver", SILVER),
        ("gold.daily_completions_by_category", GOLD_DAILY),
        ("gold.dropout_rate", GOLD_DROPOUT),
    ]:
        print(f"  {label:38s} {scalar(con, f'SELECT count(*) FROM read_parquet({lit(path)})')}")


if __name__ == "__main__":
    main()
