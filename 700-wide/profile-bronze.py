import duckdb
con = duckdb.connect()
con.execute("CREATE VIEW raw AS SELECT * FROM read_csv('bronze/transactions_raw.csv', header=true, all_varchar=true)")
q = lambda s: con.execute(s).fetchall()
print("rows", q("SELECT count(*) FROM raw")[0][0])
cols = [r[0] for r in q("DESCRIBE raw")]
print("nulls", {c: q(f'SELECT count(*) FROM raw WHERE "{c}" IS NULL')[0][0] for c in cols})
print("dup_rows", q("SELECT count(*) - count(DISTINCT order_id) FROM raw")[0][0])
print("dup_ids", q("SELECT count(*) FROM (SELECT order_id FROM raw GROUP BY 1 HAVING count(*)>1)")[0][0])
print("amount", q("SELECT min(CAST(amount AS DOUBLE)), max(CAST(amount AS DOUBLE)), sum((CAST(amount AS DOUBLE)<0)::INT) FROM raw")[0])
print("status", q("SELECT status, count(*) FROM raw GROUP BY 1 ORDER BY 2 DESC"))
print("region", q("SELECT region, count(*) FROM raw GROUP BY 1 ORDER BY 1"))
print("formats", q("""SELECT CASE WHEN order_date ~ '^\\d{4}-\\d{2}-\\d{2}$' THEN 'YYYY-MM-DD'
  WHEN order_date ~ '^\\d{2}/\\d{2}/\\d{4}$' THEN 'DD/MM/YYYY' WHEN order_date ~ '^[A-Za-z]{3} \\d{2} \\d{4}$' THEN 'Mon DD YYYY' ELSE 'OTHER' END f, count(*) FROM raw GROUP BY 1 ORDER BY 1"""))
