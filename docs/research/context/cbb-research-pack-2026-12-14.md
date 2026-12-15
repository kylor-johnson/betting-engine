# CBB betting research pack

Dec 14, 2026 @Kylor

## Read this first

This pack gives the engine's LLM what it needs to add men's college basketball (CBB) as a new lane. It covers how the rating systems and handicappers work, what the evidence says about edges, where the data lives, and what to build first.

- **Scope.** Men's NCAA Division I, more than 360 programs. As of 2026-12-14 the season is six weeks old and mostly non-conference. Leagues start conference play at different times; the Big Ten began its league schedule the week of Dec. 1 last season.
- **Method.** Methodology posts, papers, API docs and code repositories were opened and read. Books were not read. The Annotated library says what was opened and what was only seen in search results.
- **Access.** Only public pages, free tiers and documented APIs. No paywall bypasses, shared logins or cached copies. For gated sources, the pack gives what is public and the legitimate way in, usually a small subscription or an official API.
- **Evidence grades.** A: peer-reviewed paper, or the author's own methodology page. B: practitioner or vendor write-up that was opened. C: marketing, or a record claim nobody can verify. U: background knowledge not yet checked against a source.
- **Conventions.** Margin is home minus away. Efficiency is points per 100 possessions. Edge is model fair price against the price you can actually bet. CLV is your price against the closing price.
- **Tout records.** Win-rate claims from tout and pick sites are grade C. They appear only to show what is claimed, never as evidence of an edge.

### TL;DR for the engine

1. **Treat the close as the benchmark.** The papers and datasets I opened point mostly the same way: CBB spreads and totals are close to efficient on public information. In this repo's football and NBA tests, public rating systems did not beat the close (research 14 and 24a). Expect the same until test E1 says otherwise.
2. **Start from the Pinnacle number, not from a rating.** The playbook pattern carries over. Blend toward Pinnacle (0.25 on sides, 0.35 on totals), flag far-off numbers as CHECK, and keep the lane on paper at $0. The agent reports news; code owns every number.
3. **The methods are public enough to rebuild.** KenPom, Torvik, EvanMiya and Silver Bulletin document their methods in their own posts. Use Torvik's published recency, blowout and prior rules as the baseline, and test alternatives against them (Modeling playbook).
4. **The best free find is Prediction Tracker's 23 CBB season files**, 2003-04 to 2025-26. The 2025-26 file carries 12 systems, a line and an opening line, and a neutral flag (older files are unchecked), and it powers tests E1 and E5. Point-in-time ratings may come from cbbdata's free Torvik archive, and lines and totals from CBBD's free tier (Data and tooling map).
5. **Log now, because it cannot be backfilled.** That means Wagerhouse and Pinnacle lines, the ESPN scoreboard, the Prediction Tracker daily file, cbbdata ratings and availability reports.
6. **The edges with any support are narrow.** They are early-season roster turnover, scoring-level shifts in totals and venue. Situational spots from trend pages are grade C and mined in-sample, and news timing is probably dead (research 32 and 33).
7. **Starting numbers.** Spread SD about 11.3, home court about 3.0 and zero at neutral sites, CHECK at 4 points on sides, no key numbers. A true 55% bettor needs about 2,200 bets to show it, so judge on closing-line value.
8. **Hazards.** First-half markets look most exposed to fixing, and eligibility lawsuits can change lineups overnight. Many states restrict college props, and ESPN's feed includes non-Division I opponents.
9. **Needs Kylor's yes first.** A CBB paper lane needs a decision note and a charter edit. Nothing is staked, money needs a model that beats the close on unseen games, and paid data is outside the charter.
10. **Skip in 2026-27:** props, live betting, a news-speed lane and a March lane.

## CBB against the sports the engine covers today

CBB has an NBA-like margin curve, a far larger daily slate than any current lane, and less injury news than any of them. Those three facts shape every recommendation below.

| Quantity | NFL | College football | NBA | CBB |
| --- | --- | --- | --- | --- |
| Spread margin SD, points | 13.3 | 16.0 | 12.0 | about 11.3 |
| Win chance per point of line, near zero | 3.0% | 2.5% | 3.3% | 3.5% |
| Line gap worth a 3% edge at -110, points | 1.8 | 2.2 | 1.6 | 1.5 |
| Home court, points | 1.7 | 2.5 | 2.2 | about 3.0 to 3.3 |
| Key numbers in config | football list | football list | none | none found |
| CHECK distance for sides, points | 3 | 6 | 4 | start near 4 |

