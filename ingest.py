import duckdb

conn = duckdb.connect("data/analytics.duckdb")
conn.execute("INSTALL tpch")
conn.execute("LOAD tpch")
conn.execute("CALL dbgen(sf=1)")

tables = conn.execute("SHOW TABLES").fetchall()
for t in tables:
    print(t[0])

print(conn.execute("SELECT * FROM orders LIMIT 5").df())
conn.close()