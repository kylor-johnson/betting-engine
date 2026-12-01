# R32 — How the games changed, and which betting assumptions it breaks (NFL, CFB, NBA)

Written 2026-11-30. Read-only research. Tags:
- **[DATA]**: measured by a credible source, or by my own count from a public dataset (shown as "own calc", with the dataset URL).
- **[OPINION]**: an analyst's view, a claim I could not check, or my own inference.

**Own-calc datasets:**
- NFL: nflverse `games.csv` (https://github.com/nflverse/nfldata/raw/master/data/games.csv), covering 1999 through 2026 Week 12. It uses nflverse `spread_line`, which is a consensus close-ish line and not a single book's close. NFL play-by-play also comes from nflverse (https://github.com/nflverse/nflverse-data/releases/tag/pbp), seasons 2015/18/21/23/24/25/26. All are regular season only unless I say otherwise.
- NBA and college football: ESPN public scoreboard API (https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=YYYYMMDD and .../football/college-football/scoreboard?groups=80). NBA is regular season only. CFB is FBS weeks 1-15, including FBS-vs-FCS games.

**Check on my own calc:** my play-by-play count of 2025 60+ yard field goals is 12 made of 22 tried. That matches PFT's figure exactly (https://www.nbcsports.com/nfl/profootballtalk/rumor-mill/news/nfl-kickers-went-12-for-22-on-field-goals-60-yards-and-longer-in-2025).

---

## NFL

### 1. Fourth downs, two-point tries, and key numbers

**Fourth-down go rate.** Own calc from nflverse play-by-play. The base is 4th-down plays that were a run, pass, punt or field goal attempt; penalties are excluded. [DATA]

| Season | Go rate, all 4th downs | Go rate, 4th-and-1 | Go-for-its per team-game | 2-pt tries as % of TDs | XP make % |
|---|---|---|---|---|---|
| 2015 | 12.4% | 42.9% | 0.92 | 7.1% | 94.2% |
| 2018 | 14.8% | 56.1% | 1.04 | 9.5% | 94.3% |
| 2021 | 20.8% | 69.7% | 1.46 | 10.8% | 93.4% |
| 2023 | 19.6% | 66.5% | 1.46 | 9.8% | 95.9% |
| 2024 | 20.0% | 70.4% | 1.40 | 9.7% | 95.8% |
| 2025 | 23.3% | 76.3% | 1.62 | 9.2% | 95.9% |
| 2026 (thru Wk 12) | 19.8% | 73.2% | 1.42 | 8.7% | 95.6% |

- PFF counts a record 30.75 fourth-down attempts per team in 2025, against 16.72 ten years earlier (https://www.foxsports.com/stories/nfl/why-nfl-offenses-going-fourth-down-more-than-ever). PFF's definition is broader than mine. [DATA]
- **The big step came in 2018-2021, not recently.** The go rate roughly doubled between 2015 and 2021, then went flat around 20%. 2025 was a high-water mark, and 2026 is back near 20%.
- **Two-point tries did not take off.** They have stayed around 9-11% of touchdowns since 2018, so this is not a driver of new margins. [DATA, own calc]

**Margin frequencies by era.** Own calc from nflverse games, all games including playoffs. [DATA]

| Era | Games | 3 | 7 | 6 | 10 | 14 | 4 | 1 | 2 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1999-2014 | 4,248 | 15.3% | 9.3% | 5.3% | 6.0% | 4.7% | 5.1% | 3.9% | 3.7% | 3.3% |
| 2015-2017 | 801 | 14.9% | 9.2% | 8.0% | 4.6% | 5.0% | 4.2% | 3.9% | 3.7% | 3.9% |
| 2018-2022 | 1,372 | 14.8% | 8.7% | 6.6% | 5.3% | 5.6% | 4.5% | 4.5% | 4.5% | 4.7% |
| 2023-2026 | 1,033 | 15.3% | 7.9% | 6.6% | 4.1% | 4.5% | 5.2% | 4.5% | 5.3% | 4.2% |
| **2018-2026** | 2,405 | **15.0%** | **8.4%** | 6.6% | 4.8% | 5.2% | 4.8% | 4.5% | 4.9% | 4.5% |

- **3 has NOT faded.** It sits at about 15% in every era. Single seasons are noisy: 10.5% in 2019, 16.9% in 2018 and 2022, 17.4% in 2026 so far.
- **7 has faded.** It went from about 9.3% to about 8.4% since 2018, and about 7.9% since 2023.
- **Points around 7 gained.** 6, 8 and 2 all rose: 6 went from 5.3% to 6.6%, 8 from 3.3% to 4.5%, 2 from 3.7% to 4.9%.
- **Probable cause.** The 2015 move of the extra point to the 15-yard line, plus more go-for-it and two-point decisions, splits 7s into 6s and 8s. [OPINION; Covers also ties the shift to missed and skipped XPs: https://www.covers.com/nfl/key-numbers]
- **Other studies agree.** DeucesCracked (1999-2025, 7,276 games) has 7 at 9.4%, 9.7%, 9.1% and 7.7% across 1999-05, 06-12, 13-19 and 20-25. It has 3 at 16.5%, 14.9%, 13.9% and 15.2% (https://www.deucescracked.com/blog/nfl-margin-of-victory-data-1999-2025). [DATA]
- **The band a Wong teaser "buys" did not shrink.** That band is margins of 3 through 7. It covered 38.5% of games in 1999-2017 and 39.1% in 2018-2026 (own calc). Losing some 7s was offset by gaining 6s and 4s. [DATA]

**Wong teaser legs.** These are 6-point legs on favorites of -7.5 to -8.5 and underdogs of +1.5 to +2.5. Own calc using the nflverse spread. [DATA]

| Era | Legs W-L-P | Leg win % |
|---|---|---|
| 1999-2014 | 470-174-4 | 73.0% |
| 2015-2017 | 154-40-2 | 79.4% |
| 2018-2022 | 226-73-0 | 75.6% |
| 2023-2026 | 229-78-0 | 74.6% |
| **2018-2026** | **455-151** | **75.1%** |

By season:

| 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| 71.9% | 71.4% | 80.3% | 84.4% | 69.1% | 76.2% | 74.7% | 72.7% (72-27) | 75.5% |

**The split by role is the real finding.** [DATA, own calc; samples are small]

| Leg type | 1999-2017 | 2018-2026 | 2023-2026 |
|---|---|---|---|
| Favorite legs (-7.5 to -8.5) | 74.3% | **70.9%** (144-59) | 52-30, **63%** |
| Underdog legs (+1.5 to +2.5) | 74.5% | **77.2%** (311-92) | 177-48, **79%** |
| Home favorite legs | — | **69.2%** (99-44) | — |

- **Break-even.** A 2-team 6-point teaser at -110 needs 72.4% per leg. At -120 it needs 73.8% (https://www.teamrankings.com/blog/sports-betting/teasers-betting-nfl-key-numbers-wong). [DATA, arithmetic]
- **Wong's original numbers (1999-2010)** were home favorites 75%, home dogs 74%, road dogs 74%, and road favorites only 63% (same TeamRankings URL). [DATA]
- **Leg totals filter.** Legs with a game total of 49 or less won 76.3% in 2018-2026, against 75.1% for all legs (own calc). [DATA]
- **Recent records from sportsbooks or analysts.** I found no Unabated or Stanford Wong season-by-season record. Search turned up only strategy explainers. Evidence there is thin.
- **Margin of error.** The standard error on about 600 legs is about ±1.8 points, and about ±3.5 points on the roughly 200 favorite legs. The favorite-leg decline is suggestive, not proven. [OPINION]

### 2. Kickoffs, kicking, and scoring

**Rules.**
- 2024 brought the "dynamic kickoff."
- 2025 moved the touchback to the 35. ESPN Research: drives from the 35 averaged 2.21 points over 10 seasons, against 1.97 from the 30, a 12% gain (https://www.nfl.com/news/looking-at-tweak-to-kickoff-other-rules-changes-for-2025-season). [DATA]

**Kickoffs and kicking by season.** Own calc from play-by-play. [DATA]

| Season | KO touchback % | Avg start after KO (own yard line) | FG 50+ tries per game | FG 50+ make % | FG 60+ made/tried |
|---|---|---|---|---|---|
| 2015 | 56.0% | 22.0 | 0.62 | 65.0% | 1/6 |
| 2018 | 60.8% | 25.4 | 0.59 | 63.8% | 2/5 |
| 2021 | 57.5% | 25.2 | 0.67 | 65.9% | 4/9 |
| 2023 | 73.0% | 25.3 | 0.85 | 68.7% | 5/9 |
| 2024 | 64.3% | **29.8** | **1.03** | 69.9% | 4/15 |
| 2025 | 20.7% | **30.7** | 0.98 | 68.8% | **12/22** |
| 2026 | 16.1% | 30.3 | **1.12** | 69.3% | 4/12 |

- Returns rose to about 76% of kickoffs in 2025 (https://www.pff.com/news/nfl-kickoffs-are-evolving-as-returns-surged-in-2025). [DATA]
- **Starting position jumped about 4.5 yards in 2024 and about 1 more yard in 2025.** 50+ yard field goal tries nearly doubled. Field goal range now effectively starts near the opponent's 40.
- Kickers themselves credit the kickoff rule for part of the long-field-goal surge (https://cbssports.com/nfl/news/why-nfl-is-seeing-more-long-field-goals-kickers-admit-rule-change-adding-distance-to-kicks). [OPINION]

**Scoring and totals.** Regular season; own calc from nflverse games. "Over" is against the nflverse total line. [DATA]

| Season | Combined points | Avg total line | Over % |
|---|---|---|---|
| 2019 | 45.6 | 45.1 | 50.2% |
| 2020 | 49.6 | 48.1 | 50.6% |
| 2021 | 46.0 | 46.5 | 46.1% |
| 2022 | **43.8** | 44.1 | **44.4%** |
| 2023 | **43.5** | 42.9 | 45.9% |
| 2024 | 45.8 | 44.3 | **53.9%** |
| 2025 | 46.0 | 44.9 | **52.2%** |
| 2026 (thru Wk 12) | 46.1 | 45.0 | 52.8% |

- The 2022-23 dip was real, and the rebound came with the 2024 kickoff change.
- **The market has lagged for three straight seasons.** Overs hit 52-54% in 2024-26, and lines have run about 1-1.5 points short of actual scoring.

### 3. Pass rate, pace, quarterbacks, overtime

- **Neutral pass rate is flat.** This is 1st and 2nd down, win probability 20-80%, outside the last 2 minutes of each half. It was 52.1% in 2015, 52.5% in 2018, 52.4% in 2023, 51.4% in 2024, 51.8% in 2025 and 51.1% in 2026 (own calc). [DATA]
  - The "run game resurgence" is about a 1-point drift, not a regime change.
  - Plays per game fell slightly, from 127.3 scrimmage plays (2015) to about 121-123 (2024-26).
- **Two-high safety shells.** These rose through 2021-23, per widespread reporting. I did not find a clean free time series. [OPINION; evidence thin]
- **Quarterback churn is permanently high.** Starting quarterbacks used: 69 in 2022 (record) and 67 in 2023 (https://global.espn.com/nfl/story/_/id/41107375/nfl-backup-quarterback-crisis-qb2-qb3-depth-charts-joe-flacco-aaron-rodgers). The search summary also gave 66 for 2024 (AP) and 63 for 2025 (TSN), but I could not open those sources. [DATA for 2022-23; partly checked]
- **Overtime.** From 2025, both teams get a possession in regular-season overtime, and the period stays 10 minutes, so ties are still possible (https://www.nbcsports.com/nfl/profootballtalk/news/2025-nfl-overtime-rules-how-does-it-work-rule-changes-for-2025-season-explained). [DATA]
  - Overtime rate was 5.6% of games in 2025 and 7.3% in 2026 so far. Ties: 1 in 2025 and 1 in 2026 (own calc). [DATA]
  - Effect on final margins: too early to measure. A guaranteed second possession should make 3-point overtime finishes a little less common and 6/7/8 a little more common. [OPINION]

### 4. Home field

Regular season, non-neutral games. "Avg home spread" is the average nflverse spread line, i.e. what the market gives home teams. Own calc. [DATA]

| Season | Home margin | Home win % | Avg home spread |
|---|---|---|---|
| 2010-14 avg | ~+2.7 | ~57.5% | ~+2.45 |
| 2019 | -0.05 | 51.8% | +1.78 |
| 2020 | +0.14 | 50.2% | +1.08 |
| 2021 | +1.57 | 50.9% | +1.72 |
| 2022 | +2.12 | 56.2% | +1.67 |
| 2023 | +2.71 | 55.8% | +1.68 |
| 2024 | +1.72 | 52.4% | +1.51 |
| 2025 | +2.18 | 53.6% | +1.58 |
| 2026 | +0.69 | 52.1% | +1.77 |

- RG.org has 2012-25 home margin at +1.99, falling from 2.52 (2012-16) to 2.08 (2021-25) (https://rg.org/research/sports-data-analysis/nfl-home-teams-have-won-55-4-since-2012-an-edge-worth-two-points). The page returned 403; this is from the search summary. [DATA]
- **Reading.** Home field is worth about 1.5-2 points now, not 3. The market already prices about 1.6.
- The raw home margin includes team quality, because better teams are not randomly assigned home games. True home edge is likely about 1.5. [OPINION]

---

## College football

### 5. Clock, rules, portal, playoff

**2023 clock rule** (clock runs after first downs except in the last 2 minutes of each half).
- The NCAA rules editor estimated about 4.5 fewer plays per game. Combined plays fell to about 175 from about 179 (https://www.cbssports.com/college-football/news/college-football-offenses-continue-declining-in-key-categories-resulting-in-lowest-scoring-season-since-2009). [DATA]

**Scoring trend.** FBS games, own calc from ESPN. [DATA]

| Season | Mean combined points | Median |
|---|---|---|
| 2016 | 58.2 | 56 |
| 2018 | 57.6 | 56 |
| 2019 | 56.0 | 55 |
| 2021 | 55.2 | 54 |
| 2022 | 54.8 | 55 |
| 2023 | 53.8 | 54 |
| 2024 | 53.9 | 52 |
| 2025 | 53.0 | 52 |
| 2026 | 52.8 | 52 |

- Scoring is down about 5 points a game over a decade, and the clock rule was one step in a longer slide.
- CBS called 2023 the lowest-scoring season in years, at 27.8 points per team (same CBS URL). [DATA]

**Other rules.**
- 2024: helmet radios (coach to one player) and tablets.
- 2025: injury-faking penalty charges a timeout; one timeout per team from the third overtime on; helmet radios extended to FCS (https://www.cbssports.com/college-football/news/fake-injury-crackdown-overtime-timeout-limits-headline-college-football-rule-changes-set-for-2025-season). [DATA]
- I could not confirm a separate "2-minute timeout" rule for 2024. Treat that as unverified.

**Margins.** 3 and 7 are weaker key numbers in college: 3 ran 7.6-11.4% and 7 ran 7.3-8.5% in 2016-2026 (own calc). [DATA]

**Home margin.** The raw ESPN home margin (+7.6 to +9.8) is mostly scheduling, since FBS teams host FCS and weak non-conference teams. It is not a measure of home field. [DATA, but not usable as home field]

**Transfer portal.**
- Returning production nationally has fallen about 23 points since the 2021 peak. Connelly also says SP+ now gives recruiting rankings much less weight and counts transfers by their prior production (https://www.espn.com/college-football/story/_/id/48259759/college-football-returning-production-2026-notre-dame-texas). [DATA for the number; OPINION for the model view]
- Connelly says priors are still predictive in the portal era. I found no independent test of whether preseason ratings got less accurate. [OPINION; evidence thin]

**12-team playoff.**
- 2024 first round: home teams went 4-0 straight up and 4-0 against the spread, winning by 19.2 a game. Bye teams went 0-4 in the quarterfinals (https://www.si.com/college/boise-state/football/college-football-playoff-bracket-results-top-four-seeds-all-stumble-in-quarterfinals-01jgptxk1vvt and https://africa.espn.com/espn/betting/story/_/id/42853716/2024-college-football-playoff-bracket-odds-lines-spread). [DATA, n=8]
- 2025 results: not found.

**Bowl opt-outs.**
- Lines move several points on opt-outs; for example, Alabama went from 10 to 13.5 (https://www.pff.com/news/bet-college-football-bowl-games-betting-market-update-2). [DATA, anecdote]
- Action Network argues the move is usually priced in by the time it is public (https://www.actionnetwork.com/ncaaf/bowl-game-betting-tips-has-following-big-line-moves-worked). [OPINION]
- There is no systematic 2024-25 bowl ATS dataset. Evidence is thin.

**Realignment** (Big Ten/SEC at 16-18 teams, Pac-12 rebuild). Conference-level priors from before 2024 do not carry over. No data on betting effect. [OPINION]

---

## NBA

### 6. Rest, injuries, reporting

- **Star games missed.**
  - Stars missed 10.6 games a season on average in the 1990s and 23.9 in the 2020s. A league-commissioned study found no lower injury rate when players rested (https://www.nba.com/news/nba-sends-data-load-management-study, Jan 2024). [DATA]
  - In the first 4 weeks of 2025-26, stars (All-Star or All-NBA in the past 3 seasons) missed more than 200 games, more than twice the 2024-25 pace. 32 of 45 had missed at least one game (https://awfulannouncing.com/nba/stars-miss-200-games-november.html, citing Haberstroh). [DATA]
  - The 65-game award rule has not clearly raised games played (https://www.theringer.com/2026/04/06/nba/nba-65-game-rule-mvp-awards-luka-doncic-cade-cunningham-injury). [OPINION; mixed evidence]
- **Injury report timing (official).**
  - Status due by 5 p.m. local the day before a game.
  - Game-day report due 11 a.m.-1 p.m. local, or 8-10 a.m. for tips at 5 p.m. or earlier.
  - Second night of a back-to-back: due by 1 p.m. game day.
  - Source: https://official.nba.com/nba-injury-report-2025-26/. [DATA]
  - The 2025 betting-integrity changes added 15-minute public updates (per the ESPN/Shams result above). Partly checked.
- **What a star absence is worth to the spread.** Bookmaker surveys put the top players at about 4.5-5 points; Jokic was about 5.15, Embiid 4.5, Giannis 4.4. Second-tier stars are about 3 (https://www.thescore.com/nba/news/3531319/nba-playoff-injury-woes-how-much-are-stars-worth-to-their-teams). [OPINION — survey of books, not measured]

### 7. Threes, pace, scoring, home court

**League per-game trends** from Basketball-Reference (https://www.basketball-reference.com/leagues/NBA_stats_per_game.html). [DATA]

| Season | Pace | Points | 3PA | 3PA share of shots |
|---|---|---|---|---|
| 2014-15 | 93.9 | 100.0 | 22.4 | 26.8% |
| 2018-19 | 100.0 | 111.2 | 32.0 | 35.9% |
| 2022-23 | 99.2 | 114.7 | 34.2 | 38.7% |
| 2024-25 | 98.8 | 113.8 | 37.6 | 42.2% |
| 2025-26 | 99.4 | 115.6 | 37.0 | 41.5% |
| 2026-27 (in progress) | 98.2 | 112.8 | 37.9 | 43.2% |

- Pace has been flat since 2019. Scoring growth since then comes from efficiency and threes, not pace.

**Totals, variance and home court.** Own calc from ESPN; home columns exclude neutral sites. [DATA]

| Season | Mean total | Total SD | Margin SD | Home win % | Home margin |
|---|---|---|---|---|---|
| 2014-15 | 200.1 | 19.4 | 13.5 | 57.5% | +2.41 |
| 2016-17 | 211.3 | 20.4 | 13.7 | 58.4% | +3.14 |
| 2018-19 | 222.6 | 21.0 | 14.4 | 59.2% | +2.72 |
| 2021-22 | 221.3 | 20.2 | 15.3 | 54.4% | +1.72 |
| 2022-23 | 229.5 | 19.8 | 13.7 | 58.1% | +2.52 |
| 2023-24 | 228.6 | 20.8 | 15.6 | 54.3% | +2.14 |
| 2024-25 | 227.2 | 21.2 | 15.8 | 54.5% | +1.69 |
| 2025-26 | **230.7** | 21.6 | **16.4** | 55.5% | +1.71 |
| 2026-27 (thru Nov 29) | 225.7 | 19.5 | 15.9 | 51.5% | +1.39 |

- **Margins are wider.** Margin spread rose from about 13.5 to about 16.
- **Home court is about 1.7 points now,** down from about 2.5-3.
- **Back-to-backs.** Average per team: 13.3 (2022-23), 14.0 (2023-24), 14.9 (2024-25), 14.4 (2025-26) and 14.2 (2026-27) (https://www.hoopsrumors.com/2025/08/nba-teams-average-14-4-back-to-backs-in-2025-26.html and https://frontofficesports.com/nba-trims-back-to-back-games-before-big-national-contests-again/). [DATA] Down from about 19-20 a decade ago. [OPINION; I did not find a source for the older figure]
- **NBA Cup (since 2023).** Group games count toward the regular season, and point differential is a tiebreaker. That may give an incentive to run up scores late in group games. I found no ATS or totals study. [OPINION; evidence thin]

---

## 8. What each change means for the model

| Change | Model rule |
|---|---|
| 7 fading, 6/8/2 rising; 3 steady | **Use 2018+ data only for NFL key-number frequencies** when pricing half-point and teaser value. Value 3 as before. Value the 7 ↔ 7.5 and 6.5 ↔ 7.5 hooks lower, and 6/8 higher. |
| Wong legs: dogs ≈77%, favorites ≈71% (home favorites 69%) since 2018 | Wong as a whole still clears the -120 break-even (75.1% vs 73.8%), but **only the underdog legs clear it clearly**. Make the favorite leg prove itself: prefer road favorites and low totals, or require an extra edge signal. Re-check every season; the samples are small. |
| Kickoff to the 35, starts about 30.5, 50+ FG tries doubled | **Do not train NFL totals or team totals on pre-2024 data without an era adjustment** of about +1.5-2 points per game. Overs hit 52-54% in 2024-26, so use a season-to-date correction on the total line. |
| Long-FG range | Field goal range now starts around the opponent's 40, so close games end more often on 3. Do not let lower 7 frequency talk the model out of valuing 3. |
| 4th-down go rate doubled 2015-21, flat since | Use team-specific 4th-down aggression (2023+) in game simulations. League-wide it is a solved step change, not an ongoing trend. |
| QB churn (63-69 starting QBs a season) | Expect a backup in a meaningful share of games. Price quarterback news at report time; the market is fast here. |
| NFL home field about 1.5-2 | Use about 1.6 home points, not 3. Do not use old 3-point "rule of thumb" spreads in any pre-2019 backtest without re-centering. |
| CFB clock rule plus a decade-long scoring slide | **Train CFB totals on 2023+ (clock era)**, or adjust older seasons down about 1-2 points. Do not use 3/7 key-number logic from the NFL in college. |
| Portal and realignment | Shrink preseason ratings harder toward the mean. Weight in-season data sooner (from about week 3-4). Rebuild conference priors from 2024+. |
| CFP and bowls | Price opt-out news at announcement time. Treat bowls and the CFP as a separate, low-sample regime. Do not carry over pre-2024 bowl trends. |
| NBA star absences up, reports due day-before 5 p.m. / game-day 1 p.m. | **News on star rest must be priced at report time.** Re-run picks after each report window. Any NBA pick made before the game-day report should carry an "unconfirmed availability" flag. |
| NBA scoring up about 30 points since 2015, pace flat since 2019 | Use season-to-date or last-2-seasons totals only. Never pool pre-2019 totals. |
| NBA margin spread wider (about 16) | Widen NBA spread and team-total distributions; older variance settings understate blowouts and big misses. |
| NBA home court about 1.7 | Use about 1.5-2 home points, not 3. |

**Weakest evidence** (do not lean on these):
- NBA Cup effects
- CFP rest vs. rust
- Bowl opt-out ATS
- Whether preseason ratings got less accurate in the portal era
- Two-high safety trend
- Any published Wong record after 2010 (none found; my own calc is the best available)