- **Table sources.** The first three columns come from the repo's `config.yaml` (`margin_sd`, `picks.home_field`, CHECK distances).
- **CBB spread SD.** 11.3 is the root-mean-square miss of final spreads in a [KenPom post](https://kenpom.substack.com/p/lets-talk-about-fau) whose season is not named (probably 2022-23; mean miss 8.87). An older backtest implies about 10.3 (mean miss 8.25).
- **Derived rows.** The win-chance and line-gap rows are my arithmetic on a normal curve. The CHECK start applies the NBA ratio of about one third of the SD.

* **Volume.** Opening day of 2026-27 (Monday, Nov. 2) had 182 games ([NCAA.com](https://www.ncaa.com/news/basketball-men/article/2026-11-03/27-numbers-college-basketballs-opening-night)). Nobody researches that by hand, so picks must come from the model and the research agent must be limited to CHECK flags.
* **Sample size.** At -110, a true 55% win rate needs about 2,200 bets to separate from the 52.4% break-even (80% power, 5% one-sided; my arithmetic). A true 54% needs about 5,900. A volume lane can log hundreds of picks a month, but closing-line value stays the main gate, as in the charter.
* **Early season.** [VSiN's guide](https://vsin.com/wp-content/uploads/2026/10/2026-VSiN-College-Basketball-Betting-Guide.pdf) says 87.7% of teams return two starters or fewer this year. Lines get less accurate after coaching or roster turnover, but only for the first few weeks ([Hickman and Metz](https://econpapers.repec.org/RePEc:taf:applec:v:57:y:2025:i:31:p:4506-4522)). The engine's own finding that priors hurt college football weeks 1-4 means a CBB prior needs its own test.
* **Home court and neutral sites.** VSiN measured 3.3 points in non-conference games and 2.9 in conference play (2022-23 to January 2025), against about 3.0 in bookmaker lines ([VSiN](https://vsin.com/college-basketball/determining-college-basketballs-true-home-court-advantage/)). November and December tournaments are neutral. [ESPN's feed](https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=50&limit=400) carries a neutralSite flag, so home court can be zeroed where it does not apply.
* **Scoring level moves between seasons.** Early 2025-26 pace jumped from 65.1 to 67.6 possessions ([VSiN](https://vsin.com/the-vsin-daily/what-bettors-should-know-about-college-hoops-scoring-spike/)); early 2026-27 scoring is down about one point and pace is 67.2 ([VSiN](https://vsin.com/college-basketball/college-basketball-first-month-trends-2/)). The NCAA changed the continuous-motion and coach's-challenge rules for 2025-26 ([NCAA](https://www.ncaa.org/?p=3277)). VSiN says scoring historically falls about 1.5 points when conference play starts. A totals model must re-fit its level each season.
* **News is thin.** The ACC, Big East, Big Ten, Big 12 and SEC require availability reports during conference play; I found no equivalent rule for other leagues ([CBS](https://www.cbssports.com/college-basketball/news/ncaa-tournament-injury-reports/)). The NCAA's own report policy covers its championship games ([NCAA policy](https://ncaa.com/_flysystem/public-s3/files/NCAA%20Player%20Availability%20Reporting%20Policy_010526.pdf)).

## Rating systems: how they work

Every serious CBB rating is a version of tempo-free adjusted efficiency: points per 100 possessions, adjusted for the opponent. They differ in how they weight recent games, treat blowouts and start the season. The betting market already uses them, so none is an edge on its own (see Evidence on edges).

### At a glance

| System | Core method | Recent games and blowouts | Preseason prior | Home court | Access |
| --- | --- | --- | --- | --- | --- |
| [KenPom](https://kenpom.com/blog/ratings-methodology-update/) | Adjusted efficiency; the two teams' effects are added (since 2016) | Weighted least squares: upsets count most, expected blowouts count little | Regression on past seasons, returners, transfers; weight falls to zero after game 27 (per SI) | Flat 3.75 points in 2016; author thought it high | Paid site, free blog, API for subscribers |
| [Torvik T-Rank](https://adamcwisports.blogspot.com/p/every-possession-counts.html) | Adjusted efficiency; effects multiplied; Barthag exponent 11.5 | Full weight for 40 days, then 1% a day to a 60% floor; blowout discount | Phased out after 13 adjusted games | Home x1.014, away x0.986 | Free; daily archive; free API through cbbdata |
| [EvanMiya](https://blog.evanmiya.com/p/bayesian-performance-rating) | Player ratings (Bayesian adjusted plus-minus, box-score prior) rolled up to teams | Not published | Player-level priors; about 15% weight left at season end | Adjusted in the matchup tool | Partly paid; blog free |
| [Silver Bulletin SBCB](https://www.natesilver.net/p/sbcb-methodology) | Elo, K 38 (56 early), margin multiplier (3 + margin)^0.85 | Built into the Elo update | 30-35% reversion to the mean; optional poll prior | Team-specific, carries over; travel term | Free methodology |
| [TeamRankings](https://www.teamrankings.com/blog/ncaa-basketball/under-the-teamrankings-hood-part-3-pros-and-cons) | One rating per team from adjusted game scores | Blowout margins discounted | Prior included, fades with games | Not published in the pages read | Free ratings |
| [Massey](https://masseyratings.com/theory/massey.htm) | Maximum likelihood, normal win probability | Exponential decay; diminishing returns on margin | Bayesian blend with win-loss | Team-specific | Free |
| [Haslametrics](https://haslametrics.com/about.php) | Shot-based efficiency from play-by-play (shot frequency, distance, location) plus a possessions estimate | Time-dependent version weights recent games (rate not published); games judged decided are cut | Since 2020-21: prestige, last season, returners, transfers, recruits, coaching changes | Not published | Free |
| [ESPN BPI](https://www.espn.com/blog/statsinfo/post/_/id/125994/bpi-and-strength-of-record-what-are-they-and-how-are-they-derived) | Bayesian rating; scores adjusted for pace, opponent, travel and rest | Extreme results down-weighted (cap and decay not published) | Coach history, recruiting grade, returning minutes and ratings; weight shrinks but never reaches zero | Site, rest, travel distance, altitude for a few teams | Free on ESPN |
| [NCAA NET](https://www.ncaa.com/news/basketball-men/article/2021-12-06/college-basketballs-net-rankings-explained) | Team Value Index (results, opponent, location) plus adjusted net efficiency | Not published | None; resets each season | Location counts in both parts | Free daily from December; a selection tool |

Haslametrics, BPI and NET describe their method in general terms only; none publishes its constants.

### KenPom (grade A: the author's own posts, opened)

- **Unit.** Adjusted efficiency margin (AdjEM) = adjusted offense minus adjusted defense, in points per 100 possessions against an average Division I team.
- **2016 rebuild.** Each game is judged against the national average on the day it was played. The two teams' effects are now added, not multiplied (the post's example: a 120% offense against an 80% defense is exactly average added, 96% multiplied). Offense and defense are weighted equally ([post](https://kenpom.com/blog/ratings-methodology-update/), October 2016).
- **Win probability and schedule.** Win probability comes straight from the predicted margin, not from log5 on Pythagorean records. Strength of schedule uses Sagarin's WIN50 idea.
- **Home court.** A flat 3.75 points, fitted on 15 seasons. The author thought it probably a little high and planned site-specific values.
- **Weighting update (undated page).** Each game gets a variable weight in the least-squares fit, set by how close it was expected to be, how close it was, and when it was played. Big upsets count most; expected blowouts count little. Backtest over 11 seasons: average miss on February and March games fell from 8.33 to 8.25 points. [Post](https://kenpom.com/blog/?p=267).
- **Preseason.** The October 2015 post for the 2016 ratings describes a regression over nine seasons ([post](https://kenpom.com/blog/?p=84)). Offense is projected from the last three seasons plus last season's defense; returners are weighted by usage and efficiency; a coaching change is a penalty. Tempo comes from the coach's history, partial-season injuries count, and only five-star recruits matter much.
- **Transfers and the fade.** Transfers were added in October 2016, with second-semester transfers excluded ([2016 transfers post](https://kenpom.com/blog/preseason-ratings-now-with-transfers/)). SI quotes the current FAQ as saying the preseason weight falls to zero after a team's 27th Division I game ([SI](https://www.si.com/college/vanderbilt/basketball/kenpom-preseason-projections-high-on-vanderbilt-basketball-ahead-of-2025-26-season); I opened the article, not the FAQ itself).
- **What the market does with it.** An ESPN piece (March 2017) says oddsmakers use his numbers, especially for totals, and that opening lines usually sit within about a possession of them. A sharp bettor in it said KenPom was already built into opening lines; a Westgate oddsmaker said the market is still better than the ratings. The ratings do not model injuries. [ESPN](http://www.espn.com/chalk/story/_/id/19045118/college-basketball-how-ken-pomeroy-former-weatherman-changed-cbb-betting-market).

### Torvik T-Rank (grade A: his own FAQ, opened)

Per game, adjusted offense is points per possession divided by the opponent's adjusted defense (as a share of the league average); defense is the mirror image. The values feed each other and are recomputed until they stop changing.

```latex
\text{AdjO}_g = \frac{\text{PPP}_{\text{off}}}{\text{AdjD}_{\text{opp}} / \overline{\text{PPP}}} \qquad \text{AdjD}_g = \frac{\text{PPP}_{\text{def}}}{\text{AdjO}_{\text{opp}} / \overline{\text{PPP}}}
```

```latex
\text{Barthag} = \frac{\text{AdjO}^{11.5}}{\text{AdjO}^{11.5} + \text{AdjD}^{11.5}} \qquad P(A \succ B) = \frac{p_A - p_A p_B}{p_A + p_B - 2\,p_A p_B}
```

- **Venue.** Adjusted offense and defense are scaled 1.4% for venue (home x1.014, away x0.986).
- **Recency.** Games in the last 40 days count fully; weight falls 1% a day after that, with a 60% floor from 80 days. Official ratings include it.
- **Blowouts and garbage time.** A discount applies when the margin is over 10 and the two teams' Barthag gap is large. At 20+ points the weight is 1 minus (higher Barthag minus lower Barthag minus 0.5) times 2; the FAQ example gives 80%. A play-by-play 'GameScript' (the average lead over the game, locked once the game is decided) cuts garbage-time effects; the FAQ gives no weight for it.
- **Preseason prior.** Phased out after 13 adjusted games, which in practice lasts about 15 to 16 games because of recency weighting. The FAQ does not say how the prior is built.
- **Projections.** A team's expected points per possession is its adjusted offense times the opponent's adjusted defense over the league average. Possessions come the same way from adjusted tempo, and points equal the per-possession rate times possessions. Torvik kept the multiplicative form after KenPom moved to additive (the FAQ example: 122.2 against 120).
- **No injury model.** In reader replies he says ratings are not adjusted for a top player's injury. In a November 2022 reply he said he only sometimes alters the preseason component by hand, for something major.
- **His own betting note (grade C).** In a November 16, 2021 reply, Torvik said following his number stood at 96-69-5 against the spread (58.2%) when it differed from the line by more than 3.0 points. That was the first season he tracked betting lines, and he called the result a pleasant surprise, credited the preseason projections and does not recommend the site for gambling. On 165 decided games the 95% range is about 51% to 66%, and break-even at -110 is 52.4%. [Data notes](https://adamcwisports.blogspot.com/p/data.html).
- **Data.** Free files per season, and a 'time machine' of the ratings as they stood on each day. A March 2022 reply says it goes back to 2011; a December 2022 reply says the dated files start on February 1 and reach 2010. Early-season coverage is therefore unclear, and the site's robots rules blocked my automated fetch, so use cbbdata rather than scraping ([FAQ](https://adamcwisports.blogspot.com/p/every-possession-counts.html), [data notes](https://adamcwisports.blogspot.com/p/data.html)).

### EvanMiya (grade B: the author's technical post, opened)

- **Player first.** Each player gets an offensive and a defensive rating from a Bayesian regularized adjusted plus-minus fitted on possession-level lineup data. The prior is a college-specific box-score model. Four seasons are pooled to tune the prior's strength by cross-validation. The chosen strength corresponds to roughly 66% (offense) and 59% (defense) of variance explained, so box-score stats carry more than half the weight for most players.
- **Preseason.** Separate projection models for returners and transfers (on-off numbers transfer poorly). The preseason prior still carries about 15% weight at the end of the season.
- **Scale.** Points per 100 possessions above an average Division I player on an average team; a top-50 player is about +7.
- **Game predictions.** A 'relative rating' plus four adjustments (opponent strength, pace, recent form, consistency); the matchup preview lists adjustments for home court, injuries, opponent strength and pace. It is backtested to 2015-16 on pre-game data only, but no error figures are published. How injuries change a rating is not published. [BPR post](https://blog.evanmiya.com/p/bayesian-performance-rating), [relative ratings post](https://blog.evanmiya.com/p/introducing-relative-ratings-and).
- **Pattern to note.** Its own examples show spreads smaller than Vegas for big favorites (20.2 against 23.5; 5.5 against 8.5). Action Network's model author says the same about his: it under-projects heavy favorites.

### Silver Bulletin SBCB (grade A for method; no accuracy numbers published)

- **Elo.** K 38 (56 at the start of a season, falling to 38 by about game 20; times 1.25 in the NCAA tournament). Margin multiplier (3 + margin)^0.85. About 27 Elo points equal one point of margin for men. Winners never lose points.
- **Home court and travel.** Each team has its own home-court rating, which carries over between seasons and moves slowly (Purdue about +2 points above the average). Travel costs about 8 times miles^(1/3) Elo points (2024-25 values, shrinking). No home court at neutral sites.
- **Between seasons.** Ratings revert 30-35% toward the mean (toward the conference's average in the 'Pure' version). The published 'Bayesian' version is a 50/50 blend with a poll-based prior.
- **Tournament forecasts** blend SBCB 50/50 with other ratings (KenPom weighted 1.5x, Sonny Moore, ESPN BPI, Massey, the committee's S-curve) and adjust for injuries using Win Shares against a replacement level. [Method](https://www.natesilver.net/p/sbcb-methodology).

### Others, briefly

- **TeamRankings (grade B, dated).** One combined rating built from game scores with blowouts discounted. Over about 4,000 games through mid-February 2011, KenPom picked 76.0% of winners and TeamRankings 74.0% (the part 3 post). Its official ATS picks went 52.1% from 2007-08 (3-star 53.3%) in an FAQ whose tables mostly end in early 2012; NCAA tournament ATS was 126-130-3 over 2008-2011. [FAQ](https://www.teamrankings.com/blog/ncaa-basketball/betting-predictions-faq).
- **Massey (grade A, older page).** Maximum likelihood with a normal win probability, team-specific home advantage, exponential decay of old games (the author notes this is debated) and diminishing returns on margin.
- **TRACR (grade B).** Stats Perform's rating, adjusted for conference and roster, trained on 15+ years; the preseason version uses last year's performance, recruiting, returning minutes and transfer quality. [The Analyst](https://theanalyst.com/articles/tracr-for-college-basketball/).
- **Haslametrics (grade B, About page opened).** Rates teams from shot-level play-by-play: how often and from where a team shoots, and how steals and offensive rebounds change shot selection. The author rejects a Four Factors regression as too noisy for one season, and an unpublished formula cuts play-by-play after a game is effectively decided. Fields to know: momentum (last 4-8 games against the season), consistency (projected against actual efficiency) and a 'paper tiger factor' (does a team do better against stronger opposition). [About](https://haslametrics.com/about.php).
- **ESPN BPI (grade B, 2016 explainer opened).** A Bayesian preseason prior (coach history, recruiting grade, returning minutes, returners' ratings) that fades but never reaches zero. Game predictions add rest, travel distance, altitude for a few teams and a crowd adjustment for neutral sites. The explainer describes no separate in-season injury adjustment. [ESPN](https://www.espn.com/blog/statsinfo/post/_/id/125994/bpi-and-strength-of-record-what-are-they-and-how-are-they-derived).
- **NCAA NET (grade B).** Two parts since a 2020 simplification: a Team Value Index that rewards beating good opponents, especially on the road, and an adjusted net efficiency. It ranks teams for tournament selection and keeps no prior-season information, so it shows how the committee sees a bubble team and is not a pricing tool. [NCAA](https://www.ncaa.com/news/basketball-men/article/2021-12-06/college-basketballs-net-rankings-explained), [CBS on the change](https://www.cbssports.com/college-basketball/news/ncaa-announces-changes-to-simplify-formula-for-college-basketballs-net-ratings).

### How accurate are they?

- **Straight-up picks, 2021-22** (about 5,000 games, Prediction Tracker as reported by one rater's author, grade B): opening Vegas line 72.7%, ESPN BPI 72.6%, Sagarin 72.3%, KenPom 72.2%, Talisman Red 71.6%. The opening line beat every computer system, by 0.1 to 1.1 points. [Source](https://talismanred.com/ratings/hoops/explanation.shtml).
- **Average miss.** KenPom's weighting update brought the average margin miss on February and March games to about 8.25 points in an 11-season backtest. That is a standard deviation near 10.3 if misses are roughly normal (MAE x 1.25, my arithmetic). In a post whose season is not named (probably 2022-23), final spreads missed by 8.87 on average and 11.3 root-mean-square ([KenPom](https://kenpom.substack.com/p/lets-talk-about-fau)). Totals: KenPom's average miss on the total score was 13.8 points in a partial 2017-18 season, against 14.9 for Talisman Red (same source as the first item).
- **Prediction Tracker, this season to date** (December 14, 2026; about 1,800 games; grade B). The line's mean squared miss is 136.6, the opening line's 142.5, TeamRankings' 142.8, the system average's 147.6 and ESPN BPI's 152.3. The page does not label the season, and early weeks are noisy. [Table](https://www.thepredictiontracker.com/bbresults.php).
- **ESPN BPI calibration** (grade B, as of 2016). The BPI favorite won 75.6% of games since 2007-08. Predictions of 70-80% won 74% and 90-100% won 96%. That is a win rate, not a spread result. [ESPN](https://www.espn.com/blog/statsinfo/post/_/id/125994/bpi-and-strength-of-record-what-are-they-and-how-are-they-derived).
- **Kaggle-era check** (grade A). Lopez and Matthews built NCAA tournament win probabilities two ways: from the Las Vegas spread, and from KenPom adjusted offense and defense. Their pre-test blend put 69% on the efficiency model and 31% on the spread model. The entry that put 75% on efficiency finished first in the contest (log-loss 0.530) and the reverse weighting scored 0.541. [Paper](https://arxiv.org/pdf/1412.0248).

### What to borrow

1. Torvik's recency rule and the 13-game prior phase-out as a documented, testable baseline. Both are published, free and archived by day.
2. KenPom's additive margin and its preseason fade to zero by game 27 as the alternative to test against it.
3. SBCB's per-team home court, travel term, between-season reversion and early-season K as constants to start from.
4. EvanMiya's idea (player-level priors) for what a single absence or a transfer is worth. The free version is minutes-weighted returning production, not BPR.
5. Never cite a rating as the reason for a bet. The repo's own rule is the same, and the evidence in this pack agrees.

## Handicappers and practitioners: what they do and what is testable

Public CBB handicappers split into rating builders who publish method (section above), market writers who publish trends, and sellers who publish only records. Only the first group gives the engine something to test; the second gives hypotheses; the third gives nothing.

| Practitioner | Outlet | What they do | Method shown | Evidence shown |
| --- | --- | --- | --- | --- |
| Steve Makinen | [VSiN](https://vsin.com/college-basketball/college-basketball-first-month-trends-2/) | Power ratings; adjusts each team's scoring and possessions; first-month and system pages | Adjustments listed, no formulas | In-sample trends only |
| Matt Youmans, Brad Taylor, Aaron Moore, Adam Burke | [VSiN guide](https://vsin.com/wp-content/uploads/2026/10/2026-VSiN-College-Basketball-Betting-Guide.pdf) | Seven-factor team grades; KenPom projected standings and personnel data; futures timing | Partly | None |
| Matt Youmans | [VSiN how-to, April 2020](https://vsin.com/how-to-bet/how-to-guide-for-making-power-ratings/) | Hand-built 100-point team grade starting from KenPom efficiency and schedule strength: coaching, point guard value, offense, defense and intangibles, 20 points each | Scale and two team examples; he says it is not a math model | None |
| Las Vegas oddsmakers (Chris Andrews, Vinny Magliulo, Richie Baccellieri) | [VSiN how-to](https://vsin.com/how-to-bet/how-to-guide-for-making-power-ratings/) and [Sun-Times via inkl, undated](https://www.inkl.com/news/hitting-the-books-in-college-so-many-hoops-games-so-many-opportunities) | Rate every team on a 100-point scale, compare numbers across the shop and agree an opener; one says money moves the number and the close then becomes a rating | Factors listed (VSiN's examples are mostly football); no formulas | None |
| Tanner McGrath | [Action Network](https://www.actionnetwork.com/ncaab/college-basketball-projections-picks-power-ratings-score-model) | Power ratings plus a simple score model; dampens pace by about 1.5% to 2% and says to tread lightly; under-projects heavy favorites; ignores injuries | No formulas | None |
| Steve Merril | [Covers](https://www.covers.com/editorial/Article/246f92df-55b0-11e7-b2f0-005056830dca/How-to-handicap-college-basketball-betting-odds-college-basketball-odds-March-Madness-betting-NCAAB-Betting-Odds-NCAA-tournament-bracket) | Qualitative checklist; no ratings or totals method | None | None |
| TeamRankings | [Under the Hood, part 4](https://www.teamrankings.com/blog/ncaa-basketball/under-the-teamrankings-hood-part-4-models-models-everywhere) | Power ratings, a 'Vegas implied' model, similar games, a decision tree of about 100 sub-models | Described, no formulas | Old ATS records |

### Patterns worth copying

- **Adjust ratings by hand, then compare with the market.** TeamRankings admits some preseason adjustments move toward betting-market consensus ([post](https://www.teamrankings.com/blog/ncaa-basketball/preseason-rankings-ratings-explained)). Its Vegas-implied model treats the spread as the expected margin. The engine's blend toward Pinnacle is the same idea, made explicit.
- **Treat the close as the next rating.** Las Vegas oddsmaker Richie Baccellieri says bettors' money moves a number to the right spot, and the closing line then becomes a rating ([Sun-Times via inkl](https://www.inkl.com/news/hitting-the-books-in-college-so-many-hoops-games-so-many-opportunities)). The engine's closing-line test judges picks the same way, from the bettor's side.
- **Model pace explicitly.** An Action Network piece quotes a sportsbook director saying a team that is better per possession gets a larger spread when it plays faster ([article](https://www.actionnetwork.com/ncaab/college-basketball-betting-teams-playing-faster-increased-tempo)). Covers advises slow-tempo underdogs against up-tempo favorites. Margin and total should both be per-possession gap times possessions.
- **Select, do not spread.** Books must post every game, so bettors can pick conferences and spots ([Covers](https://www.covers.com/editorial/Article/246f92df-55b0-11e7-b2f0-005056830dca/How-to-handicap-college-basketball-betting-odds-college-basketball-odds-March-Madness-betting-NCAAB-Betting-Odds-NCAA-tournament-bracket)). For the engine that means CHECK flags and a conference list, not a bet on every disagreement.
- **Treat early season as its own regime.** Youmans prefers continuity early; Taylor says the best futures prices come soon after KenPom's preseason release; Covers points to veteran mid-majors against young ranked teams.
- **Value absences with a replacement metric.** Torvik's PRPG! (points over replacement per adjusted game at that usage) sits on his Player Stats page, and Covers calls it a quick check on how much an absence hurts ([Covers](https://www.covers.com/ncaab/what-are-torvik-ratings)). The engine's rule that code owns every number fits: the agent reports a status, code looks up the points.
- **Regress shooting luck.** Covers says teams that take 40% or more of their shots from three produce misleading single games. This is a hypothesis, since adjusted ratings already treat shooting as signal.

### Patterns to distrust

- **In-sample systems.** Makinen's [neutral-court page](https://vsin.com/college-basketball/college-basketball-betting-systems-for-early-season-neutral-court-games/) mines one 3,380-game database and shows no holdout. His neutral-court favorites went 151-133 against the spread (53.2%) in the first month of 2025-26 and 60-88 (40.5%) in the first month of 2026-27, an opposite sign a year apart.
- **Records without closing prices.** A record that is not priced against a closing line and stamped before the game is grade C. Torvik's 96-69-5, a November 2021 snapshot, has a 95% range of about 51% to 66% (my arithmetic).
- **'The ratings say so' as a reason.** [ESPN reported in 2017](http://www.espn.com/chalk/story/_/id/19045118/college-basketball-how-ken-pomeroy-former-weatherman-changed-cbb-betting-market) that oddsmakers use KenPom, openers sit within about a possession of it, and a sharp's early edge was absorbed. The repo's rule against citing a rating as a reason agrees.

## Evidence on edges: the close is hard to beat, so look for narrow gaps

The papers and datasets I opened point mostly the same way: the CBB spread and total are close to efficient on public information. What remains is narrow and testable: early-season turnover, scoring-level shifts, venue effects, and news timing.

| Evidence | Finding | Grade |
| --- | --- | --- |
| [Colquitt, Godwin and Caudill 2001](https://ideas.repec.org/a/bla/jbfnac/v28y2001i1-2p231-248.html) | Conference markets are efficient given the information available in each; more information means more efficiency | A |
| [Paul and Weinbach 2005](https://econpapers.repec.org/RePEc:spr:jecfin:v:29:y:2005:i:3:p:403-408) | 1996-97 to 2003-04: efficiency not rejected overall; betting underdogs of 20+ points beat a fair bet in the sample, and the abstract also says big favorites win more often than implied | A |
| [Hickman 2020](https://verso.uidaho.edu/esploro/outputs/journalArticle/Efficiency-in-the-madness-examining-the/996651783101851) | NCAA tournament 1996-2019 operates efficiently; little bias by seed | A |
| [Hickman and Metz 2025](https://econpapers.repec.org/RePEc:taf:applec:v:57:y:2025:i:31:p:4506-4522) | 2009-2022: coaching changes, and less so player turnover, make lines less accurate and move more, but only in the first few weeks | A |
| [Berkowitz, Depken and Gandar 2015](https://ideas.repec.org/a/eee/finmar/v25y2015icp16-32.html) | The sides line is more accurate when a totals line is also offered; the money line adds nothing | A |
| [TeamRankings spread movement](https://www.teamrankings.com/ncb/odds-movement/ats/results) | 84,770 games since 2008: the opening favorite covers the closing spread 49.9%. After the line moved toward the favorite it covered 49.7%, toward the underdog 50.0% (my sum of the table rows) | B |
| [TeamRankings totals movement](https://www.teamrankings.com/ncb/odds-movement/over-under/results) | 83,139 games since 2008: overs 49.9% against the opening total; 50.5% when the total later moved up and 49.6% when it moved down (my sums of the table rows) | B |
| [Prediction Tracker, season to date](https://www.thepredictiontracker.com/bbresults.php) | December 14, 2026, about 1,800 games: the line's mean squared miss is 136.6, the opener's 142.5, the best computer system's (TeamRankings) 142.8 | B |
| [Lopez and Matthews](https://arxiv.org/pdf/1412.0248) | Their first-place Kaggle entry put 75% on an efficiency model and 25% on a spread model (log-loss 0.530, against 0.541 for the reverse) | A |
| [Talisman Red](https://talismanred.com/ratings/hoops/explanation.shtml) | 2021-22 straight-up winners, about 5,000 games: opening line 72.7%, BPI 72.6%, Sagarin 72.3%, KenPom 72.2% | B |
| [KenPom](https://kenpom.substack.com/p/lets-talk-about-fau) | Final spreads in a post whose season is not named (probably 2022-23) missed by 11.3 points root-mean-square (8.87 mean); he calls the spread the best public predictor and says it is only so good | B |
| [Action Network, 2018-19](https://www.actionnetwork.com/ncaab/college-basketball-betting-trends-3-point-rate-over-under) | After a record 3-point rate, books inflated totals: unders 51.9% overall, 59.3% when the total was 161 or more | B |
| VSiN first months, [2025-26](https://vsin.com/college-basketball/college-basketball-first-month-trends/) and [2026-27](https://vsin.com/college-basketball/college-basketball-first-month-trends-2/) | Neutral-court favorites 151-133 (53.2%) then 60-88 (40.5%); home favorites 455-510 (47.2%) in 2026-27 | C |

### Integrity risk

- **The academic debate.** Wolfers studied 44,120 games from 1989 to 2005. Among favorites of more than 12 points, about 46% won without covering, against about 41% in the matching range that would cover. He read the gap as shaving in roughly 1% of all games ([Wolfers 2006](https://www.stat.berkeley.edu/~aldous/157/Papers/PointShaving.pdf)).
- **The rebuttals.** [Gregory](https://users.ssc.wisc.edu/~jmgregory/Gregory_pointshaving.pdf) shows that ordinary end-of-game strategy produces the same skew, so the test likely overstates shaving. [Berkowitz, Depken and Gandar](https://belkcollegeofbusiness.charlotte.edu/economic-working-papers/wp-content/uploads/sites/850/2012/10/wp2016-012.pdf) use money lines to shrink the gap to an insignificant size (working paper, not peer reviewed). Neither says no team has ever shaved points.
- **More tests (abstracts only).** [Paul and Weinbach (2011)](https://econpapers.repec.org/RePEc:sae:jospec:v:12:y:2011:i:4:p:432-447) used sportsbook betting percentages and spread moves and found little evidence of widespread shaving. A [review of the debate](https://doi.org/10.3233%2FJSA-150011) says most follow-up work did not support Wolfers' conclusion.
- **The 2026 federal case.** The Justice Department's [January 15, 2026 release](https://www.justice.gov/usao-edpa/pr/26-people-charged-alleged-bribery-and-point-shaving-scheme-fix-ncaa-cba-mens) says 26 people were charged in schemes to fix NCAA and Chinese Basketball Association games. On the NCAA side it describes more than 39 players on more than 17 Division I teams and more than 29 games in 2023-24 and 2024-25.
- **How the fixes worked.** Bribes were usually $10,000 to $30,000 a game. The target was a team failing to cover in the first half or the full game, and the fixers bet against it ([ESPN via ABC7](https://abc7chicago.com/post/many-college-players-among-dozens-charged-point-shaving-plot/18409452/)).
- **What it means here.** Any backtest may include fixed games, and first-half markets look most exposed. Heavy-favorite cover rates are suspect whether the cause is fixing or end-of-game play, so do not mine them for rules. Keep the engine to full-game sides and totals.

### What survives

- **Early-season turnover** has the best support: a published accuracy gap, 87.7% of teams returning two starters or fewer, and the engine's own football result. The catch is that our ratings are also worst then, so the net edge is unknown.
- **Scoring-level shifts** have two examples (2018-19 totals, early 2025-26 pace) and a cheap test on closing totals.
- **Venue** is real but small. In 2014 to 2018 data, market home court ran from 2.9 in the Ivy League and OVC to 4.0 in the Big 12. The market already prices team differences ([KenPom](https://kenpom.com/blog/mining-point-spread-data-home-court-advantage/)).
- **News timing** is probably dead for this engine. The repo's tests found Wagerhouse is not slow enough to chase Pinnacle moves (research 32 and 33). The only report timing I verified, for the NCAA tournament, is the night before.

## Modeling playbook: start from the Pinnacle number and test what ratings add

Build the CBB model the way the repo builds the others. The no-vig Pinnacle line is the baseline, a ratings-based number is the challenger, and the question is how much weight the challenger earns. Volume helps here, because the weight can be estimated on every game, not only on bets.

### The challenger number

The matchup margin is a per-possession gap times expected possessions, plus home court. The multiplicative form is Torvik's; the additive form is KenPom's since 2016. Test both.

```latex
\hat m_{\text{home}} = \frac{T}{100}\,\big(\text{AdjEM}_H - \text{AdjEM}_A\big) + h, \qquad T = \frac{T_H\,T_A}{\bar T}
```

```latex
\hat{\text{total}} = \frac{T}{100}\,\big(O_H + D_A + O_A + D_H - 2\mu\big) \quad\text{(additive)}, \qquad \text{pts}_H = \frac{T}{100}\,\frac{O_H\,D_A}{\mu} \quad\text{(multiplicative)}
```

Here O and D are adjusted points per 100 possessions scored and allowed, and T is expected possessions from the two adjusted tempos. μ is the league average; h is home court (zero at neutral sites). The repo's NBA model ([nba\_script.py](https://github.com/kylor-johnson/betting-engine/blob/main/src/engine/models/nba_script.py)) already works from possessions and points per possession with decay and a ridge prior, so a CBB script can copy its shape.

### From number to bet

```latex
P(\text{home covers } s) = \Phi\!\left(\frac{\hat m - s}{\sigma}\right), \qquad \hat m_{\text{final}} = w\,\hat m_{\text{model}} + (1-w)\,\hat m_{\text{Pinnacle}}
```

Use σ near 11.3 for sides until logged games say otherwise. Estimate the weight w by regression on all games, then freeze it before any money is involved:

```latex
y - m_{\text{Pinnacle}} = w\,(m_{\text{model}} - m_{\text{Pinnacle}}) + \varepsilon
```

Suppose the model and Pinnacle differ by about 3 points (SD, an assumption). Then about 870 games separate w = 0.25 from zero at 95%, and about 5,500 separate w = 0.10 from zero. The existing blend weights are 0.25 for sides and 0.35 for totals, so start there.

### Inputs and what public systems do with them

| Input | What public systems do | First test |
| --- | --- | --- |
| Recency | Torvik: full weight 40 days, then minus 1% a day to a 60% floor. KenPom weights each game by when it was played, how close it was expected to be and how close it was | Decay grid on held-out seasons |
| Blowouts | KenPom gives expected blowouts little weight; Torvik discounts margins over 10 by Barthag gap; Haslametrics cuts games judged decided | Cap margin at 15 to 20 points against no cap |
| Preseason prior | Weight falls to zero by game 27 (KenPom) or 13 adjusted games (Torvik); EvanMiya keeps about 15% at season end; TeamRankings keeps some | Prior weight by game number |
| Prior inputs | Last year's rating (correlation +0.84 with next year's), two to four seasons back (+0.76, +0.72, +0.70), returning minutes, transfers, recruits ([TeamRankings](https://www.teamrankings.com/blog/ncaa-basketball/preseason-rankings-ratings-explained)); [KenPom](https://kenpom.substack.com/p/lets-talk-about-fau) says five seasons help and more do not | Last three to five Torvik finals plus returning minutes |
| Home court | KenPom flat 3.75 (2016); SBCB per team; market 2.9 to 4.0 by conference in 2014-18 | Flat 3.0, conference, team shrunk to conference |
| Pace | All systems work per possession; BPI adjusts scores for pace, opponent, travel and rest | Possession-forecast error |
| Absences | KenPom and Torvik make no in-season injury adjustment; BPI's 2016 explainer describes none; EvanMiya's matchup preview lists an injury line (method unpublished); SBCB adjusts tournament forecasts using Win Shares; Torvik's PRPG! values a player | PRPG!-based change for confirmed outs only |
| Travel and rest | BPI uses rest, travel distance, altitude; SBCB a travel term | Low priority |

### Evaluation protocol

1. **Point-in-time inputs only.** Use ratings as they stood the morning of each game: Torvik's [day-by-day archive](https://github.com/andreweatherman/cbbdata) through cbbdata, or CBBD's daily ratings (2014 onward, tier-limited). Confirm each archive's first date before relying on it. End-of-season files leak the future.
2. **Fit on all games, stake on few.** Walk forward by season: fit through season t-1, test on t, and check anything tuned on seasons it never saw.
3. **Judge against the close.** Report mean miss against the Pinnacle close, the weight w with its interval, and closing-line value on issued picks. The charter's yardstick for keeping a lane staked is full-game closing-line value of +2.4 points of win chance on 100 picks (research 18).
4. **Keep totals separate.** Re-fit the scoring level each season and check totals error by pace bucket; the 2018-19 and 2025-26 scoring jumps are the stress cases.

### Lessons from tournament modeling

The Kaggle contests score tournament win probabilities, not spreads, so they teach features, not edges. Lopez and Matthews found adjusted efficiency beat raw efficiency in log-loss (0.487 against 0.538), and an entry weighting efficiency 75% and the spread 25% won their contest ([paper](https://arxiv.org/pdf/1412.0248)). Each contest is scored on one tournament's games, so rankings are noisy (my reasoning).

## Data and tooling map: what is free, how deep it goes, what to log now

Free sources cover ratings history and game results well, but line history only thinly. The exception is Prediction Tracker's free season files: 23 seasons, with a line and an opening-line column in the 2025-26 header (older seasons unchecked). The engine must start logging its own CBB prices now, because Wagerhouse history cannot be backfilled and no free Pinnacle archive is verified.

| Source | What it gives | History | Cost and limits | Status for the engine |
| --- | --- | --- | --- | --- |
| [Prediction Tracker season files](https://www.thepredictiontracker.com/basketball.php) | One CSV per season, `ncaabb03.csv` to `ncaabb25.csv`. The 2025-26 header has date, teams, scores, the line, the opening line, a neutral flag, the system average and 12 named systems (for example Moore, Dokter, Massey, ESPN, Dunkel, TeamRankings) | 23 seasons, 2003-04 to 2025-26 | Free; the 2025-26 file is about 673,000 characters; older files' columns not checked | The best free find: the repo already ran this test on football and NBA files. My sandbox's proxy returned 403 on the download, so I ran no numbers of my own |
| [Prediction Tracker daily CSV](https://www.thepredictiontracker.com/predbb.html) | Today's games with opening and updated lines, system predictions and a neutral flag (`ncaabbpreds.csv`) | Today only | Free | Log it each morning so each system's number carries a timestamp |
| [Prediction Tracker results](https://www.thepredictiontracker.com/bbresults.php) | Season-to-date accuracy by system, the line and the opener | Current season | Free | Spot-check against the engine's own grading |
| [ESPN scoreboard](https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=50&limit=400) | Schedule, scores, neutral-site flag, team ids; no odds block in the eight games I could read | Any past date | Free; one December day was about 575 KB; the feed includes non-Division I opponents | Add a CBB entry to `LEAGUES`; confirm odds on a pregame slate |
| Wagerhouse client | The price the engine actually gets | Only what is logged | Existing read-only client | Needs its own CBB key and the NCAA basketball sub-type (unverified) |
| Pinnacle guest API | Sharp reference line | Only what is logged | Free guest endpoint | Needs the NCAAB league id (unverified) |
| [cbbdata](https://github.com/andreweatherman/cbbdata) | Torvik ratings year-end and day by day, four-factor splits, box scores, game predictions, NET and resumes | Archive start not stated on the README | Free key (emailed), MIT licence, refreshed every 15 minutes in season; no limits stated | Candidate for point-in-time ratings; confirm the archive's first date and its terms |
| [Torvik site](https://barttorvik.com/) | Per-season files, daily Time Machine files, Player Stats with PRPG! | Time Machine back to 2010 or 2011 (replies disagree) | Free by hand; robots rules blocked my automated fetch | Do not scrape; use for manual spot checks |
| [CBBD](https://api.collegebasketballdata.com/data-availability) | Games, box scores, play-by-play (2006+), adjusted efficiency and daily ratings (2014+, tier-limited), betting lines (2013+), ATS records (2014+) | As listed | Free key; football and basketball share one monthly allowance ([CFBD tiers](https://collegefootballdata.com/api-tiers): 1,000 calls free); line providers vary by game | Best free line history after Prediction Tracker; check key sharing and which books |
| [TeamRankings](https://www.teamrankings.com/ncb/odds-movement/ats/results) | Open-to-close results since 2008, aggregated | Aggregates | Free pages | Cite, do not scrape |
| [The Odds API](https://the-odds-api.com/) | Multi-book lines, Pinnacle included (unverified) | Live | Free tier of 500 credits a month (decision 0001) | Verify the CBB sport key and credit cost |
| [OddsPapi](https://oddspapi.io/blog/?p=4902) | Vendor says historical snapshots with timestamps, Pinnacle slug and limits | One season replayed in the post | Free tier, quota not stated | Vendor claim; test one key |
| Conference availability reports | Player availability statuses from the five conferences that require them | From conference play | Free; no feed found | The research agent reads them for CHECK flags |

Paid or unclear sources sit outside the charter's "No paid data" unless Kylor decides otherwise:

- KenPom: subscription, with an API for subscribers.
- [SportsDataIO](https://sportsdata.io/cbb-confirmed-coverage): odds archive since 2019.
- [BigDataBall](https://www.bigdataball.com/datasets/ncaa/cbb/): $25 per season.
- [Scottfree](https://scottfreellc.github.io/alphapy-sports/data/schema.html): $49 a month; closing lines 2007-08 to 2025-26 from an unnamed vendor.
- CBBD's paid tiers.

### Log from day one

1. Wagerhouse and Pinnacle CBB lines on the NBA's schedule: every 30 minutes in the three hours before a tip (`read_pregame_hours`, decision 0037). Add a closing read 25 and 8 minutes before (`closing_read`, decision 0039, which lists only NFL and College today).
2. The ESPN scoreboard daily, for results and the neutral flag.
3. The Prediction Tracker daily CSV each morning, so every system's number carries a timestamp. The repo found the football season files record no publication times (research 10); check the basketball files.
4. cbbdata's Torvik ratings each morning, so the ratings are point-in-time from now on.
5. Availability reports as they are published.

### Legitimate workarounds used here

Nothing in this pack bypasses a paywall or a robots rule. Where a source is paid, I used the author's free methodology posts, free API keys and tiers, open-access papers and abstracts, open-source code, and public pages instead. The free Prediction Tracker season files are the biggest find.

## Calendar, situational spots and risk flags

The season has three regimes the engine should treat separately: November to conference play, conference play with availability reports, and March with a new 76-team field. Today, December 14, the engine is already inside the first.

| Date | Event | Why it matters |
| --- | --- | --- |
| Sun Nov 1 and Mon Nov 2, 2026 | Season opened in Rome on Nov. 1; Monday's opening day had 182 games ([NCAA.com](https://www.ncaa.com/news/basketball-men/article/2026-11-03/27-numbers-college-basketballs-opening-night)) | Turnover, neutral-site events, priors at their weakest |
| November to December | Early-season tournaments at neutral sites | Home court is zero; [Covers](https://www.covers.com/editorial/Article/246f92df-55b0-11e7-b2f0-005056830dca/How-to-handicap-college-basketball-betting-odds-college-basketball-odds-March-Madness-betting-NCAAB-Betting-Odds-NCAA-tournament-bracket) says results from consecutive-day games there can mislead |
| Early December onward | Conference play starts league by league; the Big Ten began the week of Dec. 1 last season ([VSiN](https://vsin.com/the-vsin-daily/what-bettors-should-know-about-college-hoops-scoring-spike/)); five conferences require availability reports in conference play | VSiN says scoring historically falls about 1.5 points per game once conference play starts |
| Game 13 and game 27 | Torvik and KenPom preseason priors end | Public ratings change regime |
| Sun Mar 14, 2027 | Selection Sunday, first 76-team field | NET and bubble motivation |
| Mar 16-17 | Opening Round: 12 games, 24 teams, Dayton and Wichita | New format; the NCAA availability policy covers 'all competitions' but does not name this round |
| Mar 18-21 | First and second rounds | Reports due 9 pm local the night before, updated two hours before tip |
| Mar 25-28 | Sweet 16 and Elite Eight, Philadelphia and Las Vegas |  |
| Apr 3 and 5 | Final Four and title game, Ford Field, Detroit |  |

Source for March dates: [NCAA.com](https://www.ncaa.com/news/basketball-men/article/2024-04-06/2024-march-madness-mens-ncaa-tournament-schedule-dates). Availability-report rules: [NCAA policy](https://ncaa.com/_flysystem/public-s3/files/NCAA%20Player%20Availability%20Reporting%20Policy_010526.pdf) and [CBS](https://www.cbssports.com/college-basketball/news/ncaa-tournament-injury-reports/). I would keep the first season to the regular season: the tournament market is efficient ([Hickman](https://verso.uidaho.edu/esploro/outputs/journalArticle/Efficiency-in-the-madness-examining-the/996651783101851)) and the 76-team field has no history to test.

### Situational spots on record

Every row is a hypothesis for the backlog's tests, not a recommendation.

| Spot | Source and claim | Grade |
| --- | --- | --- |
| Early-season roster turnover | Lines less accurate for a few weeks after coaching or roster change ([Hickman and Metz](https://econpapers.repec.org/RePEc:taf:applec:v:57:y:2025:i:31:p:4506-4522)) | A |
| Scoring-level shifts in totals | Unders 51.9% in 2018-19 after a 3-point surge ([Action Network](https://www.actionnetwork.com/ncaab/college-basketball-betting-trends-3-point-rate-over-under)); early 2026-27: unders in home-favorite games 515-450 (53.4%) ([VSiN](https://vsin.com/college-basketball/college-basketball-first-month-trends-2/)) | B, C |
| Start of conference play | Scoring historically falls about 1.5 points per game; no data shown ([VSiN](https://vsin.com/the-vsin-daily/what-bettors-should-know-about-college-hoops-scoring-spike/)) | C |
| Neutral-court big favorites, November and December | 15+ point favorites 87-114 against the spread (43.3%) since 2016, mined in-sample ([VSiN](https://vsin.com/college-basketball/college-basketball-betting-systems-for-early-season-neutral-court-games/)) | C |
| Teams idle 7+ days, laying double digits | 22-41-1 against the spread, no date range given (same page) | C |
| Slow-tempo underdogs against up-tempo favorites | Advice only ([Covers](https://www.covers.com/editorial/Article/246f92df-55b0-11e7-b2f0-005056830dca/How-to-handicap-college-basketball-betting-odds-college-basketball-odds-March-Madness-betting-NCAAB-Betting-Odds-NCAA-tournament-bracket)) | C |
| Regression after extreme three-point shooting | Advice only (same page) | C |
| Rematches after an outlier first meeting | Advice only (same page) | C |
| Veteran mid-majors against young ranked teams early | Advice only (same page) | C |
| Heavy favorites | 26+ point favorites in power conferences 99-91 against the spread in 2026-27 ([VSiN](https://vsin.com/college-basketball/college-basketball-first-month-trends-2/)); 20+ favorites 136-138 in 2025-26 ([VSiN](https://vsin.com/college-basketball/college-basketball-first-month-trends/)) | C |

### Risk flags

- **Eligibility.** The NCAA moved to an age-based model in June 2026, with five years from enrollment or age 19 and no redshirts. Players whose clocks expired after 2025-26 were not grandfathered; many sued, local judges granted most a temporary injunction, and the NCAA has appealed ([Fox](https://www.foxsports.com/stories/mens-college-basketball/2026-2027-ncaa-season-rule-changes)). A ruling can change a lineup overnight.
- **Integrity.** The 2026 federal case involved first-half and full-game spreads (see Evidence on edges). The NCAA has urged states to ban player props and says first-half under spread markets are being targeted for manipulation ([NCAA](https://www.ncaa.org/news/media-center-ncaa-urges-gambling-commissions-to-eliminate-prop-bets/)). The engine should stay with full-game sides and totals.
- **Props.** [Sports Betting Dime](https://www.sportsbettingdime.com/?p=757994) counts 12 states that ban college player props and 8 more that restrict them (page undated, probably early 2026). Props are outside this pack.
- **Non-Division I opponents.** ESPN's feed includes games against schools outside Division I (for example Cleary and Missouri Baptist, which show no team page and an inactive flag). Filter to Division I against Division I before modeling.
- **Schedule changes.** Teams may play a 32nd regular-season game from 2026-27, up from 31 ([CBS](https://www.cbssports.com/college-basketball/news/ncaa-set-to-allow-college-basketball-schedules-increase-to-32-game-season-beginning-in-2026-27)), so any season-length assumption in code needs checking.
- **Limits.** [Action Network](https://www.actionnetwork.com/ncaab/how-to-bet-on-college-basketball) says limits on 'extra games' are smaller but still several hundred dollars per game. A [February 2006 Pinnacle note](https://www.docsports.com/pinnacle-pulse-14.html) describes opening college basketball sides at about $1,000 and raising them to about $2,000 overnight; that is dated, so current limits are unknown.

## Implementation backlog for the engine

Order matters: decide, wire, log, test, then model. Every item below points at a file or setting in the repo, or is marked new, and nothing here is built yet. The lane stays on paper at $0 until a model beats the close on games it never saw and Kylor says yes (decision 0054).

### Step 0: decisions only Kylor can make

1. **A decision note and a charter edit.** Kylor asked for CBB on December 14. The charter still lists only NFL, college football and NBA, and it says not to reopen its rules without asking, so the edit needs his yes before code ships. The next free numbers in this clone are decision 0061 and research note 40.
2. **A new sport key, "CBB".** In the code, "College" means college football, so reusing it would mix the two lanes.
3. **Paper first.** The lane starts at $0 with `full_game: paper`. It returns to money only through a new decision note, a model that beats the close on unseen games, and his yes.
4. **No paid data.** Everything below uses free sources. The paid options in the data section are his call.

### Step 1: wire in the plumbing

| Where | Change | Notes |
| --- | --- | --- |
| `config.yaml`: `sports`, `margin_sd`, `picks.home_field`, `alerts.total_points` | Add a CBB entry to each | Spread SD about 11.3; no total SD found, so measure it. Home court about 3.0, zero at neutral sites. No `key_numbers` entry |
| `config.yaml`: `playbook.sports` | `CBB: {full_game: paper, news_picks: false, props: false, period: day, max_per_period: 0}` | Props are out of scope. Paper means issued and graded at $0. Check how `picks.max_flagged` (12 sides to research per sport, strongest first) applies to a slate this large |
| `config.yaml`: `lanes`, `parity` | A `cbb_sides_totals` lane and a CBB cell in all nine parity components | `engine check` fails if a sport lacks a cell or a note. Weather is not applicable (indoor) |
| `config.yaml`: `read_pregame_hours`, `closing_read.sports` | Add CBB | Tips are spread across the afternoon and evening, so this means near-continuous reads. Check the read volume, and whether `read_hours` (to 9 pm Mountain) covers the last West Coast tip |
| `config.yaml`: `go_live` | No change | Marked retired as a gate (decision 0027). Only `pause_n` and `pause_clv` are still read, and only for staked lanes, so a paper lane needs no entry |
| `src/engine/odds/espn.py`: `LEAGUES` | `"CBB": ("basketball", "mens-college-basketball", "&groups=50&limit=400")` | The event record already carries a neutral flag. Filter non-Division I opponents (inactive flag, to be tested) |
| `src/engine/odds/wagerhouse.py`: `SPORTS` | `"CBB": ("BASKETBALL", "<sub-type>")` | The NCAA basketball sub-type name is unverified |
| `src/engine/picks/sources.py`: `PINNACLE_LEAGUES` | Add the NCAAB league id | Unverified. The NBA is 487 and college football 880; list the basketball leagues from the guest API |
| `src/engine/odds/books.py`: `LEAGUES` | Add the Action Network key for CBB | Unverified. Football and the NBA use short lowercase keys |
| `src/engine/picks/playbook.py`: `SPORT_DEFAULTS` | A `"CBB"` entry with `team_total_sd`, `check_points`, `lane`, `props_lane: None` | Start CHECK at 4 for sides (about a third of the SD, as for the NBA) and at the NBA's 6 and 5 for totals and team totals. Re-derive from the first 1,000 logged games |
| `src/engine/reports/scorecard.py`: `LANES`; `src/engine/reports/self_review.py`: `PLAN` | A CBB sides and totals row with a first-look pick count and a closing-line-value bar | The weekly self-review judges each lane on its written date or count and asks Kylor only if the lane beats the close beyond luck (decision 0057). Use a count, as the props rows do (300), because the slate is large |
| `src/engine/models/cbb_data.py`, `cbb_script.py` | Copy the shape of `nba_data.py` and `nba_script.py`: ESPN box scores of earlier games only, then `build`, `fit_live`, `vector`, `live_row`, `walk_forward` | Replace raw team averages with opponent-adjusted ratings, because 360 teams play unbalanced schedules (my reasoning). Hook in where `playbook.py` calls the NBA script |
| `ops/agent_prompt_cbb.md` | Copy the NBA guide's CHECK verdict format | The agent writes no numbers and never cites a rating. Finding nothing is a hold. News means the five conferences' availability reports |
| Docs | A decision note, a research note and `docs/lanes/CBB.md` | The lane document records the kill rules below |

### Step 2: start logging before any model

Switch on the five logs under Log from day one as soon as the CBB key exists. Wagerhouse and Pinnacle history cannot be recovered later. At about 5,600 Division I games a season (360 teams times 31 games, halved; my arithmetic), each week of logging adds a few hundred games of price history.

### Step 3: experiments with pass and kill rules

The thresholds are proposals for Kylor to approve, not rules in the repo.

| Test | Question and data | Proposed pass | Proposed kill |
| --- | --- | --- | --- |
| E1 | Do free public systems beat the close? Prediction Tracker season files, 23 seasons: each system's record against `line` when 3+ points away, fitting on early seasons and testing on later ones. This repeats the research 14 and 24 pattern. In football 1 of 61 systems barely cleared break-even; in the NBA none cleared 51%. My sandbox's proxy blocked the download; the repo's own scripts fetch these files | A system above 52.4% on held-out seasons, with at least 300 qualifying games and above 50% in each of the last three seasons | Record "no edge" and keep ratings out of pick logic |
| E2 | How much weight does our number earn against the close? Regress actual margin minus Pinnacle margin on model minus Pinnacle margin, on all games, fitting through one season and testing the next. Use the tracker's `line` as a proxy until Pinnacle closes are logged (what it records is unverified). About 870 games detect w = 0.25; about 5,500 detect w = 0.10 (see the modeling section) | The 95% range for the weight is above zero on a held-out season | Keep the weight at zero, so the lane shows CHECK flags only |
| E3 | How fast should last season's rating fade? Compare Torvik's 13-game phase-out, KenPom's zero weight at game 27 and a constant floor near 15% (EvanMiya). Data: the cbbdata Torvik archive and box scores. A backtest only | Lower squared error on games 1 to 12 than the Torvik rule in at least 4 of 5 held-out seasons | Use Torvik's rule unchanged |
| E4 | Do closing totals miss early or when conference play starts? Mean of actual total minus closing total in the first four weeks and the first two weeks of league play, by season. Data: CBBD betting lines from 2013 on (free tier) | Same sign and a 95% range that excludes zero in at least 3 of the last 5 seasons | Totals follow the main model with a yearly level re-fit |
| E5 | Do the mined situational rules hold on unseen seasons? VSiN's neutral-court page reports a sample since 2016 (the idle-team record gives no dates), so the 2003-04 to 2015-16 tracker files are unseen for this rule, provided they carry a neutral flag (only the 2025-26 header is checked) | Same direction on the older seasons with at least 200 games. A pass earns more logging, never stakes | Drop the rule |

Forward data cannot confirm a narrow rule. About 720 games separate a true 57% from the 52.4% break-even (80% power, 5% one-sided; my arithmetic). The neutral-court favorites spot gave 201 games since 2016, about 20 a season, so confirmation would take about 36 seasons.

### Step 4: reuse the repo's own gates

- **Kill rule.** The paper lanes drop out after 150 graded picks unless average closing-line value is above zero with its 95% range above zero (`models.paper_lanes.kill_after`). Copy it for CBB.
- **Review dates.** The weekly self-review (decision 0057) judges each scorecard lane on a written date or pick count. Beating the close beyond luck asks Kylor; losing beyond luck fails the lane; inside luck extends it once, then fails it.
- **Review line for staked lanes.** `go_live` is marked retired as a gate (decision 0027). Only `pause_n` (25 closing lines) and `pause_clv` (-1.5%) are still read, and only for staked lanes.
- **Staking yardstick.** The charter's bar for keeping a lane staked is +2.4 points of win chance of closing-line value on 100 picks (research 18).
- **Weight learning.** The self-review also re-fits the blend weight per sport and market once 40 graded candidates exist. It moves a weight by itself only on tracked markets, so a paper CBB lane is covered once CBB candidates are priced.

### Step 5: what not to build

- **Props and live betting.** Props are banned or restricted in many states, and live betting is out of scope in the repo.
- **A news-speed lane.** The repo's tests (research 32 and 33) found Wagerhouse is not slow enough to chase, and CBB news is thin.
- **A March lane in 2026-27.** The 76-team field has no history to test.
- **Splits, line movement or paid ratings as reasons.** The charter rules them out.

### What this season can and cannot answer

From December 14 to Selection Sunday (March 14) is 90 days, and roughly 3,500 to 4,000 regular-season games remain (my estimate). Logging that starts now should reach the 870 games E2 needs for w = 0.25 within a month, but not the 5,500 for w = 0.10. The early-season ideas, E3 and the roster-turnover hypotheses, can be backtested on archives now and tested forward only in November 2027.

## Annotated library

Every source used in this pack, with what was actually read. Opened means the full page or PDF was read; abstract, search result and citation only each mean less. Grades follow the key at the top.

### Rating systems and their authors

| Source | Date | Status | Grade | What it gave this pack |
| --- | --- | --- | --- | --- |
| [KenPom: ratings methodology update](https://kenpom.com/blog/ratings-methodology-update/) | Oct 2016 | Opened | A | Additive margin, equal weights, flat 3.75 home court, WIN50 |
| [KenPom: weighting post](https://kenpom.com/blog/?p=267) | Undated | Opened | A | Variable game weights; 11-season backtest, 8.33 to 8.25 |
| [KenPom: 2016 preseason ratings](https://kenpom.com/blog/?p=84) | Oct 2015 | Opened | A | Nine-season regression, returners, coaching penalty, partial-season injuries |
| [KenPom: transfers added](https://kenpom.com/blog/preseason-ratings-now-with-transfers/) | Oct 2016 | Opened | A | Transfers and injured players with Division I experience counted |
| [KenPom: home court from point spreads](https://kenpom.com/blog/mining-point-spread-data-home-court-advantage/) | May 2018 | Opened | A | Market home court 3.68 (2014) to 3.30 (2018); 2.9 to 4.0 by conference |
| [KenPom Substack: Let's talk about FAU](https://kenpom.substack.com/p/lets-talk-about-fau) | Season not named | Opened | B | Spread RMS miss 11.3, mean miss 8.87; four to five seasons of history help |
| [SI on KenPom preseason projections](https://www.si.com/college/vanderbilt/basketball/kenpom-preseason-projections-high-on-vanderbilt-basketball-ahead-of-2025-26-season) | Oct 2025 | Opened | B | Preseason weight reaches zero after game 27 (quoting the FAQ, which I did not open) |
| [Torvik FAQ](https://adamcwisports.blogspot.com/p/every-possession-counts.html) | Current | Opened | A | Formulas, recency, blowouts, prior phase-out, Barthag |
| [Torvik data notes](https://adamcwisports.blogspot.com/p/data.html) | Current | Opened | A, C | Time Machine coverage; the 96-69-5 betting note (C) |
| [barttorvik.com](https://barttorvik.com/) | Current | Blocked by robots rules | None | Not scraped; use cbbdata |
| [EvanMiya: Bayesian performance rating](https://blog.evanmiya.com/p/bayesian-performance-rating) | Oct 2025 | Opened | B | Player ratings, prior strength, preseason handling |
| [EvanMiya: relative ratings](https://blog.evanmiya.com/p/introducing-relative-ratings-and) | Feb 2024 | Opened | B | Game predictions, pre-game backtest, matchup adjustments |
| [Silver Bulletin: SBCB methodology](https://www.natesilver.net/p/sbcb-methodology) | Current | Opened | A | Elo constants, per-team home court, travel, reversion |
| TeamRankings: [part 3](https://www.teamrankings.com/blog/ncaa-basketball/under-the-teamrankings-hood-part-3-pros-and-cons), [part 4](https://www.teamrankings.com/blog/ncaa-basketball/under-the-teamrankings-hood-part-4-models-models-everywhere), [preseason ratings](https://www.teamrankings.com/blog/ncaa-basketball/preseason-rankings-ratings-explained), [FAQ](https://www.teamrankings.com/blog/ncaa-basketball/betting-predictions-faq) | 2011 to 2022 | Opened | B | Accuracy against KenPom, model family, prior correlations, old ATS records |
| TeamRankings movement tables: [spreads](https://www.teamrankings.com/ncb/odds-movement/ats/results), [totals](https://www.teamrankings.com/ncb/odds-movement/over-under/results) | Live | Opened | B | 84,770 and 83,139 games since 2008 |
| [Massey: theory page](https://masseyratings.com/theory/massey.htm) | Older | Opened | A | Maximum likelihood, decay, margin returns |
| [Haslametrics: About](https://haslametrics.com/about.php) | Current | Opened | B | Shot-based ratings, momentum, consistency |
| [ESPN BPI explainer](https://www.espn.com/blog/statsinfo/post/_/id/125994/bpi-and-strength-of-record-what-are-they-and-how-are-they-derived) | 2016 | Opened | B | Bayesian prior, rest and travel, calibration |
| NET: [NCAA explainer](https://www.ncaa.com/news/basketball-men/article/2021-12-06/college-basketballs-net-rankings-explained) and [CBS on the 2020 change](https://www.cbssports.com/college-basketball/news/ncaa-announces-changes-to-simplify-formula-for-college-basketballs-net-ratings) | 2020, 2021 | Opened | B | The two parts of NET |
| [TRACR at The Analyst](https://theanalyst.com/articles/tracr-for-college-basketball/) | Feb 2024 | Opened | B | Stats Perform's rating |
| [Talisman Red: explanation](https://talismanred.com/ratings/hoops/explanation.shtml) | 2021-22 data | Opened | B | Straight-up and totals accuracy against the opening line |

### Data and tooling pages

| Source | Date | Status | Grade | What it gave this pack |
| --- | --- | --- | --- | --- |
| [Prediction Tracker: season files](https://www.thepredictiontracker.com/basketball.php) | Current | Opened; downloads blocked in my sandbox | B | 23 season files, 2003-04 to 2025-26; the 2025-26 header |
| [Prediction Tracker: daily CSV](https://www.thepredictiontracker.com/predbb.html) | Current | Opened | B | Daily file with opening and updated lines |
| [Prediction Tracker: results](https://www.thepredictiontracker.com/bbresults.php) | Dec 14, 2026 | Opened | B | Season-to-date error by system, the line and the opener |
| [ESPN scoreboard feed](https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=50&limit=400) | Dec 2026 | Opened (first 100,000 of 575,000 characters) | A | Neutral flag, team ids, non-Division I opponents, no odds block seen |
| [cbbdata README](https://github.com/andreweatherman/cbbdata) | Current | Opened | A | Torvik ratings by day, box scores, MIT licence, free key |
| [CBBD data availability](https://api.collegebasketballdata.com/data-availability) | Current | Opened | A | Lines from 2013, adjusted efficiency from 2014, tiers |
| [CFBD API tiers](https://collegefootballdata.com/api-tiers) | Current | Opened | A | Free tier of 1,000 calls a month |
| [The Odds API](https://the-odds-api.com/) | Current | Home page only | B | CBB sport key and historical access unverified |
| [OddsPapi blog](https://oddspapi.io/blog/?p=4902) | Undated | Opened | B | Vendor claim of timestamped historical snapshots |
| [SportsDataIO](https://sportsdata.io/cbb-confirmed-coverage), [BigDataBall](https://www.bigdataball.com/datasets/ncaa/cbb/), [Scottfree](https://scottfreellc.github.io/alphapy-sports/data/schema.html) | Current | Opened | B | Paid or unclear options, for Kylor's call |

### Papers

| Source | Date | Status | Grade | What it gave this pack |
| --- | --- | --- | --- | --- |
| [Colquitt, Godwin and Caudill](https://ideas.repec.org/a/bla/jbfnac/v28y2001i1-2p231-248.html) | 2001 | Abstract | A | Conference markets efficient given their information |
| [Paul and Weinbach](https://econpapers.repec.org/RePEc:spr:jecfin:v:29:y:2005:i:3:p:403-408) | 2005 | Abstract | A | Efficiency not rejected; 20-point favorites anomaly |
| [Hickman](https://verso.uidaho.edu/esploro/outputs/journalArticle/Efficiency-in-the-madness-examining-the/996651783101851) | 2020 | Abstract | A | Tournament market efficient, 1996-2019 |
| [Hickman and Metz](https://econpapers.repec.org/RePEc:taf:applec:v:57:y:2025:i:31:p:4506-4522) | 2025 | Abstract | A | Turnover affects line accuracy for a few weeks |
| [Berkowitz, Depken and Gandar](https://ideas.repec.org/a/eee/finmar/v25y2015icp16-32.html) | 2015 | Abstract | A | Totals line improves the sides line |
| [Berkowitz, Depken and Gandar working paper](https://belkcollegeofbusiness.charlotte.edu/economic-working-papers/wp-content/uploads/sites/850/2012/10/wp2016-012.pdf) | 2016 | Opened | A | Money lines shrink Wolfers' gap; not peer reviewed |
| [Wolfers](https://www.stat.berkeley.edu/~aldous/157/Papers/PointShaving.pdf) | 2006 | Opened | A | 44,120 games; the heavy-favorite skew |
| [Gregory](https://users.ssc.wisc.edu/~jmgregory/Gregory_pointshaving.pdf) | 2017 | Opened | A | End-of-game strategy reproduces the skew; working paper |
| [Lopez and Matthews](https://arxiv.org/pdf/1412.0248) | 2014 | Opened | A | Adjusted efficiency against spread; first-place entry weights |

### Practitioners and media

| Source | Date | Status | Grade | What it gave this pack |
| --- | --- | --- | --- | --- |
| [VSiN: 2026 college basketball betting guide](https://vsin.com/wp-content/uploads/2026/10/2026-VSiN-College-Basketball-Betting-Guide.pdf) | Oct 2026 | Opened | B | Seven-factor grades; 87.7% of teams return two starters or fewer |
| [VSiN: how-to guide for power ratings](https://vsin.com/how-to-bet/how-to-guide-for-making-power-ratings/) | Apr 2020 | Opened | B | Youmans' 100-point grade; Las Vegas oddsmakers' methods |
| VSiN first-month trends: [2025-26](https://vsin.com/college-basketball/college-basketball-first-month-trends/), [2026-27](https://vsin.com/college-basketball/college-basketball-first-month-trends-2/) | 2025, 2026 | Opened | C | In-sample trends |
| [VSiN: home court advantage](https://vsin.com/college-basketball/determining-college-basketballs-true-home-court-advantage/) | 2025 | Opened | B | 3.3 non-conference, 2.9 conference (2022-23 to January 2025) |
| [VSiN: scoring spike](https://vsin.com/the-vsin-daily/what-bettors-should-know-about-college-hoops-scoring-spike/) | Dec 2025 | Opened | B | Pace 65.1 to 67.6; scoring falls about 1.5 points in conference play |
| [VSiN: neutral-court systems](https://vsin.com/college-basketball/college-basketball-betting-systems-for-early-season-neutral-court-games/) | Undated | Opened | C | Mined neutral-court and idle-team records |
| Action Network: [McGrath power ratings](https://www.actionnetwork.com/ncaab/college-basketball-projections-picks-power-ratings-score-model), [tempo](https://www.actionnetwork.com/ncaab/college-basketball-betting-teams-playing-faster-increased-tempo), [3-point rate](https://www.actionnetwork.com/ncaab/college-basketball-betting-trends-3-point-rate-over-under), [how to bet](https://www.actionnetwork.com/ncaab/how-to-bet-on-college-basketball) | 2018 to 2026 | Opened | B | Simple score model, pace and spreads, 2018-19 totals, limits |
| Covers: [Merril's handicapping guide](https://www.covers.com/editorial/Article/246f92df-55b0-11e7-b2f0-005056830dca/How-to-handicap-college-basketball-betting-odds-college-basketball-odds-March-Madness-betting-NCAAB-Betting-Odds-NCAA-tournament-bracket), [Torvik ratings explainer](https://www.covers.com/ncaab/what-are-torvik-ratings) | Oct 2025; Jul 2026 | Opened | B | Qualitative checklist; PRPG! as an absence tool |
| [ESPN Chalk: how Ken Pomeroy changed the market](http://www.espn.com/chalk/story/_/id/19045118/college-basketball-how-ken-pomeroy-former-weatherman-changed-cbb-betting-market) | Mar 2017 | Opened | B | Oddsmakers use KenPom; openers within about a possession |
| [Chicago Sun-Times via inkl](https://www.inkl.com/news/hitting-the-books-in-college-so-many-hoops-games-so-many-opportunities) | Undated | Opened | B | Oddsmakers on volume and on the close as a rating |
| [docsports: Pinnacle Pulse](https://www.docsports.com/pinnacle-pulse-14.html) | Feb 2006 | Opened | B | Old Pinnacle limits on college basketball |

### Rules, schedule and integrity

| Source | Date | Status | Grade | What it gave this pack |
| --- | --- | --- | --- | --- |
| [NCAA.com: 27 numbers from opening night](https://www.ncaa.com/news/basketball-men/article/2026-11-03/27-numbers-college-basketballs-opening-night) | Nov 2026 | Opened | B | 182 games on opening day |
| [NCAA.com: 2027 tournament schedule](https://www.ncaa.com/news/basketball-men/article/2024-04-06/2024-march-madness-mens-ncaa-tournament-schedule-dates) | Dec 2026 | Search result text; the page was empty when fetched | B | 76-team field and the March dates |
| [NCAA player availability policy](https://ncaa.com/_flysystem/public-s3/files/NCAA%20Player%20Availability%20Reporting%20Policy_010526.pdf) | Jan 2026 | Opened | A | Report timing and fines for championship games |
| [NCAA on prop bets](https://www.ncaa.org/news/media-center-ncaa-urges-gambling-commissions-to-eliminate-prop-bets/) | Jan 2026 | Opened | A | Ask to ban props and first-half under spreads |
| [NCAA.org rules changes](https://www.ncaa.org/?p=3277) | 2025 | Opened | A | Continuous-motion and coach's-challenge changes |
| CBS: [availability reports](https://www.cbssports.com/college-basketball/news/ncaa-tournament-injury-reports/), [32-game season](https://www.cbssports.com/college-basketball/news/ncaa-set-to-allow-college-basketball-schedules-increase-to-32-game-season-beginning-in-2026-27) | Mar 2026; Jun 2025 | Opened | B | Five conferences' reports (Mar 4, 2026); the optional 32nd game (Jun 25, 2025) |
| [Fox Sports: 2026-27 rule changes](https://www.foxsports.com/stories/mens-college-basketball/2026-2027-ncaa-season-rule-changes) | 2026 | Opened | B | Age-based eligibility and the lawsuits |
| [Sports Betting Dime](https://www.sportsbettingdime.com/?p=757994) | Undated | Opened | B | State bans on college props |
| [Justice Department release](https://www.justice.gov/usao-edpa/pr/26-people-charged-alleged-bribery-and-point-shaving-scheme-fix-ncaa-cba-mens) | Jan 15, 2026 | Opened | A | The 2026 fixing case |
| [ABC7 Chicago](https://abc7chicago.com/post/many-college-players-among-dozens-charged-point-shaving-plot/18409452/) | Jan 2026 | Opened | B | Coverage of the charges |

### Books

None of these was read, and nothing in this pack comes from their text. The descriptions come from publisher, retailer and review pages seen in search results. They are available from a bookstore or library; I did not look for copies elsewhere.

| Book | Author and year | What it is known for | Status |
| --- | --- | --- | --- |
| Basketball on Paper | Dean Oliver, 2004 | Introduced the Four Factors (shooting, turnovers, rebounding, free throws) and possession-based team analysis; [Basketball-Reference](https://basketball-reference.com/about/factors.html) summarizes weights of 40, 25, 20 and 15 percent, from NBA data | Not read |
| The Logic of Sports Betting | Ed Miller and Matthew Davidow, 2019 | How sportsbooks operate, the math of prices and the value of points against percentage edge, and the idea of attack surface (the wide array of markets a bettor can pick from) | Not read |
| Squares & Sharps, Suckers & Sharks | Joseph Buchdahl, 2016; second edition 2021 | Luck against skill, market efficiency and process over outcome; the author runs a site that verifies tipster records | Not read |
| Blue Ribbon College Basketball Yearbook | Annual | Team, player and coach scouting that bettors have used as qualitative input; a [Las Vegas Sun](https://m.lasvegassun.com/news/2009/oct/20/yearbook-gives-readers-ideas-college-hoops-bets/) note (dated October 2009 only by its URL) says it carries no betting odds | Not read |

### Found, not read in full

| Item | Why it might matter | Status |
| --- | --- | --- |
| Humphreys, Paul and Weinbach (2014), Eastern Economic Journal 40: 518-534, on price movements in NCAA basketball spreads | The line-movement literature | Citation only, from an author's [CV](https://mba.coastal.edu/media/2015ccuwebsite/contentassets/documents/wallcollege/facultyvita/econandfin/Weinbach_CV_August_2020_CCU.pdf) |
| Paul and Weinbach (2011), Journal of Sports Economics 12(4): 432-447, [Investigating Allegations of Pointshaving in NCAA Basketball Using Actual Sportsbook Betting Percentages](https://econpapers.repec.org/RePEc:sae:jospec:v:12:y:2011:i:4:p:432-447) | Tests Wolfers' claim with betting percentages and spread moves and finds little evidence of widespread shaving | Abstract page opened |
| [A case study in sports law analytics: the debate on widespread point shaving](https://doi.org/10.3233%2FJSA-150011) | Reviews the responses to Wolfers; most follow-up work did not support his conclusion | Abstract page opened; authors and journal not shown there |
| [University of Illinois news, Sept 1, 2006](https://las.illinois.edu/news/2006-09-01/no-foul) | Economists Bernhardt and Heston dispute Wolfers, arguing the patterns are intrinsic to basketball | News story opened |

### Repo documents consulted

The public clone of the engine, read-only. I read:

- **Documents:** README, CHARTER, CLAUDE.md, PLAYBOOK, `config.yaml`, research notes 10, 12a, 14, 24a, 32 and 33, and decisions 0001, 0037, 0039, 0054 and 0057.
- **Code, in part:** `espn.py`, `wagerhouse.py`, `books.py`, `sources.py`, `playbook.py`, `slate.py`, `scorecard.py`, `self_review.py`, `readiness.py`, `nba_script.py`, `nba_data.py`, `ops/agent_prompt_nba.md` and `scripts/research24/pt_open.py`.

## Gaps: what could not be verified

These are the places where this pack stops short. Each has a cheap way to close it, and none changes the main conclusion that the close is hard to beat.

### Not verified

| Gap | Why it matters | Cheapest way to close it |
| --- | --- | --- |
| I computed no statistics from the Prediction Tracker season files. My sandbox's proxy returned 403 on all 23 downloads | The strongest free test (E1) rests on files I only listed | Run E1 from the engine's own environment, as research 14 and 24 did for football and the NBA |
| Only the 2025-26 file's header was read | Older seasons may have fewer systems or other columns | Print every file's header before E1 |
| What `line` and `lineopen` record, and when | Football files carry no publication times (research 10), so a system's number may have seen the close | Log the daily CSV from now on; read the site's notes |
| The Pinnacle NCAAB league id, the Wagerhouse CBB sub-type and the Action Network league key | Nothing can be logged without them | List basketball leagues from the Pinnacle guest API; list Wagerhouse sub-types from the client |
| Whether ESPN carries CBB pregame odds | The NBA data module carries odds with each game; I saw no odds block in eight games | Fetch one pregame slate and look |
| CBBD line providers, rate limits, and whether the CFBD key works there | The only free multi-season totals history | One call per endpoint with the free key |
| How far back the Torvik Time Machine and the cbbdata archive reach, especially before February | Point-in-time ratings are the core of E3 | One authenticated cbbdata call listing archive dates |
| Whether Torvik authorizes cbbdata's feed | A feed that disappears breaks the model | Read the terms before depending on it |
| Methods of Sagarin, LRMC, Dokter, Sonny Moore, Dunkel and The Power Rank | They are inputs to E1 as black boxes only | Not needed for the first season |
| The season behind KenPom's 11.3 spread miss | It sets the starting SD for sides | Replace it with the SD measured from E1's files |
| A total-score SD and CBB key numbers | The config has no basketball key numbers and I found no total SD | Measure both from the archives |
| Paywalled depth: KenPom, EvanMiya's paid tools, Action Network and VSiN subscriptions, Unabated | I read free pages only | If Kylor subscribes, the research agent can read them in his signed-in browser at his direction |
| Books | None was read | A library copy; the paper sources above cover the same ground in the author's own words |
| Full texts of the papers read as abstracts only | Only abstracts were read | Open-access copies or a library request |
| Wagerhouse's own CBB limits and market depth | Volume is pointless if limits are tiny | Check the first week of logs |
| Eligibility litigation | A ruling can change lineups overnight | The agent's availability check |

### Where the evidence is thin

- **Early-season turnover.** One paper and one count of returning starters. The net edge after our own ratings' early weakness is unknown.
- **Situational spots.** Every row is grade C and mined in-sample.
- **Scoring-level shifts.** Two examples and one rule of thumb about conference play.
- **Player-level and Elo ratings.** EvanMiya and SBCB publish methods but no accuracy figures.
- **The 76-team tournament.** There is no history at all.
