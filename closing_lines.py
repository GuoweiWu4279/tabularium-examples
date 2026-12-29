"""How often favorites win and cover, by the size of the spread, from every closing line since 1979 (NFL) or 2006 (NBA, college football and basketball). Pro or Team plan.

    python closing_lines.py nfl
    python closing_lines.py nba
    python closing_lines.py cfb
    python closing_lines.py cbb"""
import io
import os
import sys

import pandas as pd
import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"
league = sys.argv[1] if len(sys.argv) > 1 else "nfl"

r = s.get(f"{API}/v1/datasets/{league}/tables/closing/files", params={"format": "parquet"}, timeout=60)
r.raise_for_status()
lines = pd.concat(pd.read_parquet(io.BytesIO(requests.get(f["url"], timeout=300).content)) for p in r.json()["partitions"] for f in p["files"])

# A game can be there from two sources: Sports Odds History (soh) goes back furthest in the NFL, Covers has the others
src, since = ("soh", 1979) if league == "nfl" else ("covers", 2006)
g = lines[(lines.src == src) & lines.is_close.fillna(False).astype(bool) & (lines.season >= since) & lines.home_spread.notna() & (lines.home_spread != 0) & lines.home_score.notna()].copy()
g["margin"] = (g.home_score - g.away_score).where(g.home_spread < 0, g.away_score - g.home_score)  # the favorite's
g["given"] = g.home_spread.abs()
g["band"] = pd.cut(g.given, [0, 2.5, 6.5, 9.5, 14, 99], labels=["up to 2.5", "3 to 6.5", "7 to 9.5", "10 to 14", "more than 14"])

table = g.groupby("band", observed=True).apply(lambda x: pd.Series({
    "games": len(x),
    "favorite won": (x.margin > 0).sum() / (x.margin != 0).sum(),
    "covered": (x.margin > x.given).sum() / (x.margin != x.given).sum(),
}), include_groups=False)
print(f"{league}: {len(g):,} games since {g.day.min()}\n")
print(table.to_string(formatters={"games": "{:,.0f}".format, "favorite won": "{:.1%}".format, "covered": "{:.1%}".format}))
