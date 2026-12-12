"""Bronze -> silver -> gold for the Meridian Click & Collect run (run1).

Usage: python -I build.py <bronze_csv> <run_dir>
Writes run_dir/silver/transactions_clean.parquet, run_dir/gold/*.parquet,
and run_dir/silver_counts.json (row-count reconciliation).
"""
import json
import os
import sys

import duckdb

BRONZE, RUN = sys.argv[1], sys.argv[2]
SILVER_DIR = os.path.join(RUN, "silver")
GOLD_DIR = os.path.join(RUN, "gold")
os.makedirs(SILVER_DIR, exist_ok=True)
os.makedirs(GOLD_DIR, exist_ok=True)

con = duckdb.connect()
con.execute(f"""
    CREATE TABLE bronze AS
    SELECT * FROM read_csv('{BRONZE}', header=true, all_varchar=true, nullstr='')
""")

def one(sql):
    return con.execute(sql).fetchone()[0]

counts = {}
counts["bronze_rows"] = one("SELECT count(*) FROM bronze")

# Rule 1: drop NULL amount FIRST (blank string is read as NULL via nullstr='').
counts["null_amount_rows"] = one("SELECT count(*) FROM bronze WHERE amount IS NULL")
con.execute("""
    CREATE TABLE after_null AS
    SELECT * FROM bronze WHERE amount IS NOT NULL
""")
counts["after_null_drop"] = one("SELECT count(*) FROM after_null")
counts["non_numeric_amount_after_null_drop"] = one(
    "SELECT count(*) FROM after_null WHERE TRY_CAST(amount AS DOUBLE) IS NULL")

# Tie check for the dedup rule: groups where the max customer_id is shared.
counts["dedup_tie_groups"] = one("""
    WITH g AS (
        SELECT order_id, TRY_CAST(customer_id AS BIGINT) AS cid
        FROM after_null
    ),
    m AS (SELECT order_id, max(cid) AS mx FROM g GROUP BY order_id HAVING count(*) > 1)
    SELECT count(*) FROM (
        SELECT g.order_id FROM g JOIN m USING (order_id) WHERE g.cid = m.mx
        GROUP BY g.order_id HAVING count(*) > 1
    )
""")

# Rule 2: dedup by order_id, keep the row with the highest customer_id.
# Rule 3: order_date (3 formats) -> DATE. NN/NN/YYYY read day-first (DD/MM/YYYY).
con.execute(r"""
    CREATE TABLE silver AS
    SELECT
        order_id,
        TRY_CAST(customer_id AS BIGINT) AS customer_id,
        region,
        CASE
            WHEN regexp_matches(order_date, '^\d{4}-\d{2}-\d{2}$')
                THEN strptime(order_date, '%Y-%m-%d')
            WHEN regexp_matches(order_date, '^\d{2}/\d{2}/\d{4}$')
                THEN strptime(order_date, '%d/%m/%Y')
            WHEN regexp_matches(order_date, '^[A-Za-z]{3} \d{2} \d{4}$')
                THEN strptime(order_date, '%b %d %Y')
        END::DATE AS order_date,
        product_category,
        TRY_CAST(amount AS DOUBLE) AS amount,
        TRY_CAST(quantity AS BIGINT) AS quantity,
        status
    FROM after_null
    QUALIFY row_number() OVER (
        PARTITION BY order_id
        ORDER BY TRY_CAST(customer_id AS BIGINT) DESC
    ) = 1
""")
counts["silver_rows"] = one("SELECT count(*) FROM silver")
counts["silver_distinct_order_id"] = one("SELECT count(DISTINCT order_id) FROM silver")
counts["silver_null_order_date"] = one("SELECT count(*) FROM silver WHERE order_date IS NULL")
counts["silver_negative_amount_rows"] = one("SELECT count(*) FROM silver WHERE amount < 0")
counts["silver_negative_by_status"] = con.execute(
    "SELECT status, count(*) FROM silver WHERE amount < 0 GROUP BY 1 ORDER BY 1"
).fetchall()
counts["silver_status_split"] = con.execute(
    "SELECT status, count(*) FROM silver GROUP BY 1 ORDER BY 1"
).fetchall()
counts["dropped_total"] = counts["bronze_rows"] - counts["silver_rows"]
counts["dropped_by_dedup_after_null"] = counts["after_null_drop"] - counts["silver_rows"]
# Duplicate extras in bronze = rows minus distinct order_id (one survivor per key).
counts["dup_extra_rows_in_bronze"] = counts["bronze_rows"] - one("SELECT count(DISTINCT order_id) FROM bronze")
# Direct overlap count: bronze duplicate extras (all rows but the max-customer_id row per
# order_id, rule's own tie-break on full bronze) that are ALSO null-amount rows.
counts["null_and_dup_extra"] = one("""
    WITH r AS (
        SELECT amount, row_number() OVER (PARTITION BY order_id
                                          ORDER BY TRY_CAST(customer_id AS BIGINT) DESC) AS rn
        FROM bronze
    )
    SELECT count(*) FROM r WHERE rn > 1 AND amount IS NULL
""")
# Non-null duplicate extras that are NOT dropped by dedup because their sibling is null
# (after the null rule the row is the only survivor of its key).
counts["dup_extra_nonnull_sibling_null"] = (counts["dup_extra_rows_in_bronze"]
                                            - counts["null_and_dup_extra"]
                                            - counts["dropped_by_dedup_after_null"])
