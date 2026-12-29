# Tabularium: sports betting and prediction-market data

[Tabularium](https://tabularium.markets) is a market-data service for the NFL, NBA, NHL, college football and basketball, soccer, cricket, esports, tennis and the UFC: Kalshi and Polymarket order books and trades, sportsbook odds as they changed, closing lines since 1952, injury reports, line-ups, referees, weather, rest and travel, and results, matched to one ID per game, match or bout. Ask it in SQL, download it as Parquet or JSON Lines, or connect an AI assistant to it (MCP).

This repository has code that runs against it, and the numbers we have counted from it so far.

## How far back it goes

<!-- overview: build_answers.py writes this part -->

|  | Order books | Trades | Sportsbook odds | Past odds | Public betting | Results | Who played | Injuries | Line-ups | Officials | Weather | Venue, rest | News times | Model table |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UFC | Dec 2026, recorded live | 2024 | Dec 2026, recorded live | 2007 | Dec 2026 | 1993 |  | 2001 to 2023 | 2006 | 2000 |  | 1993 | 2003 | 1993 |
| NFL | Dec 2026, recorded live | 2023, still being filled in | Dec 2026, recorded live | 1952 | Dec 2026 | 2024 | 2024 | Dec 2026 | 2024 | 2010 | 2010 | 2024 | 2024 | 1952 |
| NBA | Dec 2026, recorded live | 2023, still being filled in | Dec 2026, recorded live | 2006 | Dec 2026 | 2024 | 2006 | 2018 | Dec 2026 | 2006 |  | 2024 | Dec 2026 | 2006 |
| NHL | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live | 2006 | Dec 2026 | 2024 | 2006 | Dec 2026 | 2022 | 2006 | 2007 | 2024 | 2024 | 2006 |
| College football | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live | 2006 | Dec 2026 | 2025 |  | Dec 2026 |  | 2019 | 2025 | 2025 | Dec 2026 | 2006 |
| College basketball | Dec 2026, recorded live | 2025, still being filled in | Dec 2026, recorded live | 2006 | Dec 2026 | 2025 |  | Dec 2026 |  |  |  | 2025 | Dec 2026 | 2006 |
| Soccer | Dec 2026, recorded live | 2025, still being filled in | Dec 2026, recorded live |  | Dec 2026 | 2024 |  | Dec 2026 | Dec 2026 | 2024 | Dec 2026 | 2024 | Dec 2026 |  |
| Tennis | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live | 2021 |  | 2021 |  |  |  |  | Dec 2026 | 2024 | Dec 2026 |  |
| Cricket | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live |  |  | 2023 |  |  |  |  |  |  | Dec 2026 |  |
| Esports | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live |  |  | 2025 |  |  |  |  |  |  | Dec 2026 |  |

<!-- overview end -->

## Questions it has answered

Each page says how it was counted. The tables behind it are here as CSV, free to quote with a link to the page.

<!-- answers: build_answers.py writes this part -->

**Team records**

- [NFL ATS Records 2026: Every Team Against the Spread](https://tabularium.markets/nfl-ats-records) 12–3–0 best record against the spread this season. Every NFL team’s record against the spread in 2026 and since 2006, updated daily. ([tables](answers/nfl-ats-records))
- [NBA ATS Records 2026–27: Every Team Against the Spread](https://tabularium.markets/nba-ats-records) 22–12–0 best record against the spread this season. Every NBA team’s record against the spread in 2026–27 and since 2006–07, updated daily. ([tables](answers/nba-ats-records))
- [NHL Puck Line Records 2026–27: Every Team Against the Spread](https://tabularium.markets/nhl-puck-line-records) 28–12 best record on the puck line this season. Every NHL team’s record on the puck line in 2026–27 and since 2006–07, updated daily. ([tables](answers/nhl-puck-line-records))
- [College Football ATS Records 2026: Every Team Against the Spread](https://tabularium.markets/college-football-ats-records) 12–2–0 best record against the spread this season. Every FBS college football team’s record against the spread in 2026 and since 2006, updated daily and listed by conference. ([tables](answers/college-football-ats-records))
- [Bowl Game ATS Records by Season, Conference and Team](https://tabularium.markets/bowl-game-ats-records) Bowl favorites have won 65.0% of games since the 2006 season and covered the spread in 50.3%. ([tables](answers/bowl-game-ats-records))
- [College Basketball ATS Records 2026–27: Every Team Against the Spread](https://tabularium.markets/college-basketball-ats-records) 11–2–0 best record against the spread this season. Every Division I basketball team’s record against the spread in 2026–27 and since 2006–07, updated daily and listed by conference. ([tables](answers/college-basketball-ats-records))
- [March Madness ATS Records by Seed, Matchup and Team](https://tabularium.markets/march-madness-ats-records) 6.8 first-round wins a year by a seed of ten or lower. How each seed has done in the NCAA tournament since 2011, straight up and against the spread: the first round seed against seed, from No. ([tables](answers/march-madness-ats-records))

**Favorites and underdogs**

- [How Often Do NFL Favorites Win and Cover the Spread?](https://tabularium.markets/how-often-do-nfl-favorites-win) NFL favorites won 66.3% of 11,884 games and covered the spread in 48.6%, by the closing line since 1979. ([tables](answers/how-often-do-nfl-favorites-win))
- [How Often Do NBA Favorites Win and Cover the Spread?](https://tabularium.markets/how-often-do-nba-favorites-win) NBA favorites won 68.8% of 21,257 games and covered the spread in 50.0%, by the closing line since 2006. ([tables](answers/how-often-do-nba-favorites-win))
- [How Often Do NHL Favorites Win?](https://tabularium.markets/how-often-do-nhl-favorites-win) NHL favorites won 58.8% of 21,036 games, underdogs 41.2%, by the closing moneyline since 2006. ([tables](answers/how-often-do-nhl-favorites-win))
- [How Often Do College Football Favorites Win and Cover?](https://tabularium.markets/how-often-do-college-football-favorites-win) College football favorites won 76.4% of 13,823 games and covered the spread in 49.9%, by the closing line since 2006. ([tables](answers/how-often-do-college-football-favorites-win))
- [How Often Do College Basketball Favorites Win and Cover?](https://tabularium.markets/how-often-do-college-basketball-favorites-win) College basketball favorites won 74.1% of 69,488 games and covered the spread in 50.0%, by the closing line since 2006. ([tables](answers/how-often-do-college-basketball-favorites-win))
- [How Often Do March Madness Favorites Win and Cover?](https://tabularium.markets/how-often-do-march-madness-favorites-win) March Madness favorites have won 71.7% of 1,253 NCAA tournament games since 2007 and covered the spread in 50.9%. ([tables](answers/how-often-do-march-madness-favorites-win))
- [How Often Do FCS Teams Beat FBS Teams?](https://tabularium.markets/how-often-do-fcs-teams-beat-fbs-teams) FCS teams have won 150 of 2,160 games against FBS teams since 2006: 6.9%. ([tables](answers/how-often-do-fcs-teams-beat-fbs-teams))
- [How Often Do Tennis Favorites Win?](https://tabularium.markets/how-often-do-tennis-favorites-win) Tennis favorites won 69.0% of 189,365 singles matches by Pinnacle’s closing price since 2022. ([tables](answers/how-often-do-tennis-favorites-win))
- [How Often Do UFC Favorites Win?](https://tabularium.markets/how-often-do-ufc-favorites-win) UFC favorites won 66.7% of 6,518 fights from 2013 to 2026, by the average closing line. ([tables](answers/how-often-do-ufc-favorites-win))

**Rest, injuries and home field**

- [How Often Do NBA Teams Win Without Their Starters?](https://tabularium.markets/how-often-do-nba-teams-win-without-their-starters) NBA teams with two more starters out than the other side won 37.2% of 1,356 games since Dec 17, 2018. ([tables](answers/how-often-do-nba-teams-win-without-their-starters))
- [How Often Do NBA Teams Win on the Second Night of a Back-to-Back?](https://tabularium.markets/nba-back-to-back-win-percentage) NBA teams that had played the night before won 44.8% of 706 games against a team that had not: 48.5% at home, 41.3% on the road. ([tables](answers/nba-back-to-back-win-percentage))
- [How Often Do NHL Teams Win on the Second Night of a Back-to-Back?](https://tabularium.markets/nhl-back-to-back-win-percentage) NHL teams that had played the night before won 40.0% of 588 games against a team that had not: 48.7% at home, 36.9% on the road. ([tables](answers/nhl-back-to-back-win-percentage))
- [How Often Do NFL Teams Win After a Bye Week?](https://tabularium.markets/nfl-bye-week-win-percentage) NFL teams coming off a bye won 54.0% of 87 games against a team that was not: 53.2% at home, 55.0% on the road. ([tables](answers/nfl-bye-week-win-percentage))
- [How Often Do Tennis Players Win After a Long Trip?](https://tabularium.markets/tennis-travel-and-rest-win-percentage) Tennis players who had come 3,000 miles or more won 53.1% of 6,635 first matches; 56.3% is usual at their price. ([tables](answers/tennis-travel-and-rest-win-percentage))
- [How Often Do Questionable NBA Players Play?](https://tabularium.markets/how-often-do-questionable-nba-players-play) NBA regulars who were questionable three hours before tip-off played 55.0% of the time: 4,827 of 8,774 since Oct 19, 2021. ([tables](answers/how-often-do-questionable-nba-players-play))
- [How Often Do Questionable NFL Players Play?](https://tabularium.markets/how-often-do-questionable-nfl-players-play) NFL players who were questionable on the last injury report played 66.2% of the time: 1,538 of 2,325 since Sep 5, 2025. ([tables](answers/how-often-do-questionable-nfl-players-play))
- [NFL Home-Field Advantage by Year, Since 1952](https://tabularium.markets/nfl-home-field-advantage-by-year) NFL home teams won 53.1% of their games since 2020, down from 59.6% in 1990 to 1999. ([tables](answers/nfl-home-field-advantage-by-year))
- [NBA Home-Court Advantage by Year, Since 2006–07](https://tabularium.markets/nba-home-court-advantage-by-year) NBA home teams won 54.9% of their games since 2020–21, down from 59.9% in 2006–07 to 2009–10. ([tables](answers/nba-home-court-advantage-by-year))
- [NHL Home-Ice Advantage by Year, Since 2006–07](https://tabularium.markets/nhl-home-ice-advantage-by-year) NHL home teams have won 54.3% of their games since 2006–07, and it has hardly changed. ([tables](answers/nhl-home-ice-advantage-by-year))
- [College Football Home-Field Advantage by Year, Since 2006](https://tabularium.markets/college-football-home-field-advantage-by-year) College football home teams have won 58.7% of their games since 2006, and home field is worth about 2.5 points. ([tables](answers/college-football-home-field-advantage-by-year))
- [College Basketball Home-Court Advantage by Year, Since 2006](https://tabularium.markets/college-basketball-home-court-advantage-by-year) Playing at home is worth about 2.9 points in men’s college basketball, down from 3.8. ([tables](answers/college-basketball-home-court-advantage-by-year))
- [How Many Games Do NBA Starters Miss a Season?](https://tabularium.markets/how-many-games-do-nba-starters-miss) NBA players who average 30 minutes missed 22.1% of regular-season games in 2025–26, about 18 of 82. ([tables](answers/how-many-games-do-nba-starters-miss))
- [How Often Do NHL Teams Win With a Backup Goalie?](https://tabularium.markets/nhl-backup-goalie-win-percentage) NHL teams won 47.0% of 6,858 games with the backup in goal against the other side’s regular goalie. ([tables](answers/nhl-backup-goalie-win-percentage))
- [Conference Tournament Byes: How Often Do Rested Teams Win?](https://tabularium.markets/conference-tournament-bye-win-percentage) In college basketball the rested team won 73.5% of 1,553 conference tournament games against a team that had played the day before, and covered 53.8% of the spreads. ([tables](answers/conference-tournament-bye-win-percentage))

**Referees, weather and altitude**

- [NBA Referee Stats: Home Wins, Covers and Overs](https://tabularium.markets/nba-referee-stats) 2.4 points off the average on overs, typically; luck alone makes 1.7. The NBA referees now working with 200 games or more: how often home teams won and covered and games went over the total, out of 26,213 games since 2006. ([tables](answers/nba-referee-stats))
- [NFL Referee Stats: Home Wins, Covers and Overs](https://tabularium.markets/nfl-referee-stats) 2.6 points off the average on overs, typically; luck alone makes 3.7. The NFL referees now working with 50 games or more: how often home teams won and covered and games went over the total, out of 4,584 games since 2010. ([tables](answers/nfl-referee-stats))
- [NHL Referee Stats: Home Wins and Overs](https://tabularium.markets/nhl-referee-stats) 1.6 points off the average on overs, typically; luck alone makes 1.8. The NHL referees now working with 200 games or more: how often home teams won and games went over the total, out of 26,471 games since 2006. ([tables](answers/nhl-referee-stats))
- [How Do Wind and Cold Affect NFL Totals?](https://tabularium.markets/how-do-wind-and-cold-affect-nfl-totals) With 10 mph of wind or more in the forecast, 42.8% of 1,305 outdoor NFL games went over the closing total. ([tables](answers/how-do-wind-and-cold-affect-nfl-totals))
- [Does Altitude Give the Home Team an Advantage?](https://tabularium.markets/altitude-home-advantage) College basketball teams at 4,000 feet or more won 74.2% of 2,696 home games against visitors from low ground; their ratings gave them 68.7%. ([tables](answers/altitude-home-advantage))

**Scores and overtime**

- [NFL Key Numbers: The Most Common Margins of Victory](https://tabularium.markets/nfl-key-numbers) 14.7% of NFL games in the last ten full seasons ended three points apart and 8.5% seven. ([tables](answers/nfl-key-numbers))
- [How Often Do Games Go to Overtime? NHL, NBA, NFL and College](https://tabularium.markets/how-often-do-games-go-to-overtime) 23.0% of NHL games go to overtime, 5.7% of NBA games, 5.8% of NFL games, 6.0% in college basketball and 4.0% in college football. ([tables](answers/how-often-do-games-go-to-overtime))
- [Do NFL Primetime Games Go Under?](https://tabularium.markets/do-nfl-primetime-games-go-under) 47.6% of 1,035 NFL primetime games since 2006 went over the closing total, and 43.4% since 2019. ([tables](answers/do-nfl-primetime-games-go-under))

**Exchanges and sportsbooks**

- [Kalshi vs Polymarket vs Sportsbooks: Whose Odds Are Best?](https://tabularium.markets/kalshi-vs-polymarket-vs-sportsbook-odds) $102.62 for $100 back, at Pinnacle. What the same bet cost at Kalshi, Polymarket, Pinnacle, FanDuel, BetRivers and Bovada, at the same moment, fees included: 53 NFL, NBA, NHL and college football games so far. ([tables](answers/kalshi-vs-polymarket-vs-sportsbook-odds))
- [Kalshi Polymarket Arbitrage: How Often Is It Really There?](https://tabularium.markets/kalshi-polymarket-arbitrage) Buying one team on Kalshi and the other on Polymarket cost less than $1 with fees 1,611 times in 49 games, for 464 seconds in all. ([tables](answers/kalshi-polymarket-arbitrage))
- [Kalshi Trading Volume by Sport and League](https://tabularium.markets/kalshi-volume-by-sport) 179.1B contracts traded. Basketball is the most traded sport on Kalshi: 39.5 billion of 179.1 billion contracts so far. ([tables](answers/kalshi-volume-by-sport))
- [Are Prediction Markets More Accurate Than Sportsbooks?](https://tabularium.markets/are-prediction-markets-more-accurate-than-sportsbooks) On UFC fights they come out level. Of the same 671 fights, Kalshi picked 70.0% of the winners, Polymarket 70.0% and the sportsbooks 70.2%. ([tables](answers/are-prediction-markets-more-accurate-than-sportsbooks))
- [How Accurate Are Kalshi and Polymarket on Sports?](https://tabularium.markets/how-accurate-are-kalshi-and-polymarket) The favorite on Polymarket won 66.8% of 8,577 NFL, NBA, NHL and college football games, and its price had said 67.1%. ([tables](answers/how-accurate-are-kalshi-and-polymarket))

**Picking winners**

- [Can Machine Learning Predict NFL Games?](https://tabularium.markets/can-machine-learning-predict-nfl-games) Two standard models picked 64.6% and 64.9% of the winners in 5,620 NFL games. ([tables](answers/can-machine-learning-predict-nfl-games))
- [Can Machine Learning Predict NBA Games?](https://tabularium.markets/can-machine-learning-predict-nba-games) Two standard models picked 66.0% and 66.1% of the winners in 12,979 NBA games. ([tables](answers/can-machine-learning-predict-nba-games))
- [Can Machine Learning Predict NHL Games?](https://tabularium.markets/can-machine-learning-predict-nhl-games) Two standard models both picked 58.6% of the winners in 13,123 NHL games, the favorite by the closing moneyline 59.9%. ([tables](answers/can-machine-learning-predict-nhl-games))
- [Can Machine Learning Predict College Football Games?](https://tabularium.markets/can-machine-learning-predict-college-football-games) Two standard models picked 71.8% and 71.2% of the winners in 7,682 college football games, the favorite by the closing spread 73.5%. ([tables](answers/can-machine-learning-predict-college-football-games))
- [Can Machine Learning Predict College Basketball Games?](https://tabularium.markets/can-machine-learning-predict-college-basketball-games) Two standard models picked 72.4% and 72.2% of the winners in 52,009 college basketball games, the favorite by the closing spread 73.1%. ([tables](answers/can-machine-learning-predict-college-basketball-games))
- [Can Machine Learning Predict UFC Fights?](https://tabularium.markets/can-machine-learning-predict-ufc-fights) Two standard models trained on UFC records, stats and rankings picked the winner in 62.1% and 62.4% of 4,279 fights. ([tables](answers/can-machine-learning-predict-ufc-fights))

<!-- answers end -->

## Run the examples

These run on the **free plan**: every official UFC result since 1993, plus one full sample event, UFC 335 (`ufc:event:000002`), with every row on its fights and markets. Make a key at https://tabularium.markets/sign-up (no card), then:

```bash
export TABULARIUM_API_KEY=tab_...
pip install -r requirements.txt
python quickstart.py        # what there is, and how far back each table goes (works without a key too)
python price_history.py     # how the odds on Pereira vs Pavlovich moved, book by book, and the closing price
python results_parquet.py   # every UFC bout since 1993 as one Parquet file, into DuckDB
python ask_sql.py           # does the longer reach win? Any other question in SQL too, with nothing to download
```

```
inches_longer  fights  longer_reach_won
       1 to 2    4300              50.0
       3 to 4    2098              53.1
    5 or more    1287              57.1
```

With a key on Pro or Team:

```bash
python closing_lines.py nfl                  # how often favorites win and cover, by the size of the spread; also nba, cfb and cbb
python injury_report.py nba 2018-12-25       # every change of status on the injury report, with the second it came out
python model_table.py nfl 2016               # a first model next to the closing line, season by season; also nba, nhl, cfb and cbb
python order_book.py nfl:game:20261225-LAR-SEA 2026-12-26T02:55:00Z     # a game's order books at any second
```

```
nfl: 11,988 games since 1979-09-01

             games favorite won covered
up to 2.5    2,398        53.1%   49.7%
3 to 6.5     5,943        63.8%   48.5%
7 to 9.5     2,198        75.7%   48.5%
10 to 14     1,228        82.3%   47.3%
more than 14   221        92.8%   47.2%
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

## Python client

```bash
pip install "git+https://github.com/GuoweiWu4279/tabularium-examples#subdirectory=python"
```

```python
import tabularium_markets as tb

# UFC history answers without a key
tb.sql("select method, count(*) as bouts from core.bouts where year(date) = 2026 group by method order by bouts desc")

c = tb.Client("tab_...")
c.table("nfl.closing")                                        # a table as a DataFrame
c.download("nhl.trade", "data", "2026-12-27", "2026-12-27")   # or the Parquet files themselves
```

The rest of it is in [python/](python).

## What the tables are

The leagues share one shape, so code for one works for the next.

| Table | What a row is |
| --- | --- |
| `games`, `markets` | A game with its start, score and winner; a market with how it settled |
| `book_snap`, `book_delta` | Full order books on Kalshi and Polymarket, and every change between them |
| `trade`, `stat` | Every trade; every change of the best price |
| `odds` | A price at Pinnacle, FanDuel, BetRivers, Unibet or Bovada, each time it changed: winners, spreads, totals, player props, futures |
| `closing` | Closing spread, total or moneyline and the final score, one row per game and source |
| `injury` | A change to the injury or availability report, with when it was public |
| `lineup` | Line-ups, inactives, depth charts and starting goalies as they were announced |
| `played` | Who really played, for how long, and why not |
| `official` | Referees, umpires, linespersons |
| `weather` | Forecasts for the stadium before the game, and what was measured |
| `stadium`, `rest` | Where a game is played, with altitude, roof and time zone; days since the last game, miles travelled, time zones crossed |
| `splits` | Share of the bets and of the money on each side at DraftKings, each time it changed |
| `news` | A headline about the team or its players, with when it was public; links, no article text |
| `model` | One row per game with everything known before it, ready to train on |

Tennis also has where its matches were played (`site`), each player's rest and travel before them (`rest`) and the tournaments (`events`).

The UFC has its own: results, round-by-round stats and judges' scores since 1993 (`core`), odds since 2007 (`odds`), Kalshi and Polymarket (`pm`), betting splits (`splits`), rankings, gyms, medical suspensions, full pro records, card changes, weigh-ins, and one row per bout to train on (`model`).

Every column of every table: https://tabularium.markets/datasets

## Use it from Claude, ChatGPT or Cursor

Your assistant finds the tables, reads what their columns mean and asks them in SQL by itself. `mcp.json` is a Cursor / Claude Desktop config. Server: `https://api.tabularium.markets/mcp` (streamable HTTP). Setup for each client: https://tabularium.markets/mcp

## Links

- Docs: https://tabularium.markets/docs · Quickstart: https://tabularium.markets/docs/quickstart
- OpenAPI: https://tabularium.markets/docs/openapi.json
- For AI tools: https://tabularium.markets/llms.txt, https://tabularium.markets/llms-full.txt
- License of the data: https://tabularium.markets/legal/data-license (the code here is MIT)
