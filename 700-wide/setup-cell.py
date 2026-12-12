# K 7.W.1 — verified setup cell (DuckDB + pandas). Works in local Jupyter and Google Colab.
# In a notebook, run first:  %pip install --quiet duckdb pandas
import sys, os, random, datetime
import duckdb
import numpy as np
import pandas as pd

print("Python:", sys.version.split()[0], "| DuckDB:", duckdb.__version__, "| pandas:", pd.__version__)

# In-memory connection (nothing is written to disk)
con = duckdb.connect()

# Test table
con.sql("CREATE TABLE hello_world (id INTEGER, message VARCHAR, created_at TIMESTAMP)")

# Three sample rows
con.sql("""
    INSERT INTO hello_world VALUES
        (1, 'ok', now()),
        (2, 'ok', now()),
        (3, 'ok', now())
""")

# Read them back
print(con.sql("SELECT * FROM hello_world ORDER BY id").df())

assert con.execute("SELECT count(*) FROM hello_world").fetchone()[0] == 3
print("Environment ready ✓")
