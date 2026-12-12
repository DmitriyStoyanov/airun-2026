"""Data-quality checks over the silver and gold layers (DuckDB).

Six checks: nulls, ranges, grain, rate bounds, reconciliation, coverage.
Results are printed and written to dq_results.json. Exits with status 1 if any check fails.
Run pipeline.py first.
"""

import json
import sys
from pathlib import Path

import duckdb

BASE = Path(__file__).resolve().parent
BRONZE = BASE / "bronze" / "course_events_bronze.parquet"
SILVER = BASE / "silver" / "course_events_silver.parquet"
GOLD_DAILY = BASE / "gold" / "daily_completions_by_category.parquet"
GOLD_DROPOUT = BASE / "gold" / "dropout_rate.parquet"
RESULTS_PATH = BASE / "dq_results.json"

CATEGORIES = {"Data", "Engineering", "Design", "Business", "Security"}
STATUSES = {"completed", "in_progress", "dropped"}
REQUIRED_SILVER_COLUMNS = [
    "event_id", "student_id", "event_date", "course_category",
    "completion_pct", "time_spent_minutes", "status",
]


def src(path: Path) -> str:
    return f"read_parquet('{path.as_posix()}')"


def scalar(con, sql: str):
    return con.execute(sql).fetchone()[0]


