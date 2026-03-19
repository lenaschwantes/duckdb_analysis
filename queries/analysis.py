import duckdb
import time

conn = duckdb.connect("data/analytics.duckdb")
conn.execute("LOAD tpch")

print(conn.execute("""
    SELECT YEAR(o_orderdate) AS year, SUM(o_totalprice) AS revenue
    FROM orders
    GROUP BY year
    ORDER BY year
""").df())

print(conn.execute("""
    SELECT c.c_name, SUM(o.o_totalprice) AS total
    FROM customer c
    JOIN orders o ON c.c_custkey = o.o_custkey
    GROUP BY c.c_name
    ORDER BY total DESC
    LIMIT 10
""").df())

start = time.time()
conn.execute("""
    SELECT l_returnflag, l_linestatus, SUM(l_quantity), COUNT(*)
    FROM lineitem
    GROUP BY l_returnflag, l_linestatus
""").df()
print(f"done in {time.time()-start:.2f}s")

conn.close()