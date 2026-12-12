# K 7.W.4 — silver -> gold. Run from kata-workspace/ (paths are relative).
# Metric definitions (from the kata prompt):
#   daily_sales_by_category: grain (order_date, region, product_category);
#     total_revenue = SUM(amount) WHERE status='completed'; order_count = COUNT(DISTINCT order_id) WHERE completed.
#   returns_rate: grain order_date; total_orders = completed + returned (pending excluded);
#     returned_orders = status 'returned'; returns_rate_pct = returned/total*100, 2 decimals.
import duckdb, os
import pandas as pd

os.makedirs("gold", exist_ok=True)
con = duckdb.connect()
S = "read_parquet('silver/transactions_clean.parquet')"

# Table 1. Rows are kept only for combos that have at least one completed order (WHERE, not FILTER).
con.execute(f"""
COPY (
  SELECT order_date, region, product_category,
         ROUND(SUM(amount), 2)        AS total_revenue,
         COUNT(DISTINCT order_id)     AS order_count
  FROM {S}
  WHERE status = 'completed'
  GROUP BY order_date, region, product_category
  ORDER BY order_date, region, product_category
) TO 'gold/daily_sales_by_category.parquet' (FORMAT PARQUET)
""")

# Table 2. One row per date that has any order; pending-only dates give total_orders = 0 -> NULLIF -> NULL,
# then COALESCE to 0.0 (kata step 4: no NULL for a date with zero returns).
con.execute(f"""
COPY (
  SELECT order_date,
         COUNT(*) FILTER (WHERE status IN ('completed','returned'))  AS total_orders,
         COUNT(*) FILTER (WHERE status = 'returned')                 AS returned_orders,
         COALESCE(ROUND(
           100.0 * COUNT(*) FILTER (WHERE status = 'returned')
           / NULLIF(COUNT(*) FILTER (WHERE status IN ('completed','returned')), 0), 2), 0.0) AS returns_rate_pct
  FROM {S}
  GROUP BY order_date
  ORDER BY order_date
) TO 'gold/returns_rate.parquet' (FORMAT PARQUET)
""")

G1 = "read_parquet('gold/daily_sales_by_category.parquet')"
G2 = "read_parquet('gold/returns_rate.parquet')"
q = lambda x: con.execute(x).fetchone()
print("silver rows                 ", q(f"SELECT count(*) FROM {S}")[0])
print("status counts (silver)      ", con.execute(f"SELECT status, count(*) FROM {S} GROUP BY 1 ORDER BY 1").fetchall())
print("negative amounts by status  ", con.execute(f"SELECT status, count(*) FROM {S} WHERE amount < 0 GROUP BY 1").fetchall())
print("daily_sales rows            ", q(f"SELECT count(*) FROM {G1}")[0])
print("grain total / unique combos ", q(f"SELECT count(*), count(DISTINCT (order_date, region, product_category)) FROM {G1}"))
print("returns_rate rows           ", q(f"SELECT count(*) FROM {G2}")[0])
print("returns_rate_pct min / max  ", q(f"SELECT min(returns_rate_pct), max(returns_rate_pct) FROM {G2}"))
print("NULL returns_rate_pct       ", q(f"SELECT count(*) FROM {G2} WHERE returns_rate_pct IS NULL")[0])
print("dates with zero returns     ", q(f"SELECT count(*) FROM {G2} WHERE returned_orders = 0")[0],
      "-> pct values", q(f"SELECT DISTINCT min(returns_rate_pct) FROM {G2} WHERE returned_orders = 0")[0])
print("dates with total_orders = 0 ", q(f"SELECT count(*) FROM {G2} WHERE total_orders = 0")[0])
print("sum revenue gold / silver-completed",
      q(f"SELECT round(sum(total_revenue),2) FROM {G1}")[0],
      q(f"SELECT round(sum(amount),2) FROM {S} WHERE status='completed'")[0])
print("sum order_count gold / silver-completed",
      q(f"SELECT sum(order_count) FROM {G1}")[0],
      q(f"SELECT count(*) FROM {S} WHERE status='completed'")[0])
print("negative total_revenue rows ", q(f"SELECT count(*) FROM {G1} WHERE total_revenue < 0")[0])

# Independent spot-check in pandas (not DuckDB): two dates, counted from silver by hand-style filter.
s = pd.read_parquet("silver/transactions_clean.parquet")
g2 = pd.read_parquet("gold/returns_rate.parquet")
dates = list(g2.loc[g2.returned_orders > 0].sort_values("total_orders", ascending=False).order_date.head(1)) \
      + list(g2.loc[g2.returned_orders == 0].order_date.head(1))
for d in dates:
    day = s[s.order_date == d]
    comp, ret, pend = (day.status == "completed").sum(), (day.status == "returned").sum(), (day.status == "pending").sum()
    exp = round(100 * ret / (comp + ret), 2) if comp + ret else 0.0
    row = g2[g2.order_date == d].iloc[0]
    print(f"spot {d}: completed={comp} returned={ret} pending={pend} expected_pct={exp} gold={row.returns_rate_pct} "
          f"total={row.total_orders} returned={row.returned_orders} {'OK' if exp == row.returns_rate_pct else 'MISMATCH'}")
