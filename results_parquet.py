"""Every UFC bout since 1993 with its result, downloaded as Parquet and read with DuckDB. Free plan: the core dataset is open in full."""
import hashlib
import os

import duckdb
import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"

r = s.get(f"{API}/v1/datasets/core/tables/bouts/files", params={"format": "parquet"}, timeout=30).json()
for p in r["partitions"]:
    for f in p["files"]:
        data = requests.get(f["url"], timeout=120).content  # links are pre-signed for 15 minutes
        assert hashlib.sha256(data).hexdigest() == f["sha256"], f["filename"]
        open(f["filename"], "wb").write(data)

print(duckdb.sql("select count(*) as bouts, min(date) as first, max(date) as last from 'core.bouts.*.parquet'"))
