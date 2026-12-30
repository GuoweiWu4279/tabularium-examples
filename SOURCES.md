# Where to get historical Kalshi, Polymarket and sports odds data

Every source we found, free and paid: what its own page says it costs, how far back it goes and how it comes. We look again on the first of every month. Ours is always the last row. Know one that is missing, or see a mistake? Open an issue.

## Kalshi

What each source’s own pages said on December 28 and 29, 2026. “Not stated” means we didn’t find it there. Ours are last.

| Source | Price | Trades | Order books | Markets | Comes as |
| --- | --- | --- | --- | --- | --- |
| [Kalshi’s own API](https://docs.kalshi.com/getting_started/historical_data) | Free, no key | Every trade | Only the book as it stands now | All of them | JSON, 1,000 trades a request |
| [Kalshi’s daily files](https://kalshi.com/market-data) | Free, no account | Every trade since June 30, 2021, a file a day | None | All of them | JSON, two files a day |
| [TrevorJS/kalshi-trades](https://huggingface.co/datasets/TrevorJS/kalshi-trades) | Free, CC BY 4.0 | June 2021 to January 2026 | None | 17.5 million | Parquet |
| [RooseveltHonaker/kalshi-trades-data](https://huggingface.co/datasets/RooseveltHonaker/kalshi-trades-data) | Free, license not stated | Yes, dates not stated | None | Not stated | JSON Lines, 318 GB |
| [TimeSeventeen/Kalshi](https://huggingface.co/datasets/TimeSeventeen/Kalshi) | Free on request, for non-commercial research | Every trade, first day not stated | None | All but combos | Parquet, 544 GB |
| [KalshiEye/kalshi-order-book-sample](https://huggingface.co/datasets/KalshiEye/kalshi-order-book-sample) | Free, CC BY-NC 4.0 | One day, October 25, 2026 | Every change of that day | Seven series, NFL and MLB games among them | Parquet, 859 MB |
| [Oddpool](https://docs.oddpool.com/kalshi/overview) | Free, 1,000 calls a month; paid plans take nobody new | Since March 19, 2026 | Snapshots since March 19, 2026 | Not stated | REST API |
| [Synpath](https://www.synpath.dev/tick-data) | Free, with a Google sign-in | Every trade, first day not stated | Every change, an hour a request, first day not stated | All but combos | REST, Python |
| [Bravado](https://docs.bravadotrade.com/kalshi/bulk-export) | $10 a gigabyte, on top of a plan | Passed on from Kalshi’s own API | Every change since May 22, 2026 | All open markets | Parquet, REST, WebSocket |
| [Kalshi Eye](https://kalshieye.com/data/kalshi/) | $79 a month; $149 with order books | Since October 12, 2026 | Every change since October 12, 2026 | All but combos | Parquet, REST, MCP |
| [dirtycode/kalshi-api](https://apify.com/dirtycode/kalshi-api) | $2 per 1,000 trades | Fetched from Kalshi when you run it, 50,000 rows at most | Only the book as it stands now | Not stated | Not stated |
| [FinFeedAPI](https://www.finfeedapi.com/products/prediction-markets-api) | Pay as you go, $25 of credits to start | Yes, first day not stated | Every change, first day not stated | Not stated | Files, REST, WebSocket, MCP |
| [Dune](https://dune.com/data/prediction-markets) | Enterprise plan, price not stated | Since June 2021 | None | Not stated | SQL, API, Snowflake, Databricks, BigQuery, S3 |
| [Allium](https://docs.allium.so/historical-data/predictions/kalshi) | Not stated | Yes, first day not stated | Snapshots, first day not stated | All of them | Tables, asked in SQL |
| [PredictionData](https://predictiondata.dev/) | Full-access plan, price not stated | Not stated | Not stated | Not stated | CSV over HTTP |
| [BMLL](https://www.bmlltech.com/news/press-releases-and-news/bmll-and-kalshi-partner-to-expand-institutional-access-to-prediction-market-data) | For institutions, price not stated | Not stated | Yes, first day not stated | Not stated | Snowflake, SFTP, its own Data Lab |
| [Tabularium](https://tabularium.markets/pricing) | $49 a month; free: one event, UFC 335, and one NFL Sunday | The UFC since February 2025; other sports in part, older days being added | Every change: the UFC since December 17, 2026, other sports since December 26, 2026 | Sports only | Parquet, JSON Lines, REST, SQL, MCP |

More on this page: https://tabularium.markets/kalshi-historical-data

## Polymarket

What each source’s own pages said on December 28 and 29, 2026. “Not stated” means we didn’t find it there. Ours are last.

| Source | Price | Trades | Order books | Markets | Comes as |
| --- | --- | --- | --- | --- | --- |
| [Polymarket’s own API](https://docs.polymarket.com/api-reference/feeds/list-trades) | Free, no key | Every trade of the last three years | Only the book as it stands now | All of them | JSON, 1,000 trades a request |
| [Polymarket US’s daily files](https://www.polymarketexchange.com/time-and-sales.html) | Free, no account | Every trade since October 29, 2025, a file a day | None | Those of Polymarket US, a separate exchange | CSV, two files a day |
| [SII-WANGZJ/Polymarket_data](https://huggingface.co/datasets/SII-WANGZJ/Polymarket_data) | Free, MIT | On-chain, November 21, 2022 to December 23, 2026 | None | All of them | Parquet, 316 GB |
| [Joseph3222/polymarket-orderbook](https://huggingface.co/datasets/Joseph3222/polymarket-orderbook) | Free, CC BY 4.0, with credit to pmxt | February 22 to August 10, 2026 | Every change, February 22 to August 10, 2026, without June 12 to 17 | All of them | Parquet, 1.37 TB |
| [Houroux/polymarket-l2-history](https://huggingface.co/datasets/Houroux/polymarket-l2-history) | Free, license given as “other” | Not stated | The exchange’s own messages, July to December 2026 | Those that pay liquidity rewards | JSON Lines, 422 GB |
| [trentmkelly/polymarket_historical_data](https://huggingface.co/datasets/trentmkelly/polymarket_historical_data) | Free, CC BY 4.0 | Yes, dates not stated | Snapshots and changes, dates not stated | Not stated | Parquet |
| [Oddpool](https://docs.oddpool.com/polymarket/overview) | Free, 1,000 calls a month; paid plans take nobody new | Since March 20, 2026 | Snapshots since March 20, 2026 | Not stated | REST API |
| [Telonex](https://telonex.io/datasets) | $99 a month, for personal use; five free downloads | On-chain, since November 2022 | Every change since October 11, 2025 | Not stated | Parquet, a file a day |
| [PMData](https://pmdata.dev/docs) | $49 a month, for personal use; 600 free downloads | Since March 15, 2026 | Every change since March 15, 2026 | All of them | Parquet, a file per market and day |
| [PredictionData](https://predictiondata.dev/) | $450 a month; $1,250 with order books | On-chain, since November 2022 | Since November 2025 | Not stated | CSV over HTTP |
| [Tardis.dev](https://docs.tardis.dev/historical-data-details/polymarket) | Paid, price not stated; the first day of each month is free | Since May 25, 2026 | Every change since May 25, 2026 | Not stated | CSV, replay API |
| [Kalshi Eye](https://kalshieye.com/data/polymarket/) | $79 a month; $149 with order books | Since October 15, 2026 | Every change since October 15, 2026 | Sports, politics, entertainment and crypto | Parquet, REST, MCP |
| [dirtycode/polymarket-api](https://apify.com/dirtycode/polymarket-api) | $2 per 1,000 trades or past books | Fetched from Polymarket when you run it | Snapshots since July 27, 2026 | Past books of about 50, the largest | Not stated |
| [FinFeedAPI](https://www.finfeedapi.com/products/prediction-markets-api) | Pay as you go, $25 of credits to start | Yes, first day not stated | Every change, first day not stated | Not stated | Files, REST, WebSocket, MCP |
| [Bitquery](https://docs.bitquery.io/docs/examples/polymarket-api/polymarket-historical-data/) | An add-on for the past, price not stated | On-chain, since September 1, 2025; earlier ones as files | None | Not stated | GraphQL, Kafka, Parquet |
| [Dune](https://dune.com/data/prediction-markets) | Enterprise plan, price not stated | Since November 2022 | None | Not stated | SQL, API, Snowflake, Databricks, BigQuery, S3 |
| [Allium](https://docs.allium.so/historical-data/supported-blockchains/evm/polygon/predictions) | Separate license, price not stated | Yes, first day not stated | Snapshots, first day not stated | Not stated | Tables, asked in SQL |
| [Tabularium](https://tabularium.markets/pricing) | $49 a month; free: one event, UFC 335, and one NFL Sunday | The NBA since December 2023, the UFC since January 2024; other sports in part, older days being added | Every change: the UFC since December 17, 2026, other sports since December 26, 2026 | Sports only | Parquet, JSON Lines, REST, SQL, MCP |

More on this page: https://tabularium.markets/polymarket-historical-data

## Sportsbook odds

### By sport

The year the odds begin, at the source that goes back furthest among those we found. Our files come with the paid plans.

|  | Free | For sale | Our files |
| --- | --- | --- | --- |
| [UFC](https://tabularium.markets/datasets/ufc) | 2010, Ultimate UFC Dataset on Kaggle | 2013, US Sports Master | 2007, book by book |
| [NFL](https://tabularium.markets/datasets/nfl) | 1952, Sports Odds History | 2007, Scottfree Sports | 1952, the same lines with scores and game IDs |
| [NBA](https://tabularium.markets/datasets/nba) | 2007, NBA Betting Data on Kaggle | 2007, Scottfree Sports | 2006, spreads and totals |
| [NHL](https://tabularium.markets/datasets/nhl) | 2011, sportsbookreview-scraper, to 2021 | 1998, US Sports Master | 2006, moneylines and totals |
| MLB | 2011, sportsbookreview-scraper, to 2021 | 2006, US Sports Master | None |
| [College football](https://tabularium.markets/datasets/cfb) | 2013, CollegeFootballData.com | 2007, Scottfree Sports | 2006, spreads and totals |
| [College basketball](https://tabularium.markets/datasets/cbb) | 2024, Bet Better, one season | 2007, Scottfree Sports | 2006, spreads and totals |
| [Soccer](https://tabularium.markets/datasets/soccer) | 2000, Football-Data.co.uk | 1998, US Sports Master, MLS only | December 2026, every change |
| [Tennis](https://tabularium.markets/datasets/tennis) | 2000, ATP Tennis on Kaggle, men only | 2020, The Odds API, bigger tournaments | 2021, Pinnacle’s prices |
| [Golf](https://tabularium.markets/datasets/golf) | 1979, Sports Odds History, majors only | 2019, Data Golf | December 2026, every change |
| [Cricket](https://tabularium.markets/datasets/cricket) | 2016, Betfair, the last price of each minute | 2020, The Odds API | December 2026, every change |
| [Esports](https://tabularium.markets/datasets/esports) | CS:GO only, on Zenodo, dates not stated | None found | December 2026, every change |

### By source

What each source’s own pages said on December 28 and 29, 2026. “Not stated” means we didn’t find it there. Ours are last.

| Source | Price | Sports and years | Odds | Comes as |
| --- | --- | --- | --- | --- |
| [Sports Odds History](https://www.covers.com/sportsoddshistory/nfl-game-odds/) | Free, with credit | Nearly every NFL game since 1952; playoff series of MLB since 1903, the NBA since 1969, the NHL since 1979; golf’s majors since 1979 | Spreads and totals, closing ones since 1978; prices on series and majors | Web pages, one a season |
| [Football-Data.co.uk](https://www.football-data.co.uk/data.php) | Free, for personal use | Soccer: 22 European divisions since 2000–01, 16 other leagues since 2012–13 | Up to ten bookmakers; a closing set since 2019–20 | CSV, Excel |
| [NBA Betting Data](https://www.kaggle.com/datasets/cviaxmiwnptr/nba-betting-data-october-2007-to-june-2024) | Free, CC0 | NBA, October 2007 to June 2026 | Spreads, totals, moneylines; no moneylines from January 2023 to June 2025 | CSV |
| [ATP Tennis](https://www.kaggle.com/datasets/dissfya/atp-tennis-2000-2023daily-pull) | Free, CC0 | Men’s tennis, January 2000 to October 2026 | One price for each player, bookmaker not stated | CSV |
| [Ultimate UFC Dataset](https://www.kaggle.com/datasets/mdabbert/ultimate-ufc-dataset) | Free, CC BY 4.0 | Every UFC fight, March 2010 to March 2026 | One moneyline for each fighter; whether closing is not stated | CSV |
| [CollegeFootballData.com](https://collegefootballdata.com/data-availability) | Free key, 1,000 calls a month; more from $1 a month | College football since 2013; men’s college basketball at its sister site, first season not stated | Spreads; which books and what else differs by game | JSON API |
| [nflverse/nfldata](https://github.com/nflverse/nfldata/blob/master/DATASETS.md) | Free, license not stated | NFL since 2006 | One spread and one total a game; whether closing is not stated | CSV |
| [NFL scores and betting data](https://www.kaggle.com/datasets/tobycrabtree/nfl-scores-and-betting-data) | Free, CC BY-NC-SA 4.0 | NFL, odds since 1979 | Not stated | CSV |
| [sportsbookreview-scraper](https://github.com/FinnedAI/sportsbookreview-scraper) | Free, MIT | NFL, NBA, MLB, NHL, 2011 to 2021 | Not stated | JSON, CSV |
| [mlb-odds-scraper](https://github.com/ArnavSaraogi/mlb-odds-scraper) | Free, license not stated | MLB, March 2021 to August 2025 | Spreads, moneylines, totals; opening ones and later ones | One file, 76 MB |
| [Bet Better’s closing odds](https://data.mendeley.com/datasets/5mygfmbjsj/1) | Free, CC BY 4.0 | 14 leagues: the NBA since 2021, the UFC and cricket since 2023, tennis since 2024, most others since 2026 | Closing odds, as chances with the margin taken out | CSV |
| [Betfair](https://betfair-datascientists.github.io/data/usingHistoricDataSite) | Free with an account; finer steps for sale, price not stated | Nearly every market on its exchange since 2016: soccer, tennis, cricket, golf, racing and others | The last price traded, minute by minute; for sale, the order book and volume too | JSON in TAR files |
| [CS:GO Bets Time Series](https://zenodo.org/record/3752101) | Free, CC BY 4.0 | CS:GO, published in April 2020, dates not stated | Several sportsbooks, from HLTV, with times and results | One CSV file, 1.3 MB |
| [SmartStake/nfl-odds-ticks-2026](https://huggingface.co/datasets/SmartStake/nfl-odds-ticks-2026) | Free after signing in, for research and personal projects | NFL, 212 games, September 1 to December 1, 2026 | 112 books and exchanges as they moved before kickoff, player props too | Parquet, 49 GB |
| [OddsPortal](https://www.oddsportal.com/archive/) | Price not stated; you sign up | About 30 sports, soccer more than ten years back in some leagues | Bookmaker by bookmaker: opening, closing and how it moved | Web pages; downloads not stated |
| [Princeton University Library](https://libguides.princeton.edu/sportseconomics/statistics) | Bought by the university; who may use it is not stated | NBA 2006 to 2023, NHL 2008 to 2023, NFL and MLB 2009 to 2023, tennis 2009 to 2024, soccer 2010 to 2024 | Opening and closing | Not stated |
| [US Sports Master](https://huggingface.co/datasets/oliviersportsdata/US-Sports-Master-Historical-Closing-Odds) | For sale on Whop and Gumroad, price not stated; 180 rows free | NHL and MLS since 1998, MLB since 2006, NFL, NBA and college since 2008, WNBA since 2009, UFC since 2013 | Average closing moneylines | CSV, one file a league |
| [Scottfree Sports](https://scottfreellc.github.io/alphapy-sports/data/schema.html) | One payment for each sport, price not stated | NFL, NBA, college football and basketball since 2007, MLB and NHL since 2014 | Closing spreads, moneylines, totals | CSV |
| [BigDataBall](https://www.bigdataball.com/datasets/) | $30 a season for each sport | NBA since 2020–21, NFL since 2020, college basketball since 2022–23, tennis since 2024 | Opening and closing for college basketball; not stated for the rest | Excel |
| [Data Golf](https://datagolf.com/api-access) | $270 a year; one tournament free, the 2021 Masters | Golf since 2019: the PGA Tour, the European Tour and others | Opening and closing, book by book: winner, top finishes, cut, matchups | API: JSON, CSV |
| [SportsDataIO](https://sportsdata.io/historical-odds) | Price not stated | NFL, MLB, NBA, NHL and others since 2019 | As they moved, before and during games; player props and futures since 2020 | API, S3 |
| [The Odds API](https://the-odds-api.com/historical-odds-data/) | $30 to $249 a month | Every sport it has: the NFL and the Premier League since June 6, 2020, the NBA and MLB since late June 2020 | A snapshot every ten minutes, every five since September 2022; player props since May 2023 | JSON API |
| [The Odds Gap](https://theoddsgap.com/data) | $25 a month, or $49 once for all of it to December 13, 2026; one week free | US games since June 4, 2026 | Ten US books, exchanges and offshore books, every 15 minutes; player props since August 4, 2026 | CSV, JSON, Parquet |
| [Tabularium](https://tabularium.markets/pricing) | $49 a month; free: one event, UFC 335, and one NFL Sunday | The NFL since 1952, the NBA, NHL and college since 2006, the UFC since 2007, tennis since 2021; soccer, cricket, esports and golf since December 2026 | Closing lines, the UFC’s with how they moved; since December 2026 every change at five sportsbooks | Parquet, JSON Lines, REST, SQL, MCP |

More on this page: https://tabularium.markets/where-to-get-historical-sports-odds

Free to copy with a link to the page (CC BY 4.0).
