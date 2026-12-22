"""What there is: every dataset and table, how far back it goes, and how many rows. The catalog answers without a key too."""
import os

import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
if os.environ.get("TABULARIUM_API_KEY"):
    s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"

for d in s.get(f"{API}/v1/datasets", timeout=30).json()["datasets"]:
    print(f"\n{d['id']}: {d['title']}")
    for t in d["tables"]:
        if not t["available"]:
            continue
        c = t["coverage"]
        # a daily table has one file a day; a snapshot is the whole table, made again now and then
        when = f"{c['first']} to {c['last']}" if t["kind"] == "daily" else f"whole table, as of {c['last'][:4]}-{c['last'][4:6]}-{c['last'][6:8]}"
        print(f"  {t['id']:<20} {c['rows']:>12,} rows   {when}")
