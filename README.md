# Tabularium examples

Code that pulls UFC odds, prediction-market trades and official results from [Tabularium](https://tabularium.markets): a REST API, daily Parquet files and an MCP server, all on one bout ID. Tennis, in files: singles results since 2021, about half with Pinnacle's opening price; every match on Kalshi and Polymarket since January 2024, who won, and the trades (Kalshi's older ones are being added); order books and sportsbook odds since December 23, 2026.

Every example runs on the **free plan**: every official UFC result since 1993, plus one full sample event, UFC 335 (`ufc:event:000002`), with every row on its fights and markets. Make a key at https://tabularium.markets/sign-up (no card), then:

```bash
export TABULARIUM_API_KEY=tab_...
pip install -r requirements.txt
python quickstart.py        # what there is, and how far back each table goes
python price_history.py     # how the odds on Pereira vs Pavlovich moved, book by book, and the closing price
python results_parquet.py   # every UFC bout since 1993 as one Parquet file, into DuckDB
```

## What's in the data

| Dataset | What | Since |
| --- | --- | --- |
| `core` | Official UFC results, round-by-round stats, judges' scores, rankings | 1993 |
| `odds` | Sportsbook odds: consensus line, book by book from 2021, live changes from Dec 17, 2026 | 2007 |
| `pm` | Kalshi and Polymarket trades; order-book changes from Dec 17, 2026 | 2024 |
| `splits` | Public betting splits, every change | Dec 17, 2026 |
| `card`, `livestats`, `weighin` | Card changes, live fight stats, weigh-ins | Dec 17, 2026 |
| `model` | One row per bout since 1993 with pre-fight features, ready to train on | 1993 |
| `records` | Full pro records of nearly every UFC fighter, fights outside the UFC included | 1980 |
| `medical` | Medical suspensions after fights, from lists published up to February 2023 | 2001 |
| `news` | Links to MMA stories from nine outlets, each with the best time known for it; no article text | 2003 |
| `card_history` | Every change editors made to a fight card on Wikipedia, to the second | 2006 |
| `picks` | Who the writers at two MMA sites picked, bout by bout | 2008 |
| `camps` | The gym each fighter was listed at around each bout | 2010 |
| `attention` | Wikipedia page views of fighters and events, day by day | 2015 |
| `tennis` | Every match on Kalshi and Polymarket and who won. Their order books and trades, and odds from Pinnacle, FanDuel, BetRivers, Unibet and Bovada, since Dec 23, 2026; Polymarket's trades since January 2024, Kalshi's older ones are being added. Singles results from 2021 to Dec 22, 2026, about half with Pinnacle's opening price (from [Valuebetennis](https://www.valuebetennis.com/en/donnees.htm), CC BY 4.0). ATP, WTA, Challenger, ITF and UTR. Files, on Pro and Team | Jan 2021 |
| `business`, `venues` | Attendance, gate and disclosed pay; the city, altitude and time zone of every event | 1993 |

Each dataset's page lists every table and column: https://tabularium.markets/datasets

## Use it from Claude, ChatGPT or Cursor

`mcp.json` is a Cursor / Claude Desktop config. Server: `https://api.tabularium.markets/mcp` (streamable HTTP). Setup for each client: https://tabularium.markets/mcp

## Links

- Docs: https://tabularium.markets/docs · Quickstart: https://tabularium.markets/docs/quickstart
- OpenAPI: https://tabularium.markets/docs/openapi.json
- For AI tools: https://tabularium.markets/llms.txt, https://tabularium.markets/llms-full.txt
- License of the data: https://tabularium.markets/legal/data-license (the code here is MIT)
