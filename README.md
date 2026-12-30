# Tabularium: sports betting and prediction-market data

[Tabularium](https://tabularium.markets) is a market-data service for the NFL, NBA, NHL, college football and basketball, soccer, cricket, esports, tennis and the UFC: Kalshi and Polymarket order books and trades, sportsbook odds as they changed, closing lines since 1952, injury reports, line-ups, referees, weather, rest and travel, and results, matched to one ID per game, match or bout. Ask it in SQL, download it as Parquet or JSON Lines, or connect an AI assistant to it (MCP).

This repository has code that runs against it, and the numbers we have counted from it so far.

<!-- sources: build_answers.py writes this part -->

**[Where to get historical Kalshi, Polymarket and sports odds data](SOURCES.md)**: every source we found, free and paid, side by side, with what each costs and how far back it goes.

<!-- sources end -->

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
| Soccer | Dec 2026, recorded live | 2025, still being filled in | Dec 2026, recorded live |  | Dec 2026 | 2024 |  | Dec 2026 | Dec 2026 | 2024 | Dec 2026 | 2024 | Dec 2026 | 2020 |
| Tennis | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live | 2021 |  | 2021 |  |  |  |  | Dec 2026 | 2024 | Dec 2026 | 2021 |
| Golf | Dec 2026, recorded live | Dec 2026 | Dec 2026, recorded live |  |  | Dec 2026 |  |  |  |  |  | 2027 |  |  |
| Cricket | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live |  |  | 2023 |  | 2024 |  | 2024 | Dec 2026 | 2024 | Dec 2026 | 2024 |
| Esports | Dec 2026, recorded live | 2024, still being filled in | Dec 2026, recorded live |  |  | 2025 | 2025 |  | Dec 2026 |  |  | 2025 | Dec 2026 | 2025 |

<!-- overview end -->

## Questions it has answered

Each page says how it was counted. The tables behind it are here as CSV, free to quote with a link to the page.

<!-- answers: build_answers.py writes this part -->

**Team records**

- [NFL ATS Records 2026: Every Team Against the Spread](https://tabularium.markets/nfl-ats-records) 12–3–0 best record against the spread this season. Every NFL team’s record against the spread in 2026 and since 2006, updated daily. ([tables](answers/nfl-ats-records))
- [NBA ATS Records 2026–27: Every Team Against the Spread](https://tabularium.markets/nba-ats-records) 22–12–0 best record against the spread this season. Every NBA team’s record against the spread in 2026–27 and since 2006–07, updated daily. ([tables](answers/nba-ats-records))
- [NHL Puck Line Records 2026–27: Every Team Against the Spread](https://tabularium.markets/nhl-puck-line-records) 28–12 best record on the puck line this season. Every NHL team’s record on the puck line in 2026–27 and since 2006–07, updated daily. ([tables](answers/nhl-puck-line-records))
- [College Football ATS Records 2026: Every Team Against the Spread](https://tabularium.markets/college-football-ats-records) 12–2–0 best record against the spread this season. Every FBS college football team’s record against the spread in 2026 and since 2006, updated daily and listed by conference. ([tables](answers/college-football-ats-records))
- [Bowl Game ATS Records by Season, Conference and Team](https://tabularium.markets/bowl-game-ats-records) Bowl favorites have won 65.1% of games since the 2006 season and covered the spread in 50.3%. ([tables](answers/bowl-game-ats-records))
- [College Basketball ATS Records 2026–27: Every Team Against the Spread](https://tabularium.markets/college-basketball-ats-records) 11–2–0 best record against the spread this season. Every Division I basketball team’s record against the spread in 2026–27 and since 2006–07, updated daily and listed by conference. ([tables](answers/college-basketball-ats-records))
- [March Madness ATS Records by Seed, Matchup and Team](https://tabularium.markets/march-madness-ats-records) 6.8 first-round wins a year by a seed of ten or lower. How each seed has done in the NCAA tournament since 2011, straight up and against the spread: the first round seed against seed, from No. ([tables](answers/march-madness-ats-records))

**Favorites and underdogs**

- [How Often Do NFL Favorites Win and Cover the Spread?](https://tabularium.markets/how-often-do-nfl-favorites-win) NFL favorites won 66.3% of 11,884 games and covered the spread in 48.6%, by the closing line since 1979. ([tables](answers/how-often-do-nfl-favorites-win))
- [How Often Do NBA Favorites Win and Cover the Spread?](https://tabularium.markets/how-often-do-nba-favorites-win) NBA favorites won 68.8% of 21,261 games and covered the spread in 50.0%, by the closing line since 2006. ([tables](answers/how-often-do-nba-favorites-win))
- [How Often Do NHL Favorites Win?](https://tabularium.markets/how-often-do-nhl-favorites-win) NHL favorites won 58.8% of 21,043 games, underdogs 41.2%, by the closing moneyline since 2006. ([tables](answers/how-often-do-nhl-favorites-win))
- [How Often Do College Football Favorites Win and Cover?](https://tabularium.markets/how-often-do-college-football-favorites-win) College football favorites won 76.5% of 13,825 games and covered the spread in 50.0%, by the closing line since 2006. ([tables](answers/how-often-do-college-football-favorites-win))
- [How Often Do College Basketball Favorites Win and Cover?](https://tabularium.markets/how-often-do-college-basketball-favorites-win) College basketball favorites won 74.1% of 69,546 games and covered the spread in 50.0%, by the closing line since 2006. ([tables](answers/how-often-do-college-basketball-favorites-win))
- [How Often Do March Madness Favorites Win and Cover?](https://tabularium.markets/how-often-do-march-madness-favorites-win) March Madness favorites have won 71.7% of 1,253 NCAA tournament games since 2007 and covered the spread in 50.9%. ([tables](answers/how-often-do-march-madness-favorites-win))
- [How Often Do FCS Teams Beat FBS Teams?](https://tabularium.markets/how-often-do-fcs-teams-beat-fbs-teams) FCS teams have won 150 of 2,160 games against FBS teams since 2006: 6.9%. ([tables](answers/how-often-do-fcs-teams-beat-fbs-teams))
- [How Often Do Tennis Favorites Win?](https://tabularium.markets/how-often-do-tennis-favorites-win) Tennis favorites won 69.0% of 189,365 singles matches by Pinnacle’s closing price since 2022. ([tables](answers/how-often-do-tennis-favorites-win))
- [How Often Do UFC Favorites Win?](https://tabularium.markets/how-often-do-ufc-favorites-win) UFC favorites won 66.7% of 6,518 fights from 2013 to 2026, by the average closing line. ([tables](answers/how-often-do-ufc-favorites-win))
- [UFC Fighter Betting Records, as Favorite and Underdog](https://tabularium.markets/ufc-fighter-betting-records) $1,607 made on one fighter, the same bet every time. 560 UFC fighters as the favorite and as the underdog: won–lost, profit on every fight at the closing odds, average closing price and how often they go the distance. ([tables](answers/ufc-fighter-betting-records))
- [The Biggest UFC Upsets by Closing Odds, Since 2007](https://tabularium.markets/ufc-biggest-upsets) The 50 biggest upsets in the UFC since July 2007 by closing odds, from Sean Sharaf at +930 down, with date, opponent and how each one ended. ([tables](answers/ufc-biggest-upsets))

**UFC fights**

- [How Often Do UFC Fights Go the Distance? Decision and Finish Rates](https://tabularium.markets/how-often-do-ufc-fights-go-the-distance) 49.2% of 7,720 UFC fights since January 2010 went the distance; 32.1% ended by knockout and 18.0% by submission. ([tables](answers/how-often-do-ufc-fights-go-the-distance))
- [How Often Do UFC Fights Go Over 2.5 Rounds?](https://tabularium.markets/how-often-do-ufc-fights-go-over-2-5-rounds) Three-round UFC fights went over 2.5 rounds 54.3% of the time and over 1.5 67.0%, out of 6,958 since January 2010. ([tables](answers/how-often-do-ufc-fights-go-over-2-5-rounds))
- [How Often Does the Winner of Round 1 Win the Fight?](https://tabularium.markets/ufc-first-round-winner-win-percentage) The fighter who took the first round on the judges’ cards won 72.6% of 2,996 UFC fights that went on, 58.0% as the underdog. ([tables](answers/ufc-first-round-winner-win-percentage))
- [How Often Do UFC Judges Disagree?](https://tabularium.markets/how-often-do-ufc-judges-disagree) On 20.4% of 7,921 rounds the three UFC judges did not all have the same winner. ([tables](answers/how-often-do-ufc-judges-disagree))
- [Does a Reach Advantage Win UFC Fights?](https://tabularium.markets/ufc-reach-advantage-win-percentage) The fighter with the longer reach won 51.5% of 6,593 UFC fights since January 2010, and 60.1% with six inches or more. ([tables](answers/ufc-reach-advantage-win-percentage))
- [How Often Does the Younger Fighter Win in the UFC?](https://tabularium.markets/ufc-age-difference-win-percentage) The younger fighter won 57.5% of 7,624 UFC fights since January 2010, and 70.3% with ten years or more between the two. ([tables](answers/ufc-age-difference-win-percentage))
- [How Often Do Southpaws Win in the UFC?](https://tabularium.markets/ufc-southpaw-win-percentage) Southpaws won 52.6% of 2,150 UFC fights against orthodox fighters since January 2010; the closing odds had given them 51.1%. ([tables](answers/ufc-southpaw-win-percentage))
- [Is There a Home Advantage in the UFC?](https://tabularium.markets/ufc-home-advantage-win-percentage) Outside the United States, fighters at home won 59.7% of 1,226 UFC fights against visitors since February 2010, where the closing odds had given them 54.9%. ([tables](answers/ufc-home-advantage-win-percentage))
- [How Often Do UFC Fighters Who Miss Weight Win?](https://tabularium.markets/ufc-missed-weight-win-percentage) UFC fighters who missed weight won 42.6% of 338 fights since January 2010; the closing odds had given them 47.1%. ([tables](answers/ufc-missed-weight-win-percentage))
- [How Often Do Short-Notice Fighters Win in the UFC?](https://tabularium.markets/ufc-short-notice-win-percentage) UFC fighters who stepped in for somebody won 39.4% of 831 fights since January 2014, and 31.8% with less than a week’s notice. ([tables](answers/ufc-short-notice-win-percentage))
- [How Often Do UFC Fighters Win After Being Knocked Out?](https://tabularium.markets/ufc-win-percentage-after-knockout-loss) UFC fighters won 44.6% of 1,839 fights after a knockout loss since January 2010, and were knocked out again in 23.5%. ([tables](answers/ufc-win-percentage-after-knockout-loss))
- [Ring Rust: How Often Do UFC Fighters Win After a Year Off?](https://tabularium.markets/ufc-ring-rust-win-percentage) UFC fighters won 43.1% of 1,387 fights after a year or more off since January 2010; the closing odds had given them 45.9%. ([tables](answers/ufc-ring-rust-win-percentage))
- [How Often Do UFC Champions Defend Their Title?](https://tabularium.markets/how-often-do-ufc-champions-defend-their-title) UFC champions won 69.7% of 201 title defenses since February 2013, and 68.8% of those they went into as the underdog. ([tables](answers/how-often-do-ufc-champions-defend-their-title))
- [How Often Does the Higher-Ranked UFC Fighter Win?](https://tabularium.markets/how-often-do-higher-ranked-ufc-fighters-win) Between two ranked UFC fighters the higher-ranked one won 55.2% of 1,209 fights since February 2013. ([tables](answers/how-often-do-higher-ranked-ufc-fighters-win))
- [How Often Do Fighters Win Their UFC Debut?](https://tabularium.markets/ufc-debut-win-percentage) Newcomers won 44.2% of 1,328 UFC debuts against somebody who had fought there before, since January 2010. ([tables](answers/ufc-debut-win-percentage))
- [How Often Does the Same Fighter Win a UFC Rematch?](https://tabularium.markets/ufc-rematch-win-percentage) The winner of the first fight won 59.3% of 177 UFC rematches, and 68.0% of those for a title. ([tables](answers/ufc-rematch-win-percentage))
- [How Often Does the Red Corner Win in the UFC?](https://tabularium.markets/ufc-red-corner-win-percentage) The red corner won 57.6% of 7,591 UFC fights since March 2010; the closing odds had given it 55.7%. ([tables](answers/ufc-red-corner-win-percentage))

**Sets, maps and goals**

- [Does Winning the Toss Matter in Cricket?](https://tabularium.markets/does-winning-the-toss-matter-in-cricket) The side that won the toss won 50.8% of 2,487 matches, no more than a coin flip. ([tables](answers/does-winning-the-toss-matter-in-cricket))
- [How Often Does the Map 1 Winner Win the Series in Esports?](https://tabularium.markets/how-often-does-the-map-1-winner-win-the-series) The team that won map 1 won 79.9% of 20,760 best-of-three series and 75.3% of the best of fives. ([tables](answers/how-often-does-the-map-1-winner-win-the-series))
- [How Often Do Best-of-Three Esports Series Go to Map 3?](https://tabularium.markets/how-often-do-best-of-three-series-go-to-map-3) 39.6% of 20,876 best-of-three series went to a third map. Counter-Strike 2, League of Legends, Dota 2, Valorant and more, one by one, and how many maps a best of five takes. ([tables](answers/how-often-do-best-of-three-series-go-to-map-3))
- [How Often Does First Blood Win in LoL and Dota 2?](https://tabularium.markets/first-blood-win-percentage) The team with first blood won 58.1% of 2,743 pro League of Legends games and 55.6% of 2,008 in Dota 2. ([tables](answers/first-blood-win-percentage))
- [How Often Do CS2 Maps Go to Overtime?](https://tabularium.markets/how-often-do-cs2-maps-go-to-overtime) 12.0% of 9,141 pro Counter-Strike 2 maps went to overtime, and 45.5% went over 21.5 rounds. ([tables](answers/how-often-do-cs2-maps-go-to-overtime))
- [How Many Kills Are in a Pro LoL Game?](https://tabularium.markets/how-many-kills-are-in-a-pro-lol-game) Half of pro League of Legends games have 28 kills or more, both teams together; 51.8% of 2,070 went over 27.5. ([tables](answers/how-many-kills-are-in-a-pro-lol-game))
- [How Often Does a Pentakill Happen in Pro LoL?](https://tabularium.markets/how-often-does-a-pentakill-happen-in-pro-lol) In 1.9% of games, about one in 51: 118 of 6,052 pro League of Legends games had a pentakill. ([tables](answers/how-often-does-a-pentakill-happen-in-pro-lol))
- [How Often Do Soccer Games End in a Draw?](https://tabularium.markets/how-often-do-soccer-games-end-in-a-draw) 24.9% of 2,499 games in Europe’s five big leagues ended in a draw. The share for every league with 200 games or more, from the Premier League to MLS, and for the cups. ([tables](answers/how-often-do-soccer-games-end-in-a-draw))
- [How Often Do Soccer Games Go Over 2.5 Goals?](https://tabularium.markets/how-often-do-soccer-games-go-over-2-5-goals) 55.5% of 1,866 games in Europe’s five big leagues went over 2.5 goals. ([tables](answers/how-often-do-soccer-games-go-over-2-5-goals))
- [How Often Do Both Teams Score in Soccer?](https://tabularium.markets/how-often-do-both-teams-score-in-soccer) Both teams scored in 55.6% of 1,866 games in Europe’s five big leagues. ([tables](answers/how-often-do-both-teams-score-in-soccer))
- [How Often Does the Home Team Win in Soccer?](https://tabularium.markets/how-often-does-the-home-team-win-in-soccer) The home team won 44.3% of 2,499 games in Europe’s five big leagues; 24.9% were draws and the away team won 30.8%. ([tables](answers/how-often-does-the-home-team-win-in-soccer))
- [What Are the Most Common Scores in Soccer?](https://tabularium.markets/most-common-soccer-scores) 1–1, 2–1 and 1–0: 10.8%, 9.5% and 7.6% of 1,103 games in Europe’s five big leagues. ([tables](answers/most-common-soccer-scores))
- [How Often Does the First Set Winner Win a Tennis Match?](https://tabularium.markets/tennis-first-set-winner-win-percentage) The player who won the first set won 81.7% of 37,637 best-of-three matches on the ATP and WTA tours. ([tables](answers/tennis-first-set-winner-win-percentage))
- [How Often Do Tennis Matches Go to Three Sets?](https://tabularium.markets/how-often-do-tennis-matches-go-to-three-sets) 35.0% of 37,637 best-of-three matches on the ATP and WTA tours went to a third set. ([tables](answers/how-often-do-tennis-matches-go-to-three-sets))
- [How Often Does a Tennis Match Have a Tiebreak?](https://tabularium.markets/how-often-do-tennis-matches-have-a-tiebreak) 37.4% of best-of-three matches on the ATP tour and 22.5% on the WTA tour have a tiebreak. ([tables](answers/how-often-do-tennis-matches-have-a-tiebreak))
- [How Many Games Are in a Tennis Match on Average?](https://tabularium.markets/how-many-games-are-in-a-tennis-match) 22.5 games in a best-of-three match: 23.4 on the ATP tour, 21.8 on the WTA tour, 37.0 in the men’s Grand Slams. ([tables](answers/how-many-games-are-in-a-tennis-match))
- [How Often Do Tennis Players Retire During a Match?](https://tabularium.markets/how-often-do-tennis-players-retire) 2.7% of 44,306 ATP and WTA matches ended with a retirement, about one in 37. ([tables](answers/how-often-do-tennis-players-retire))

**Player props**

- [What Happens on Kalshi or Polymarket If a Player Doesn’t Play?](https://tabularium.markets/what-happens-to-a-player-prop-if-the-player-does-not-play) 99.6% of such props paid a fair price on Kalshi, none under Polymarket’s old rule. ([tables](answers/what-happens-to-a-player-prop-if-the-player-does-not-play))
- [How Often Do NBA Player Props Go Over?](https://tabularium.markets/how-often-do-nba-player-props-go-over) 48.5% of 21,553 NBA player props went over; their prices had said 50.4%. ([tables](answers/how-often-do-nba-player-props-go-over))
- [How Often Do NFL Player Props Go Over?](https://tabularium.markets/how-often-do-nfl-player-props-go-over) About half the time: 47.5% of 10,825 NFL player props went over, and their prices had said 50.1%. ([tables](answers/how-often-do-nfl-player-props-go-over))
- [How Often Do Anytime Touchdown Scorer Bets Hit?](https://tabularium.markets/how-often-do-anytime-touchdown-scorer-bets-win) 19.3% of 10,413 NFL players with an anytime touchdown market scored: running backs 27.2%, wide receivers 19.2%. ([tables](answers/how-often-do-anytime-touchdown-scorer-bets-win))
- [How Often Do NHL Anytime Goal Scorer Bets Hit?](https://tabularium.markets/how-often-do-anytime-goal-scorer-bets-win) 16.8% of 44,495 NHL players with an anytime goal market scored: wingers 21.3%, centers 20.1%, defensemen 8.4%. ([tables](answers/how-often-do-anytime-goal-scorer-bets-win))

**Rest, injuries and home field**

- [How Often Do NBA Teams Win Without Their Starters?](https://tabularium.markets/how-often-do-nba-teams-win-without-their-starters) NBA teams with two more starters out than the other side won 37.1% of 1,355 games since Dec 17, 2018. ([tables](answers/how-often-do-nba-teams-win-without-their-starters))
- [How Often Do NBA Teams Win on the Second Night of a Back-to-Back?](https://tabularium.markets/nba-back-to-back-win-percentage) NBA teams that had played the night before won 44.8% of 707 games against a team that had not: 48.7% at home, 41.3% on the road. ([tables](answers/nba-back-to-back-win-percentage))
- [How Often Do NHL Teams Win on the Second Night of a Back-to-Back?](https://tabularium.markets/nhl-back-to-back-win-percentage) NHL teams that had played the night before won 40.0% of 588 games against a team that had not: 48.7% at home, 36.9% on the road. ([tables](answers/nhl-back-to-back-win-percentage))
- [How Often Do NFL Teams Win After a Bye Week?](https://tabularium.markets/nfl-bye-week-win-percentage) NFL teams coming off a bye have won 53.8% of 925 games since 1990: 59.7% at home, 47.5% on the road. ([tables](answers/nfl-bye-week-win-percentage))
- [How Often Do Tennis Players Win After a Long Trip?](https://tabularium.markets/tennis-travel-and-rest-win-percentage) Tennis players who had come 3,000 miles or more won 53.1% of 6,640 first matches; 56.2% is usual at their price. ([tables](answers/tennis-travel-and-rest-win-percentage))
- [How Often Do Questionable NBA Players Play?](https://tabularium.markets/how-often-do-questionable-nba-players-play) NBA regulars who were questionable three hours before tip-off played 55.0% of the time: 4,834 of 8,789 since Oct 19, 2021. ([tables](answers/how-often-do-questionable-nba-players-play))
- [How Often Do Questionable NFL Players Play?](https://tabularium.markets/how-often-do-questionable-nfl-players-play) NFL players who were questionable on the last injury report played 66.0% of the time: 1,577 of 2,388 since Sep 5, 2025. ([tables](answers/how-often-do-questionable-nfl-players-play))
- [NFL Home-Field Advantage by Year, Since 1952](https://tabularium.markets/nfl-home-field-advantage-by-year) NFL home teams won 53.2% of their games since 2020, down from 59.6% in 1990 to 1999. ([tables](answers/nfl-home-field-advantage-by-year))
- [NBA Home-Court Advantage by Year, Since 2006–07](https://tabularium.markets/nba-home-court-advantage-by-year) NBA home teams won 54.9% of their games since 2020–21, down from 59.9% in 2006–07 to 2009–10. ([tables](answers/nba-home-court-advantage-by-year))
- [NHL Home-Ice Advantage by Year, Since 2006–07](https://tabularium.markets/nhl-home-ice-advantage-by-year) NHL home teams have won 54.3% of their games since 2006–07, and it has hardly changed. ([tables](answers/nhl-home-ice-advantage-by-year))
- [College Football Home-Field Advantage by Year, Since 2006](https://tabularium.markets/college-football-home-field-advantage-by-year) College football home teams have won 58.7% of their games since 2006, and home field is worth about 2.5 points. ([tables](answers/college-football-home-field-advantage-by-year))
- [College Basketball Home-Court Advantage by Year, Since 2006](https://tabularium.markets/college-basketball-home-court-advantage-by-year) Playing at home is worth about 2.9 points in men’s college basketball, down from 3.8. ([tables](answers/college-basketball-home-court-advantage-by-year))
- [How Many Games Do NBA Starters Miss a Season?](https://tabularium.markets/how-many-games-do-nba-starters-miss) NBA players who average 30 minutes missed 22.1% of regular-season games in 2025–26, about 18 of 82. ([tables](answers/how-many-games-do-nba-starters-miss))
- [How Often Do NHL Teams Win With a Backup Goalie?](https://tabularium.markets/nhl-backup-goalie-win-percentage) NHL teams won 47.0% of 6,861 games with the backup in goal against the other side’s regular goalie. ([tables](answers/nhl-backup-goalie-win-percentage))
- [Conference Tournament Byes: How Often Do Rested Teams Win?](https://tabularium.markets/conference-tournament-bye-win-percentage) In college basketball the rested team won 73.5% of 1,553 conference tournament games against a team that had played the day before, and covered 53.8% of the spreads. ([tables](answers/conference-tournament-bye-win-percentage))

**Referees, weather and altitude**

- [NBA Referee Stats: Home Wins, Covers and Overs](https://tabularium.markets/nba-referee-stats) 2.4 points off the average on overs, typically; luck alone makes 1.7. The NBA referees now working with 200 games or more: how often home teams won and covered and games went over the total, out of 26,217 games since 2006. ([tables](answers/nba-referee-stats))
- [NFL Referee Stats: Home Wins, Covers and Overs](https://tabularium.markets/nfl-referee-stats) 2.6 points off the average on overs, typically; luck alone makes 3.7. The NFL referees now working with 50 games or more: how often home teams won and covered and games went over the total, out of 4,585 games since 2010. ([tables](answers/nfl-referee-stats))
- [NHL Referee Stats: Home Wins and Overs](https://tabularium.markets/nhl-referee-stats) 1.6 points off the average on overs, typically; luck alone makes 1.7. The NHL referees now working with 200 games or more: how often home teams won and games went over the total, out of 26,478 games since 2006. ([tables](answers/nhl-referee-stats))
- [How Do Wind and Cold Affect NFL Totals?](https://tabularium.markets/how-do-wind-and-cold-affect-nfl-totals) With 10 mph of wind or more in the forecast, 42.8% of 1,305 outdoor NFL games went over the closing total. ([tables](answers/how-do-wind-and-cold-affect-nfl-totals))
- [Does Altitude Give the Home Team an Advantage?](https://tabularium.markets/altitude-home-advantage) College basketball teams at 4,000 feet or more won 74.2% of 2,696 home games against visitors from low ground; their ratings gave them 68.7%. ([tables](answers/altitude-home-advantage))

**Scores and overtime**

- [How Often Does the Over Hit? NFL, NBA, NHL and College](https://tabularium.markets/how-often-does-the-over-hit) The over hit in 49.4% of 11,809 NFL games since 1979, 49.7% in the NBA, 48.8% in the NHL, 49.5% in college football and 49.8% in college basketball. ([tables](answers/how-often-does-the-over-hit))
- [NFL Key Numbers: Most Common Margins of Victory and Totals](https://tabularium.markets/nfl-key-numbers) 14.7% of NFL games in the last ten full seasons ended three points apart and 8.5% seven. ([tables](answers/nfl-key-numbers))
- [How Often Do Games Go to Overtime? NHL, NBA, NFL and College](https://tabularium.markets/how-often-do-games-go-to-overtime) 23.0% of NHL games go to overtime, 5.7% of NBA games, 5.8% of NFL games, 6.0% in college basketball and 4.0% in college football. ([tables](answers/how-often-do-games-go-to-overtime))
- [Do NFL Primetime Games Go Under?](https://tabularium.markets/do-nfl-primetime-games-go-under) 47.6% of 1,036 NFL primetime games since 2006 went over the closing total, and 43.3% since 2019. ([tables](answers/do-nfl-primetime-games-go-under))

**Exchanges and sportsbooks**

- [How Many Legs Does a Kalshi Parlay Have?](https://tabularium.markets/how-many-legs-does-a-kalshi-parlay-have) The average parlay people asked Kalshi to price on Sunday, December 27, 2026 had 9.5 legs, and half had 7 or fewer. ([tables](answers/how-many-legs-does-a-kalshi-parlay-have))
- [Kalshi vs Polymarket vs Sportsbooks: Whose Odds Are Best?](https://tabularium.markets/kalshi-vs-polymarket-vs-sportsbook-odds) $102.63 for $100 back, at Pinnacle. What the same bet cost at Kalshi, Polymarket, Pinnacle, FanDuel, BetRivers and Bovada, at the same moment, fees included: 69 NFL, NBA, NHL and college football games so far. ([tables](answers/kalshi-vs-polymarket-vs-sportsbook-odds))
- [Kalshi Polymarket Arbitrage: How Often Is It Really There?](https://tabularium.markets/kalshi-polymarket-arbitrage) Buying one team on Kalshi and the other on Polymarket cost less than $1 with fees 2,030 times in 88 games, for 641 seconds in all. ([tables](answers/kalshi-polymarket-arbitrage))
- [Kalshi Trading Volume by Sport and League](https://tabularium.markets/kalshi-volume-by-sport) 179.5B contracts traded. Basketball is the most traded sport on Kalshi: 39.7 billion of 179.5 billion contracts so far. ([tables](answers/kalshi-volume-by-sport))
- [Most Traded Games on Kalshi and Polymarket](https://tabularium.markets/most-traded-games-kalshi-polymarket) $61.6M on Bills vs. Broncos, the most on one exchange in seven days. Bills vs. ([tables](answers/most-traded-games-kalshi-polymarket))
- [Largest Sports Bets on Kalshi and Polymarket](https://tabularium.markets/largest-sports-bets-kalshi-polymarket) $2.6M on Packers to win, in one go. The largest sports bet of the last 30 days: $2,605,830 on Packers to win (Bills vs. ([tables](answers/largest-sports-bets-kalshi-polymarket))
- [Sports Prediction Markets Weekly: Volume, Upsets, Largest Bets](https://tabularium.markets/sports-prediction-markets-weekly) December 21–27, 2026 on Kalshi and Polymarket: Patriots vs. Chiefs was the most traded game ($74.5 million on Kalshi and $3.7 million on Polymarket), Thunder over Rockets the biggest upset at 9¢. ([tables](answers/sports-prediction-markets-weekly))
- [Are Prediction Markets More Accurate Than Sportsbooks?](https://tabularium.markets/are-prediction-markets-more-accurate-than-sportsbooks) They come out level. Of the same 5,918 NFL, NBA, NHL and college football games Kalshi picked 67.0% of the winners and the sportsbooks 67.1%; of 671 UFC fights 70.0% and 70.2%, Polymarket 70.0%. ([tables](answers/are-prediction-markets-more-accurate-than-sportsbooks))
- [Kalshi vs Polymarket: How Accurate Are They on Sports?](https://tabularium.markets/how-accurate-are-kalshi-and-polymarket) The favorite on Polymarket won 66.8% of 8,577 NFL, NBA, NHL and college football games, and its price had said 67.1%. ([tables](answers/how-accurate-are-kalshi-and-polymarket))

**Calculators**

- [Kalshi Fee Calculator](https://tabularium.markets/kalshi-fee-calculator) $1.75 for 100 contracts at 50¢. What a trade on Kalshi costs: type in the contracts and the price, say whether the order waits, and see the fee, the profit and how often it has to win. ([tables](answers/kalshi-fee-calculator))
- [Polymarket Fee Calculator](https://tabularium.markets/polymarket-fee-calculator) $1.25 for 100 shares at 50¢, on sports. What a trade on Polymarket costs, on polymarket.com and on Polymarket US: type in the shares and the price and see the fee, the profit and how often it has to win. ([tables](answers/polymarket-fee-calculator))
- [Kalshi Polymarket Arbitrage Calculator](https://tabularium.markets/kalshi-polymarket-arbitrage-calculator) 97¢ at most for both sides of an even game. Type in a price on Kalshi and the price of the other side on Polymarket: what is left after both fees, how many to buy on each, and the most the second side may cost. ([tables](answers/kalshi-polymarket-arbitrage-calculator))

**Picking winners**

- [Can Machine Learning Predict NFL Games?](https://tabularium.markets/can-machine-learning-predict-nfl-games) Two standard models picked 64.6% and 64.9% of the winners in 5,620 NFL games. ([tables](answers/can-machine-learning-predict-nfl-games))
- [Can Machine Learning Predict NBA Games?](https://tabularium.markets/can-machine-learning-predict-nba-games) Two standard models picked 66.0% and 66.1% of the winners in 12,979 NBA games. ([tables](answers/can-machine-learning-predict-nba-games))
- [Can Machine Learning Predict NHL Games?](https://tabularium.markets/can-machine-learning-predict-nhl-games) Two standard models both picked 58.6% of the winners in 13,123 NHL games, the favorite by the closing moneyline 59.9%. ([tables](answers/can-machine-learning-predict-nhl-games))
- [Can Machine Learning Predict College Football Games?](https://tabularium.markets/can-machine-learning-predict-college-football-games) Two standard models picked 71.8% and 71.2% of the winners in 7,682 college football games, the favorite by the closing spread 73.5%. ([tables](answers/can-machine-learning-predict-college-football-games))
- [Can Machine Learning Predict College Basketball Games?](https://tabularium.markets/can-machine-learning-predict-college-basketball-games) Two standard models picked 72.4% and 72.2% of the winners in 52,009 college basketball games, the favorite by the closing spread 73.1%. ([tables](answers/can-machine-learning-predict-college-basketball-games))
- [Can Machine Learning Predict UFC Fights?](https://tabularium.markets/can-machine-learning-predict-ufc-fights) Two standard models trained on UFC records, stats and rankings picked the winner in 62.1% and 62.4% of 4,279 fights. ([tables](answers/can-machine-learning-predict-ufc-fights))
- [How Accurate Are Tennis Elo Ratings?](https://tabularium.markets/how-accurate-are-tennis-elo-ratings) Our Elo ratings picked the winner in 67.7% of 116,592 singles matches since January 2024, Pinnacle’s closing odds in 69.2%. ([tables](answers/how-accurate-are-tennis-elo-ratings))
- [How Accurate Are Esports and Cricket Odds?](https://tabularium.markets/how-accurate-are-esports-and-cricket-odds) The favorite at the closing price won 69.0% of 21,883 esports matches and 66.8% of 1,989 in cricket, more than our ratings or a trained model picked. ([tables](answers/how-accurate-are-esports-and-cricket-odds))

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