def run_checks(con) -> list[dict]:
    s, gd, gr, b = src(SILVER), src(GOLD_DAILY), src(GOLD_DROPOUT), src(BRONZE)
    results = []

    def record(name: str, description: str, metrics: dict, passed: bool) -> None:
        results.append({"check": name, "description": description, "metrics": metrics, "passed": bool(passed)})

    # 1. Nulls: no nulls in required silver columns, or in any gold column.
    null_counts = {c: scalar(con, f"SELECT count(*) FROM {s} WHERE {c} IS NULL") for c in REQUIRED_SILVER_COLUMNS}
    gold_nulls = {
        "gold_daily": scalar(con, f"SELECT count(*) FROM {gd} WHERE event_date IS NULL OR course_category IS NULL OR avg_completion_pct IS NULL OR completion_count IS NULL"),
        "gold_dropout": scalar(con, f"SELECT count(*) FROM {gr} WHERE event_date IS NULL OR total_enrollments IS NULL OR dropped_count IS NULL OR dropout_rate_pct IS NULL"),
    }
    record(
        "1_nulls",
        "No nulls in required silver columns or any gold column",
        {"silver_null_counts": null_counts, "gold_null_counts": gold_nulls},
        all(v == 0 for v in null_counts.values()) and all(v == 0 for v in gold_nulls.values()),
    )

    # 2. Ranges: numeric bounds and allowed domains.
    range_violations = {
        "completion_pct_outside_0_100": scalar(con, f"SELECT count(*) FROM {s} WHERE completion_pct < 0 OR completion_pct > 100"),
        "time_spent_outside_10_480": scalar(con, f"SELECT count(*) FROM {s} WHERE time_spent_minutes NOT BETWEEN 10 AND 480"),
        "student_id_outside_1000_9999": scalar(con, f"SELECT count(*) FROM {s} WHERE student_id NOT BETWEEN 1000 AND 9999"),
        "event_id_bad_format": scalar(con, f"SELECT count(*) FROM {s} WHERE NOT regexp_matches(event_id, '^EVT-[0-9]{{5}}$')"),
        "category_not_in_domain": scalar(con, f"SELECT count(*) FROM {s} WHERE course_category NOT IN ({', '.join(repr(c) for c in sorted(CATEGORIES))})"),
        "status_not_in_domain": scalar(con, f"SELECT count(*) FROM {s} WHERE status NOT IN ({', '.join(repr(x) for x in sorted(STATUSES))})"),
    }
    record(
        "2_ranges",
        "completion_pct 0-100, time_spent 10-480, student_id 1000-9999, event_id format, category and status domains",
        range_violations,
        all(v == 0 for v in range_violations.values()),
    )

    # 3. Grain: one row per event_id in silver; one row per (event_date, category) in gold_daily; one per event_date in gold_dropout.
    grain = {
        "silver_dup_event_id_rows": scalar(con, f"SELECT count(*) - count(DISTINCT event_id) FROM {s}"),
        "gold_daily_dup_keys": scalar(con, f"SELECT count(*) - count(DISTINCT (event_date, course_category)) FROM {gd}"),
        "gold_dropout_dup_keys": scalar(con, f"SELECT count(*) - count(DISTINCT event_date) FROM {gr}"),
    }
    record(
        "3_grain",
        "silver unique on event_id; gold_daily unique on (event_date, course_category); gold_dropout unique on event_date",
        grain,
        all(v == 0 for v in grain.values()),
    )

    # 4. Rate bounds: rates in [0, 100], recomputed rate matches stored rate, dropped <= total.
    rate = {
        "dropout_rate_outside_0_100": scalar(con, f"SELECT count(*) FROM {gr} WHERE dropout_rate_pct NOT BETWEEN 0 AND 100"),
        "avg_completion_outside_0_100": scalar(con, f"SELECT count(*) FROM {gd} WHERE avg_completion_pct NOT BETWEEN 0 AND 100"),
        "dropped_gt_total": scalar(con, f"SELECT count(*) FROM {gr} WHERE dropped_count > total_enrollments OR total_enrollments <= 0"),
        "dropout_rate_mismatch_gt_0_01": scalar(
            con,
            f"SELECT count(*) FROM {gr} WHERE abs(dropout_rate_pct - 100.0 * dropped_count / total_enrollments) > 0.01",
        ),
    }
    record(
        "4_rate_bounds",
        "dropout_rate_pct and avg_completion_pct within [0, 100]; dropped_count <= total_enrollments; rate recomputes",
        rate,
        all(v == 0 for v in rate.values()),
    )

    # 5. Reconciliation: gold totals tie back to silver, and silver ties back to bronze.
    bronze_rows = scalar(con, f"SELECT count(*) FROM {b}")
    silver_rows = scalar(con, f"SELECT count(*) FROM {s}")
    recon = {
        "bronze_rows": bronze_rows,
        "silver_rows": silver_rows,
        "bronze_minus_silver_explained_by_dups_and_nulls": bronze_rows - silver_rows
        - (bronze_rows - scalar(con, f"SELECT count(DISTINCT event_id) FROM {b}"))
        - scalar(con, f"SELECT count(DISTINCT event_id) FROM {b} WHERE completion_pct IS NULL"),
        "gold_dropout_enrollments_minus_silver": scalar(con, f"SELECT sum(total_enrollments) FROM {gr}") - silver_rows,
        "gold_dropout_dropped_minus_silver": scalar(con, f"SELECT sum(dropped_count) FROM {gr}") - scalar(con, f"SELECT count(*) FROM {s} WHERE status = 'dropped'"),
        "gold_daily_completed_minus_silver": scalar(con, f"SELECT sum(completion_count) FROM {gd}") - scalar(con, f"SELECT count(*) FROM {s} WHERE status = 'completed'"),
    }
    record(
        "5_reconciliation",
        "bronze - silver = duplicates + null-dropped; gold totals equal silver totals",
        recon,
        all(recon[k] == 0 for k in recon if k not in ("bronze_rows", "silver_rows")),
    )

    # 6. Coverage: every category and status appears; every silver day has a dropout row and vice versa; date span matches.
    cov_cats = {r[0] for r in con.execute(f"SELECT DISTINCT course_category FROM {s}").fetchall()}
    cov_cats_gold = {r[0] for r in con.execute(f"SELECT DISTINCT course_category FROM {gd}").fetchall()}
    cov_status = {r[0] for r in con.execute(f"SELECT DISTINCT status FROM {s}").fetchall()}
    silver_days = {r[0] for r in con.execute(f"SELECT DISTINCT event_date FROM {s}").fetchall()}
    gold_days = {r[0] for r in con.execute(f"SELECT event_date FROM {gr}").fetchall()}
    span_silver = con.execute(f"SELECT min(event_date), max(event_date) FROM {s}").fetchone()
    span_gold = con.execute(f"SELECT min(event_date), max(event_date) FROM {gr}").fetchone()
    coverage = {
        "missing_categories_silver": sorted(CATEGORIES - cov_cats),
        "missing_categories_gold": sorted(CATEGORIES - cov_cats_gold),
        "missing_statuses": sorted(STATUSES - cov_status),
        "silver_days_without_dropout_row": len(silver_days - gold_days),
        "dropout_rows_without_silver_day": len(gold_days - silver_days),
        "silver_date_span": [str(x) for x in span_silver],
        "gold_date_span": [str(x) for x in span_gold],
    }
    record(
        "6_coverage",
        "all categories and statuses present; silver and gold_dropout cover the same days and date span",
        coverage,
        not coverage["missing_categories_silver"]
        and not coverage["missing_categories_gold"]
        and not coverage["missing_statuses"]
        and coverage["silver_days_without_dropout_row"] == 0
        and coverage["dropout_rows_without_silver_day"] == 0
        and span_silver == span_gold,
    )

    return results


def main() -> int:
    con = duckdb.connect()
    results = run_checks(con)

    print("Data-quality checks")
    for r in results:
        print(f"  [{'PASS' if r['passed'] else 'FAIL'}] {r['check']}: {r['description']}")
        for k, v in r["metrics"].items():
            print(f"        {k}: {v}")

    RESULTS_PATH.write_text(json.dumps(results, indent=2, default=str), encoding="utf-8")
    failed = [r["check"] for r in results if not r["passed"]]
    print(f"{len(results) - len(failed)}/{len(results)} checks passed. Results: {RESULTS_PATH}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
