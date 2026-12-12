# K 7.W.5 — DQ checks on gold. Run from kata-workspace/ (paths are relative).
# Rules are the 8 from the kata prompt, unchanged. Tables are loaded into ONE in-memory connection
# (kata Tip 1: the checks must query the same table the bad row is inserted into, not the parquet on disk).
import duckdb

con = duckdb.connect()
con.execute("CREATE TABLE gold_sales   AS SELECT * FROM read_parquet('gold/daily_sales_by_category.parquet')")
con.execute("CREATE TABLE gold_returns AS SELECT * FROM read_parquet('gold/returns_rate.parquet')")


def check(name, where_bad, table):
    """PASS if no row matches the violation predicate; else FAIL with count + up to 3 examples."""
    bad = con.execute(f"SELECT count(*) FROM {table} WHERE {where_bad}").fetchone()[0]
    if bad == 0:
        print(f"PASS  {name}")
        return True
    ex = con.execute(f"SELECT * FROM {table} WHERE {where_bad} LIMIT 3").fetchall()
    print(f"FAIL  {name} — {bad} failing rows, e.g. {ex}")
    return False


def run_all_checks():
    results = [
        check("1. no null order_date/region/product_category (sales)",
              "order_date IS NULL OR region IS NULL OR product_category IS NULL", "gold_sales"),
        check("2. total_revenue > 0 (sales)", "total_revenue IS NULL OR total_revenue <= 0", "gold_sales"),
        check("3. order_count > 0 (sales)", "order_count IS NULL OR order_count <= 0", "gold_sales"),
        check("4. no duplicate (order_date, region, product_category) (sales)",
              "(order_date, region, product_category) IN ("
              "SELECT (order_date, region, product_category) FROM gold_sales "
              "GROUP BY order_date, region, product_category HAVING count(*) > 1)", "gold_sales"),
        check("5. no null order_date (returns)", "order_date IS NULL", "gold_returns"),
        check("6. returns_rate_pct in [0, 100] (returns)",
              "returns_rate_pct IS NULL OR returns_rate_pct < 0 OR returns_rate_pct > 100", "gold_returns"),
        check("7. returned_orders <= total_orders (returns)", "returned_orders > total_orders", "gold_returns"),
    ]
    # 8. date range spans at least 30 days (table-level rule, not row-level)
    span = con.execute("SELECT date_diff('day', min(order_date), max(order_date)) FROM gold_returns").fetchone()[0]
    ok8 = span is not None and span >= 30
    print(("PASS" if ok8 else "FAIL") + f"  8. order_date range >= 30 days (returns) — span = {span} days")
    results.append(ok8)
    n = sum(results)
    print(f"{n}/8 checks passed")
    return n


if __name__ == "__main__":
    print("=== A. clean gold (baseline: 7/8, check 2 fails on pre-existing negatives) ===")
    run_all_checks()
    print("\n=== B. kata bad row (-999.99): check 2 is already red, so nothing observable changes ===")
    con.execute("INSERT INTO gold_sales SELECT DATE '2024-01-01', 'North', 'Electronics', -999.99, 5")
    run_all_checks()
    con.execute("DELETE FROM gold_sales WHERE total_revenue = -999.99")
    print("\n=== C. break-and-verify on check 3: inject order_count = 0 (unique key, positive revenue) ===")
    con.execute("INSERT INTO gold_sales SELECT DATE '2024-01-01', 'ZZ-test', 'Electronics', 100.0, 0")
    run_all_checks()
    print("\n=== D. remove the bad row: back to baseline ===")
    con.execute("DELETE FROM gold_sales WHERE region = 'ZZ-test'")
    run_all_checks()
