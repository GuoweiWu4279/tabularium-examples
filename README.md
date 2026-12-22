# Tabularium examples

Code that pulls UFC odds, prediction-market trades and official results from [Tabularium](https://tabularium.markets): a REST API, daily Parquet files and an MCP server, all on one bout ID.

Every example runs on the **free plan**: every official UFC result since 1993, plus every table for one full sample event, UFC 335 (`ufc:event:000002`). Make a key at https://tabularium.markets/sign-up (no card), then:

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

Each dataset's page lists every table and column: https://tabularium.markets/datasets

## Use it from Claude, ChatGPT or Cursor

`mcp.json` is a Cursor / Claude Desktop config. Server: `https://api.tabularium.markets/mcp` (streamable HTTP). Setup for each client: https://tabularium.markets/mcp

## Links

- Docs: https://tabularium.markets/docs · Quickstart: https://tabularium.markets/docs/quickstart
- OpenAPI: https://tabularium.markets/docs/openapi.json
- For AI tools: https://tabularium.markets/llms.txt, https://tabularium.markets/llms-full.txt
- License of the data: https://tabularium.markets/legal/data-license (the code here is MIT)
