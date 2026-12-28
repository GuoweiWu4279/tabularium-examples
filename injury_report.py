"""Every change to the injury report of one day, with the second it became public. Pro or Team plan.

    python injury_report.py nba 2026-12-25
    python injury_report.py nba 2018-12-25     the NBA's reports go back to December 17, 2018
    python injury_report.py nfl 2026-12-27     nfl, nhl, cfb and soccer from December 26, 2026"""
import io
import os
import sys

import pandas as pd
import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"
league, day = sys.argv[1], sys.argv[2]

r = s.get(f"{API}/v1/datasets/{league}/tables/injury/files", params={"format": "parquet", "from": day, "to": day}, timeout=60)
r.raise_for_status()
files = [f["url"] for p in r.json()["partitions"] for f in p["files"]]
if not files:
    sys.exit("Nothing recorded for that day (days are UTC).")
rows = pd.concat(pd.read_parquet(io.BytesIO(requests.get(u, timeout=300).content)) for u in files)

# A row is there each time something about a player changed. Here: only the changes of status.
moved = rows[rows.player.notna() & rows.status_before.notna() & (rows.status != rows.status_before)].sort_values("public_at")
print(f"{league} {day}: {len(rows):,} rows, {len(moved):,} changes of status\n")
for x in moved.head(25).itertuples():
    print(f"{x.public_at:%H:%M:%S} UTC  {x.team:<4} {x.player:<26} {x.status_before} -> {x.status}{'   ' + x.game if isinstance(x.game, str) else ''}")
