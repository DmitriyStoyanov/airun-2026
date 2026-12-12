# K 7.W.3 — bronze -> silver. Run from kata-workspace/ (paths are relative).
# Profile baseline (K 7.W.2): rows 500, null amount 25, duplicate order_id rows 15 (15 ids x2), negatives 10.
# Rules (from the kata prompt): drop NULL amount FIRST; dates -> DATE (day-first for NN/NN/YYYY);
# dedup by order_id keeping the highest customer_id; keep negative amounts (returns).
import duckdb, os
os.makedirs("silver", exist_ok=True)
con = duckdb.connect()
con.execute("""
COPY (
  WITH raw AS (
    SELECT * FROM read_csv('bronze/transactions_raw.csv', header=true, all_varchar=true)
  ),
  typed AS (
    SELECT order_id, CAST(customer_id AS INTEGER) AS customer_id, region,
           COALESCE(TRY_STRPTIME(order_date, '%Y-%m-%d'),
                    TRY_STRPTIME(order_date, '%d/%m/%Y'),
                    TRY_STRPTIME(order_date, '%b %d %Y'))::DATE AS order_date,
           product_category, CAST(amount AS DOUBLE) AS amount,
           CAST(quantity AS INTEGER) AS quantity, status
    FROM raw
    WHERE amount IS NOT NULL
  ),
  ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY customer_id DESC) AS rn FROM typed
  )
  SELECT * EXCLUDE (rn) FROM ranked WHERE rn = 1
) TO 'silver/transactions_clean.parquet' (FORMAT PARQUET)
""")
s = "read_parquet('silver/transactions_clean.parquet')"
q = lambda x: con.execute(x).fetchone()[0]
bronze = q("SELECT count(*) FROM read_csv('bronze/transactions_raw.csv', header=true, all_varchar=true)")
silver = q(f"SELECT count(*) FROM {s}")
print("bronze rows        ", bronze)
print("silver rows        ", silver)
print("null amount        ", q(f"SELECT count(*) FROM {s} WHERE amount IS NULL"))
print("null order_date    ", q(f"SELECT count(*) FROM {s} WHERE order_date IS NULL"))
print("duplicate order_id ", q(f"SELECT count(*) - count(DISTINCT order_id) FROM {s}"))
print("negative amounts   ", q(f"SELECT count(*) FROM {s} WHERE amount < 0"))
print("order_date type    ", con.execute(f"SELECT typeof(order_date) FROM {s} LIMIT 1").fetchone()[0])
print("date range         ", con.execute(f"SELECT min(order_date), max(order_date) FROM {s}").fetchone())
nulls = q("SELECT count(*) FROM read_csv('bronze/transactions_raw.csv', header=true, all_varchar=true) WHERE amount IS NULL")
# rows removed by dedup AFTER the null filter
after_null = bronze - nulls
print("expected (naive 500-25-15) ", bronze - nulls - 15)
print("expected (null first, then dedup) ", after_null - q(f"""SELECT count(*) - count(DISTINCT order_id) FROM read_csv('bronze/transactions_raw.csv', header=true, all_varchar=true) WHERE amount IS NOT NULL"""))
