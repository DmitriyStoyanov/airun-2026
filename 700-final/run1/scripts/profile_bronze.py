import sys
import duckdb

CSV = sys.argv[1]
con = duckdb.connect()
con.execute(f"""
    CREATE TABLE bronze AS
    SELECT * FROM read_csv('{CSV}', header=true, all_varchar=true, nullstr='')
""")

def one(sql):
    return con.execute(sql).fetchone()

def rows(sql):
    return con.execute(sql).fetchall()

print("bronze rows:", one("SELECT count(*) FROM bronze")[0])
print("distinct order_id:", one("SELECT count(DISTINCT order_id) FROM bronze")[0])
print()
print("NULL / blank count per column:")
cols = [c[0] for c in con.execute("SELECT * FROM bronze LIMIT 0").description]
for c in cols:
    n = one(f"SELECT count(*) FROM bronze WHERE \"{c}\" IS NULL OR trim(\"{c}\") = ''")[0]
    print(f"  {c}: {n}")
print()
print("amount null rows:", one("SELECT count(*) FROM bronze WHERE amount IS NULL OR trim(amount)=''")[0])
print("negative amount rows:", one("SELECT count(*) FROM bronze WHERE TRY_CAST(amount AS DOUBLE) < 0")[0])
print("negative amount status split:", rows("SELECT status, count(*) FROM bronze WHERE TRY_CAST(amount AS DOUBLE) < 0 GROUP BY 1 ORDER BY 1"))
print()
print("order_id duplicate keys (rows sharing an order_id, count of such ids):",
      one("SELECT count(*) FROM (SELECT order_id FROM bronze GROUP BY order_id HAVING count(*)>1)")[0])
print("extra rows beyond first per order_id:",
      one("SELECT sum(c-1) FROM (SELECT count(*) c FROM bronze GROUP BY order_id HAVING count(*)>1)")[0])
print()
print("order_date format counts:")
print("  YYYY-MM-DD:", one(r"SELECT count(*) FROM bronze WHERE regexp_matches(order_date, '^\d{4}-\d{2}-\d{2}$')")[0])
print("  NN/NN/YYYY:", one(r"SELECT count(*) FROM bronze WHERE regexp_matches(order_date, '^\d{2}/\d{2}/\d{4}$')")[0])
print("  Mon DD YYYY:", one(r"SELECT count(*) FROM bronze WHERE regexp_matches(order_date, '^[A-Za-z]{3} \d{2} \d{4}$')")[0])
print("  other:", rows(r"""SELECT order_date, count(*) FROM bronze
    WHERE NOT (regexp_matches(order_date, '^\d{4}-\d{2}-\d{2}$') OR regexp_matches(order_date, '^\d{2}/\d{2}/\d{4}$')
               OR regexp_matches(order_date, '^[A-Za-z]{3} \d{2} \d{4}$') OR order_date IS NULL)
    GROUP BY 1 LIMIT 20"""))
print("  NN/NN/YYYY first-field > 12 (day-first evidence):", one(r"SELECT count(*) FROM bronze WHERE regexp_matches(order_date, '^\d{2}/\d{2}/\d{4}$') AND CAST(substr(order_date,1,2) AS INT) > 12")[0])
print("  NN/NN/YYYY second-field > 12 (month-first evidence):", one(r"SELECT count(*) FROM bronze WHERE regexp_matches(order_date, '^\d{2}/\d{2}/\d{4}$') AND CAST(substr(order_date,4,2) AS INT) > 12")[0])
print()
print("status values:", rows("SELECT status, count(*) FROM bronze GROUP BY 1 ORDER BY 1"))
print("region values:", rows("SELECT region, count(*) FROM bronze GROUP BY 1 ORDER BY 1"))
print("category values:", rows("SELECT product_category, count(*) FROM bronze GROUP BY 1 ORDER BY 1"))
print()
print("overlap: rows that are both null-amount AND in a duplicate order_id group:")
print(one("""
    WITH d AS (SELECT order_id FROM bronze GROUP BY order_id HAVING count(*)>1)
    SELECT count(*) FROM bronze b WHERE (b.amount IS NULL OR trim(b.amount)='') AND b.order_id IN (SELECT order_id FROM d)
""")[0])
