"""A first model next to the closing line, each season picked by what was learned from the seasons before it. Pro or Team plan.

    pip install scikit-learn
    python model_table.py nfl 2016        also nba, nhl, cfb and cbb

One row per game, with what was known before it. Results (result_*) and betting lines (open_*, close_*) are apart, so they are easy to leave out."""
import io
import os
import sys

import pandas as pd
import requests
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"
league = sys.argv[1] if len(sys.argv) > 1 else "nfl"
first = int(sys.argv[2]) if len(sys.argv) > 2 else 2016

r = s.get(f"{API}/v1/datasets/{league}/tables/model/files", params={"format": "parquet"}, timeout=60)
r.raise_for_status()
t = pd.concat(pd.read_parquet(io.BytesIO(requests.get(f["url"], timeout=300).content)) for p in r.json()["partitions"] for f in p["files"])
print(f"{league}: {len(t):,} games, {t.shape[1]} columns, {t.day.min()} to {t.day.max()}\n")

# who the closing line had as the favorite: a moneyline in hockey, a spread in the others
line = t.close_home_win_prob - 0.5 if league == "nhl" else -t.close_home_spread
t = t.assign(line=line)[(t.result_winner != "tie") & (line.fillna(0) != 0)]
if league == "cfb":
    t = t[t.away_fbs & t.home_fbs]
if league == "cbb":
    t = t[t.away_d1 & t.home_d1]
won = t.result_winner == "home"
x = t.select_dtypes("number").astype(float)
x = x.drop(columns=["line", *(c for c in x if c.startswith(("result_", "open_", "close_")))])

picks = []
for season in range(first, int(t.season.max()) + 1):
    old, new = t.season < season, t.season == season
    if not new.any():
        continue
    cols = x.columns[x[old].notna().mean() > 0.5]  # only what most of the games learned from have
    model = make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression(C=0.01, max_iter=2000)).fit(x.loc[old, cols], won[old])
    picks.append({"season": season, "games": int(new.sum()), "model": (model.predict(x.loc[new, cols]) == won[new]).mean(), "closing line": ((t.line > 0) == won)[new].mean()})

p = pd.DataFrame(picks).set_index("season")
p.loc["all"] = [p.games.sum(), *((p[c] * p.games).sum() / p.games.sum() for c in ("model", "closing line"))]
print(p.to_string(formatters={"games": "{:,.0f}".format, "model": "{:.1%}".format, "closing line": "{:.1%}".format}))
