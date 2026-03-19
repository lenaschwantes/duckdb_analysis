import duckdb
import time
from fastapi import FastAPI

app = FastAPI()

def get_conn():
    conn = duckdb.connect("data/analytics.duckdb")
    conn.execute("LOAD tpch")
    return conn

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/revenue/yearly")
def revenue_by_year():
    conn = get_conn()
    rows = conn.execute("""
        SELECT YEAR(o_orderdate) AS year, ROUND(SUM(o_totalprice), 2) AS revenue
        FROM orders
        GROUP BY year
        ORDER BY year
    """).fetchall()
    conn.close()
    return [{"year": r[0], "revenue": r[1]} for r in rows]

@app.get("/customers/top")
def top_customers(limit: int = 10):
    conn = get_conn()
    rows = conn.execute(f"""
        SELECT c.c_name, ROUND(SUM(o.o_totalprice), 2) AS total
        FROM customer c
        JOIN orders o ON c.c_custkey = o.o_custkey
        GROUP BY c.c_name
        ORDER BY total DESC
        LIMIT {limit}
    """).fetchall()
    conn.close()
    return [{"customer": r[0], "total": r[1]} for r in rows]

@app.get("/performance/benchmark")
def benchmark():
    conn = get_conn()
    start = time.time()
    count = conn.execute("""
        SELECT COUNT(*) FROM lineitem
        WHERE l_discount BETWEEN 0.05 AND 0.07
        AND l_quantity < 24
    """).fetchone()[0]
    elapsed = round(time.time() - start, 4)
    conn.close()
    return {"rows": count, "seconds": elapsed}