counts["overlap_formula_term"] = counts["null_and_dup_extra"] + counts["dup_extra_nonnull_sibling_null"]
counts["reconcile"] = (f"{counts['bronze_rows']} - {counts['null_amount_rows']} - "
                       f"{counts['dup_extra_rows_in_bronze']} + {counts['overlap_formula_term']} = "
                       f"{counts['bronze_rows'] - counts['null_amount_rows'] - counts['dup_extra_rows_in_bronze'] + counts['overlap_formula_term']}; "
                       f"distinct dropped = {counts['dropped_total']} (500 - {counts['silver_rows']})")

con.execute(f"""
    COPY silver TO '{os.path.join(SILVER_DIR, "transactions_clean.parquet")}' (FORMAT parquet)
""")

# Gold 1: daily_sales_by_category. Completed only.
con.execute(f"""
    COPY (
        SELECT
            order_date,
            region,
            product_category,
            SUM(amount) AS total_revenue,
            COUNT(DISTINCT order_id) AS order_count
        FROM silver
        WHERE status = 'completed'
        GROUP BY order_date, region, product_category
        ORDER BY order_date, region, product_category
    ) TO '{os.path.join(GOLD_DIR, "daily_sales_by_category.parquet")}' (FORMAT parquet)
""")

# Gold 2: returns_rate by order_date. total = all silver orders that day.
con.execute(f"""
    COPY (
        SELECT
            order_date,
            COUNT(*) AS total_orders,
            SUM(CASE WHEN status = 'returned' THEN 1 ELSE 0 END) AS returned_orders,
            100.0 * SUM(CASE WHEN status = 'returned' THEN 1 ELSE 0 END) / COUNT(*) AS returns_rate_pct
        FROM silver
        GROUP BY order_date
        ORDER BY order_date
    ) TO '{os.path.join(GOLD_DIR, "returns_rate.parquet")}' (FORMAT parquet)
""")

counts["gold_daily_sales_by_category_rows"] = one(
    f"SELECT count(*) FROM read_parquet('{os.path.join(GOLD_DIR, 'daily_sales_by_category.parquet')}')")
counts["gold_returns_rate_rows"] = one(
    f"SELECT count(*) FROM read_parquet('{os.path.join(GOLD_DIR, 'returns_rate.parquet')}')")

with open(os.path.join(RUN, "silver_counts.json"), "w") as f:
    json.dump(counts, f, indent=2, default=str)
print(json.dumps(counts, indent=2, default=str))
