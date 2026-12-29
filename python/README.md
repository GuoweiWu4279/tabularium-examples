# tabularium-markets

Python client for [Tabularium](https://tabularium.markets), a market-data service for the NFL, NBA, NHL, college football and basketball, soccer, tennis, cricket, esports and the UFC: Kalshi and Polymarket order books and trades, sportsbook odds as they changed, closing lines, injury reports, line-ups, officials, weather, rest and travel, and results, matched to one ID per game.

```
pip install "git+https://github.com/GuoweiWu4279/tabularium-examples#subdirectory=python"
```

## Ask it in SQL

Every UFC fight since 1993 answers without a key:

```python
import tabularium_markets as tb

tb.sql("""
    select year(date) as year, count(*) as bouts, round(100 * avg((method = 'Submission')::int), 1) as by_submission
    from core.bouts where winner is not null
    group by year order by year desc
""")
```

The other sports need a [key](https://tabularium.markets/pricing). Put it in `TABULARIUM_API_KEY`, or pass it:

```python
c = tb.Client("tab_...")

# how often NFL favorites covered the closing spread, season by season since 1979
c.sql("""
    select season, count(*) as games, round(100 * avg(((spread_result = 'home') = (home_spread < 0))::int), 1) as covered
    from nfl.closing
    where src = 'soh' and season >= 1979 and home_spread <> 0 and spread_result in ('home', 'away')
    group by season order by season desc
""")

# the trades of one market, one day
c.sql("select t_src, team, price, size, taker_side from nba.trade where venue = 'kalshi' limit 100", "2026-12-27", "2026-12-27")
```

## Or take whole tables

```python
c.tables()                                          # every table: since when, how many rows, what one row is
c.columns("nba.injury")                             # what each column means

lines = c.table("nfl.closing")                      # a table as a DataFrame
news = c.table("nba.injury", "2026-12-26", "2026-12-28")     # a table kept by day: from which UTC day to which

c.download("nhl.trade", "data", "2026-12-27", "2026-12-27")   # the Parquet files themselves, each checked against its sha256
```

`download` skips what is in the folder already, so the same line run again tomorrow fetches only what is new. Order books (`book_delta`) run to a gigabyte a day for the bigger sports; `tables()` says how large each table is.

## Good to know

- Days are UTC. Times are when the source said it and when we received it, both to the microsecond.
- When the API asks for a pause (it counts requests by the minute), the client waits and asks again.
- `TabulariumError` carries the API's own words and the HTTP status.
- What is recorded, since when, and every gap: [tabularium.markets/datasets](https://tabularium.markets/datasets), [docs](https://tabularium.markets/docs).
- An AI assistant can ask the same tables over MCP: `https://api.tabularium.markets/mcp`.

The code is MIT. The data has [its own license](https://tabularium.markets/legal/data-license).
