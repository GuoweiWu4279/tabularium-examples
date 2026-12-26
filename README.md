# Tabularium examples

Code that pulls sports-betting market data from [Tabularium](https://tabularium.markets): Kalshi and Polymarket order books and trades, sportsbook odds and results for the NFL, NBA, NHL, college football, soccer, cricket, esports, tennis and the UFC. A REST API, Parquet files and an MCP server, with one ID per game, match or bout.

These run on the **free plan**: every official UFC result since 1993, plus one full sample event, UFC 335 (`ufc:event:000002`), with every row on its fights and markets. Make a key at https://tabularium.markets/sign-up (no card), then:

```bash
export TABULARIUM_API_KEY=tab_...
pip install -r requirements.txt
python quickstart.py        # what there is, and how far back each table goes (works without a key too)
python price_history.py     # how the odds on Pereira vs Pavlovich moved, book by book, and the closing price
python results_parquet.py   # every UFC bout since 1993 as one Parquet file, into DuckDB
```

With a key on Pro or Team, the order book of an NFL, NBA, NHL, college football or soccer game, a cricket or an esports match at any second, rebuilt from Kalshi's full books and every change since:

```bash
python order_book.py nfl:game:20261225-LAR-SEA 2026-12-26T02:55:00Z
```

```
Seattle wins, 2026-12-26 02:55:00 UTC (KXNFLGAME-26DEC25LARSEA-SEA)
    bid size    bid | ask    ask size
      81,759  0.650 | 0.660  1,901,597
     536,708  0.640 | 0.670  422,594
     221,030  0.630 | 0.680  258,674
     212,495  0.620 | 0.690  110,170
      60,131  0.610 | 0.700  49,242
```

## What's in the data

| Dataset | What | Since |
| --- | --- | --- |
| `nfl`, `nba`, `nhl`, `cfb` | NFL, NBA, NHL and college football on Kalshi and Polymarket: every order-book change, trade and best price, matched to odds from Pinnacle, FanDuel, BetRivers, Unibet and Bovada. Winners, spreads, totals, futures, and player props in the NFL and NBA. Games, markets and who won go back to the 2024 season (college football: 2025); trades from before Dec 26, 2026 are being added. Files, on Pro and Team | Dec 26, 2026 |
| `soccer` | The same books, trades, prices and odds for some thirty leagues and cups, among them the Premier League, La Liga, Serie A, the Bundesliga, Ligue 1 and Liga MX, with the draw, corners, correct scores and results. Files, on Pro and Team | Dec 26, 2026 |
| `esports` | Counter-Strike 2, League of Legends, Dota 2, Valorant and others: books and trades down to single maps, map handicaps and total maps, odds from Pinnacle, BetRivers and Bovada, and results. Files, on Pro and Team | Dec 26, 2026 |
| `cricket` | T20, one-day and Test, men and women: books and trades on who wins, the draw in Tests included, odds from Pinnacle, FanDuel, BetRivers and Bovada, and who won. Files, on Pro and Team | Dec 26, 2026 |
| `tennis` | Every match on Kalshi and Polymarket and who won. Their order books and trades, and odds from Pinnacle, FanDuel, BetRivers, Unibet and Bovada, since Dec 23, 2026; Polymarket's trades since January 2024, Kalshi's older ones are being added. Singles results from 2021 to Dec 22, 2026, about half with Pinnacle's opening price (from [Valuebetennis](https://www.valuebetennis.com/en/donnees.htm), CC BY 4.0). ATP, WTA, Challenger, ITF and UTR. Files, on Pro and Team | Jan 2021 |
| `core` | Official UFC results, round-by-round stats, judges' scores, rankings | 1993 |
| `odds` | UFC sportsbook odds: consensus line, book by book from 2021, live changes from Dec 17, 2026 | 2007 |
| `pm` | Kalshi and Polymarket UFC trades; order-book changes from Dec 17, 2026 | 2024 |
| `splits` | Public betting splits on the UFC, every change | Dec 17, 2026 |
| `card`, `livestats`, `weighin` | Card changes, live fight stats, weigh-ins | Dec 17, 2026 |
| `model` | One row per UFC bout since 1993 with pre-fight features, ready to train on | 1993 |
| `records` | Full pro records of nearly every UFC fighter, fights outside the UFC included | 1980 |
| `medical` | Medical suspensions after fights, from lists published up to February 2023 | 2001 |
| `news` | Links to MMA stories from nine outlets, each with the best time known for it; no article text | 2003 |
| `card_history` | Every change editors made to a fight card on Wikipedia, to the second | 2006 |
| `picks` | Who the writers at two MMA sites picked, bout by bout | 2008 |
| `camps` | The gym each fighter was listed at around each bout | 2010 |
| `attention` | Wikipedia page views of fighters and events, day by day | 2015 |
| `business`, `venues` | Attendance, gate and disclosed pay; the city, altitude and time zone of every event | 1993 |

Each dataset's page lists every table and column: https://tabularium.markets/datasets

## Use it from Claude, ChatGPT or Cursor

`mcp.json` is a Cursor / Claude Desktop config. Server: `https://api.tabularium.markets/mcp` (streamable HTTP). Setup for each client: https://tabularium.markets/mcp

## Links

- Docs: https://tabularium.markets/docs · Quickstart: https://tabularium.markets/docs/quickstart
- OpenAPI: https://tabularium.markets/docs/openapi.json
- For AI tools: https://tabularium.markets/llms.txt, https://tabularium.markets/llms-full.txt
- License of the data: https://tabularium.markets/legal/data-license (the code here is MIT)
