# duckdb-analytics-playground

Local analytics engine built with DuckDB and FastAPI. No server, no cluster, no setup — just fast SQL on real data.

## Why DuckDB

Most analytics tools require infrastructure. DuckDB runs in-process, reads Parquet natively, and handles millions of rows in milliseconds on a laptop. This project explores what that looks like in practice.

## Stack

- [DuckDB](https://duckdb.org/) — in-process OLAP database
- [FastAPI](https://fastapi.tiangolo.com/) — API layer
- [TPC-H](https://www.tpc.org/tpch/) — industry-standard benchmark dataset (~1GB, 6M+ rows)

## Results

| Query | Rows | Time |
|---|---|---|
| Aggregation on lineitem | 6M+ | 0.09s |
| Filtered scan | 1.5M | 0.05s |

## Getting started

```bash
git clone https://github.com/lenaschwantes/duckdb-analytics-playground
cd duckdb-analytics-playground
uv sync
```

Generate the dataset:

```bash
uv run ingest.py
```

Run the API:

```bash
uv run uvicorn api.main:app --reload
```

## Endpoints

| Method | Route | Description |
|---|---|---|
| GET | `/revenue/yearly` | Total revenue grouped by year |
| GET | `/customers/top` | Top N customers by total spend |
| GET | `/performance/benchmark` | Filtered scan benchmark |

Docs available at `http://localhost:8000/docs`

## Author

[Helena Schwantes](https://github.com/lenaschwantes)