"""Ask the tables in SQL (DuckDB's), with nothing to download. The question below runs on the free plan; put your own in quotes.

    python ask_sql.py
    python ask_sql.py "describe nba.model"
    python ask_sql.py "select season, round(100 * avg((result_winner = 'home')::int), 1) as home_won from nba.model where season >= 2015 group by 1 order by 1"
    python ask_sql.py "select game, sum(size)::bigint as contracts from nfl.trade where venue = 'kalshi' group by 1 order by 2 desc limit 5" 2026-12-20 2026-12-21

The two dates are the first and the last UTC day to read. Only the big tables (trades, odds, order books) need them."""
import os
import sys

import pandas as pd
import requests

API = os.environ.get("TABULARIUM_API", "https://api.tabularium.markets")

# Does the longer reach win? Every UFC fight since 1993 with a winner and two different reaches
REACH = """
with fights as (
    select if(b.winner = 'red', r.reach_in - u.reach_in, u.reach_in - r.reach_in) as longer
    from core.bouts b
    join core.fighters r on r.fighter_id = b.red_id
    join core.fighters u on u.fighter_id = b.blue_id
    where b.winner in ('red', 'blue') and r.reach_in <> u.reach_in
)
select case when abs(longer) >= 5 then '5 or more' when abs(longer) >= 3 then '3 to 4' else '1 to 2' end as inches_longer,
       count(*) as fights,
       round(100 * avg((longer > 0)::int), 1) as longer_reach_won
from fights
group by 1
order by 1
"""


def ask(sql, first=None, last=None):
    q = {"sql": sql, "from": first, "to": last}
    r = requests.post(f"{API}/v1/query", headers={"Authorization": f"Bearer {os.environ['TABULARIUM_API_KEY']}"},
                      json={k: v for k, v in q.items() if v}, timeout=60)
    a = r.json()
    if not r.ok:
        sys.exit(a["detail"])  # says what is wrong with the question, or how many days fit
    if a["truncated"]:
        print(f"the first {a['row_count']:,} rows")
    return pd.DataFrame(a["rows"], columns=[c["name"] for c in a["columns"]])


if __name__ == "__main__":
    print(ask(*(sys.argv[1:] or [REACH])).to_string(index=False))
