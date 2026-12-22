"""How the odds on one UFC fight moved, book by book, and each book's closing price before the fight began.

Runs on the free plan: Alex Pereira vs Sergei Pavlovich is on the sample event, UFC 335.
Every price is the probability of the outcome, 0 to 1; American odds sit next to it.
"""
import os

import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")
s = requests.Session()
s.headers["Authorization"] = f"Bearer {os.environ['TABULARIUM_API_KEY']}"

bout = s.get(f"{API}/v1/bouts", params={"q": "Pereira", "event": "ufc:event:000002", "limit": 1}, timeout=30).json()["items"][0]
print(bout["id"], bout.get("label", ""))

# when the fight began: its first round_start; the closing price is the last one before that
actions = s.get(f"{API}/v1/bouts/{bout['id']}/rows/core/bout_actions", timeout=30).json()["rows"]
began = next((a["at_utc"] for a in actions if a["type"] == "round_start"), None)

# one bar for the whole time before the fight: open and close of every sportsbook and exchange that priced it
h = s.get(f"{API}/v1/bouts/{bout['id']}/prices", params={"interval": "all", **({"to": began} if began else {})}, timeout=30).json()
for line in h["lines"]:
    b = line["bars"][0]
    print(f"{line['book']:<22} {line['name']:<22} open {b['open']:.3f} ({b['open_us']})  close {b['close']:.3f} ({b['close_us']})  set {b['close_at']}")

# the same prices hour by hour, to chart; a long answer comes in pages, so go on until next_cursor is null
params, bars, lines = {"interval": "1h", **({"to": began} if began else {})}, 0, set()
while True:
    h = s.get(f"{API}/v1/bouts/{bout['id']}/prices", params=params, timeout=30).json()
    bars += sum(len(line["bars"]) for line in h["lines"])
    lines |= {(line["book"], line["name"]) for line in h["lines"]}
    if not h["next_cursor"]:
        break
    params["cursor"] = h["next_cursor"]
print(f"{bars:,} hourly bars across {len(lines)} lines")
