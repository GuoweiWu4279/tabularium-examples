"""A game's order books on Kalshi at any second: the last full book before it, plus every change since. Pro or Team plan.

    python order_book.py nfl:game:20261225-LAR-SEA 2026-12-26T02:55:00Z

Works the same for nfl, nba, nhl, cfb, cbb, soccer, cricket and esports, from Dec 26, 2026 on. Game IDs are in each league's `games` table."""
import io
import os
import sys
from itertools import zip_longest

import pandas as pd
import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"
game, at = sys.argv[1], pd.Timestamp(sys.argv[2])


def files(table, day=None):
    """Kalshi's Parquet files of one table, for one UTC day if the table is kept by day."""
    r = s.get(f"{API}/v1/datasets/{game.split(':')[0]}/tables/{table}/files", params={"format": "parquet", "from": day, "to": day}, timeout=60)
    r.raise_for_status()
    return [f for p in r.json()["partitions"] for f in p["files"] if ".kalshi." in f["filename"]]


def read(links, *filters):
    """Links are pre-signed for 15 minutes and need no key."""
    got = [pd.read_parquet(io.BytesIO(requests.get(f["url"], timeout=300).content), filters=list(filters)) for f in links]
    return pd.concat(got) if got else pd.DataFrame()


def rows(table):
    """Every row of the game's winner markets up to that second. Files are an hour each: part 304 is the fifth file of hour 03."""
    hours = sorted({t.floor("h") for t in (at - pd.Timedelta(minutes=2), at)})  # each hour's full books come in its first two minutes
    t = read([f for h in hours for f in files(table, f"{h:%Y-%m-%d}") if f["part"] // 100 == h.hour], ("src_market", "in", list(winner)))
    return t if t.empty else t[t.t_recv_utc <= at].sort_values(["t_recv_utc", "n"])


# Who wins the whole game, not a half or a quarter
winner = read(files("markets"), ("game", "==", game), ("type", "==", "moneyline"), ("period", "==", "game"))
winner = {} if winner.empty else dict(zip(winner.src_market, winner.title))
full = rows("book_snap") if winner else pd.DataFrame()
if full.empty:
    sys.exit("No Kalshi order book for that game at that time.")
changes = rows("book_delta")

for market, book in full.groupby("src_market"):
    last = book.iloc[-1]
    book = book[(book.t_recv_utc == last.t_recv_utc) & (book.n == last.n)]
    levels = {(r.side, r.price): r.size for r in book.itertuples() if r.side}
    since = changes[(changes.src_market == market) & ((changes.t_recv_utc > last.t_recv_utc) | ((changes.t_recv_utc == last.t_recv_utc) & (changes.n > last.n)))]
    for r in since.itertuples():
        levels[r.side, r.price] = r.size_after
    # Kalshi keeps bids only: a bid on "no" at 0.40 is an ask on "yes" at 0.60
    bids = sorted(((p, q) for (side, p), q in levels.items() if side == "yes" and q), reverse=True)
    asks = sorted((1 - p, q) for (side, p), q in levels.items() if side == "no" and q)
    print(f"\n{winner[market]}, {at:%Y-%m-%d %H:%M:%S} UTC ({market})\n{'bid size':>12}    bid | ask    ask size")
    for bid, ask in zip_longest([f"{q:>12,.0f}  {p:.3f}" for p, q in bids[:5]], [f"{p:.3f}  {q:,.0f}" for p, q in asks[:5]], fillvalue=""):
        print(f"{bid:>19} | {ask}")
