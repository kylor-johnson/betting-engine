# Playbook: how this engine picks bets

**Approved 2026-11-23 (decision 0018); built the same night (decisions 0019 to 0022); kept in line with the charter by decision 0027.** This file sits next to `CHARTER.md` and outranks every handoff, prompt and research note on *how a pick is chosen*. The charter owns the purpose, what reaches Telegram, the money rules (units, cap, stops) and the locked rules. This file never quotes a dollar amount.

## 1. What changed and why

Until now the engine treated Pinnacle's line as the truth and looked for places where Wagerhouse disagreed with it. That is a price checker. It produces almost no picks, and when it does, they are about the book, not the game.

**From here on, the engine handicaps the game and picks the bets its own handicap says are good.** Other books are one input. They are a sanity check and a price filter, never the reason for a pick and never the thing that decides it.

## 2. The method in one paragraph

First, predict how each game will play out (the **game script**): who leads, by how much, how many plays, how often each team passes. Then adjust that script for injuries, weather, rest and travel. Then price every market that script touches (team totals, game total, side, player props, halves), using the engine's own numbers. Bet the ones where our number beats Wagerhouse's by enough, starting with the markets where the method has the most room: props and team totals first, sides last.

## 3. Step by step (what code does for every game)

### Step 1: the script

| Piece | How it is built | Data we have |
|---|---|---|
| Implied team points | From the spread and total (Bills −16.5, total 45 → 30.75 to 14.25) | Wagerhouse lines, every read |
| Expected lead path | Implied margin, plus how often teams with this margin lead at halftime | nflverse play-by-play 2015+ |
| Plays per team | Neutral-situation pace (seconds per play when the score is within 7), adjusted for the expected lead: leaders slow down, trailers speed up | Play-by-play |
| Pass rate | Pass rate over expected (PROE) in neutral situations, then shifted by the expected lead (trailing teams throw more) | Play-by-play has `pass_oe` and `xpass` |
| Throw out outliers | Games against the league's top and bottom 3 defenses get half weight in a team's averages | Tested, no held-out gain, off (research 17) |

### Step 2: adjust the script

| Adjustment | Rule | Status |
|---|---|---|
| Quarterback out | Each starter's own value: 1.9 + 0.445 × (his EPA per dropback − his replacement's) × the team's dropbacks a game, inputs from earlier games, shrunk toward a backup level; `engine qb-value` lists them. The script model uses these points (`qb_pts`) instead of a yes/no flag (decision 0050) | Measured: the market charges 3.3 points on average, 0.9 for a like-for-like backup up to 5.4 for a star; per-quarterback beats one flat size on 2023-26 (research 34) |
| Sourced news, every sport | The research agent's `adjustments.yaml` entries move our number by the part Pinnacle has not moved for since the news broke; added after the blend, at full size. What Pinnacle has priced is measured from its earliest read in the 12 hours before `news_at`. An entry larger than NFL 3 (or, for an NFL spread, the team's starter value plus 1.5, decision 0050), college 5.5 or NBA 6 points (decision 0053) counts for nothing, and the news counts toward the CHECK distance (decision 0036). In a tracked (paper) or shown-only lane or market, a news pick is staked when `news_picks` is on: NFL full-game and college team totals (decision 0044); NBA has no news picks (its sizes are not measured). An entry counts for nothing on a game and market the research agent marked Pass (decision 0044). News counts only once Pinnacle has been read since it broke. | Live (decisions 0029, 0033, 0036). College starter ruled out before the game = about 4 points; NFL starter out = his value in `engine qb-value` (research 21, 22, 34). NFL quarterback news is also priced by the engine itself (decisions 0050, 0051): every ESPN status change, reporter post and practice report on a team's current starter (or a returning injured starter) changes his chance to sit or play (research 34b: Questionable 89% / 55% / 40% after a full / limited / no practice); each change moves the spread by his value and the total by 1.35 + 0.329 × the same gap, times the change. Only changes in the last 6 hours count, and only while Pinnacle has not moved for them (its size beats ours); older ones are priced and the model counts the starter out. A rise after he left his last game is dated to that game. A typed entry for the same team (or the game's total) wins |
| Injury clusters | Two or more starters out in one unit (OL, DL, secondary) shift that matchup: rushing efficiency up against a gutted defensive line, targets up against backup corners | Tested, no held-out gain, off (research 17) |
| Who absorbs the volume | A player out → his targets, carries or minutes go to teammates by their recent share. A player returning → the others lose share | Built in both props models; the history says the target bump is smaller than people expect (research 06). NFL (decision 0060): only his position group absorbs it, at the larger of his season-long and last-two-games share; a Questionable teammate counts at the share of such players who sat, by his last practice (DNP 58%, limited 33%, full 25%); a healthy scratch moves nothing (research 39) |
| Wind | Above 6 mph, scaled per mph (the script's and the wind model's knot; published studies say about 8) | Tested: 10 to 19 mph Unders hit 56 to 60% (research 04, 05); effect weaker since 2024. The script's totals lead used actual kickoff wind, not the forecast; re-test on forecasts (research 18) |
| Rain | Fewer passing yards | Live input to the NFL script since it was built; not tested on its own |
| Rest and travel | Short week, off a bye, long trip, altitude | NBA tested and already priced (research 14, 2d); NFL not tested |
| Referees | Crew penalty and total history | Tested, no held-out gain, off (research 17) |
| Look-ahead and trap spots | Rivalry or big game next week | Folklore until tested; tracked, zero weight |

### Step 3: our number for every market

From the adjusted script, the engine prices:

1. **Player props**: usage (target share, carries, snap share, air yards; minutes for the NBA) × the script's team points and expected margin, read off the median (books price the median, not the average). Coverage type is not buildable (free data has 2023 only); blitz and box splits were tested and are off (research 17).
2. **Team totals**: each offense's scoring per drive against this defense, times the script's drives.
3. **Game total**: the two team totals added up, plus weather.
4. **Side**: the difference between the team totals, priced with how real games land (3 and 7 matter).
5. **First half and quarters**: not built. Period lines and team totals are logged only.

### Step 4: decide

For each market, **edge = our chance of winning − the chance Wagerhouse's price needs** (52.4% at −110).

| Market | Minimum edge to be a pick | Why this order |
|---|---|---|
| Player props | 4% | Where the script method lives; smaller limits, softer lines |
| Team totals | 3% | One offense against one defense is the cleanest read |
| Game totals | 3% | Script plus weather |
| First half and quarters | 4% | Thinner data |
| Sides | 3% | The hardest market; also the one most tests have failed in |

**Where the market comes in, and only here:**
- **Price filter.** Never bet a number worse than ours. If another book has a better number than Wagerhouse, the card says so (you can't bet it, but it tells you Wagerhouse is worse).
- **Sanity check, not a veto.** If our number (our script plus any counted news, decision 0036) is far from the market (more than 3 points on a side, more than 4 on a total, 15+ points of chance on a prop), the pick is marked **CHECK**. A gap that big usually means news we don't have. The research agent must find what the market knows before it can go out. "Nothing found" is a hold. A clear needs a positive sourced reason the market is wrong and what the current number already assumes (decision 0025); a cleared pick is staked and sent like any other B pick in a staked lane or market (decision 0027), and tracked at $0 in a tracked one (decision 0044). These distances are the NFL's; NBA uses 4 / 6 / 5 and college 6 / 7 / 6 points (side / total / team total).
- **Blend.** Our number is pulled part of the way toward the market before the edge is computed. That is the one lesson every serious modeller agrees on (Benter: a model that ignores the market loses to it). Weight on **our** number: team totals 0.4, totals 0.35, sides 0.25 (the starting weights, kept by Kylor's choice); props 0.15 NFL and 0.25 NBA, the forward test's best (decision 0036). "The market" is Pinnacle's line moved by its price lean (−3 at −125 is about −3.5), else Wagerhouse's line. A weight changes only after 40 graded candidates, by a session, with a decision note (decision 0022); `engine playbook-record` shows the fitted weight against the current one.

### Step 5: always produce picks

**Every slate gets a pick list.** For each lane, it shows the top picks by edge with a grade. No caps on the number of bets (decision 0041; Kylor, Nov 25: "there should be no cap on the number of bets"): no weekly or daily count, no props-per-game count and no one-unit-a-game limit. Every A or B pick in a staked lane is sent with its stake. The config switches stay (`max_per_period`, `props_per_period`, `props_per_game`, `game_cap_units`; 0 = off). Still in force: one full-game position per game, frozen at first qualification (since decision 0045 a $0 tracked pick holds only the game's tracked slot: a news pick or a staked-market pick on the same game is still issued and staked, and the tracked pick stays beside it at $0); a pick Pinnacle has moved against is set aside before that pick is chosen (decision 0036); the 10-unit stop per sport.

- **A**: clears the minimum edge, no CHECK flag, and the principle behind it has passed a test.
- **B**: clears the minimum edge; the principle is untested or the pick is CHECK-cleared.
- **C**: the best the model has that day, under the minimum edge. Shown so you always see what the model thinks; never staked.

"No pick" is never the whole answer: the card and the board show the best C picks and why they fell short. Telegram carries only staked picks; the 9am recap says what was not sent and why.

## 4. Staking and grading

- Every pick is frozen at the Wagerhouse number when issued, with a "don't bet past" number, and graded on the result and against the closing number.
- **Stakes:** A = 1 unit, B = half a unit, C = nothing; units and the stops are in the charter's Money section. Since decision 0054 (Kylor, Dec 2) nothing is staked except NFL underdog-only teaser tickets, sent again by decision 0055 (Kylor, Dec 2). Every other lane, news picks included, is tracked, not sent: issued, frozen and graded at $0 until a rebuilt model earns a lane back with a new decision note. Closing-line value after the price, on one scale for every market, is on the tracker and the record (decision 0044). A prop's profit is graded at the worst Wagerhouse price its message said to take; a prop whose player does not play, or a game with no final score after 72 hours, is void (decision 0036). Research 18's restart numbers are the yardstick for keeping a lane staked.
- **Every pick shows where its edge came from:** the part it would have if our number were the market's (that is only Wagerhouse's price against Pinnacle) and the rest, which is our handicap (decision 0027). The charter's rule stands: a price gap alone is never a reason.
- **Every principle keeps its own record.** After 4 weeks and 40 picks, a principle whose picks lose against the closing number is cut to zero weight by a session, with a decision note; the lane-change line then reaches Telegram (charter drift guard). A principle that wins gets more weight. Nothing does this automatically: `engine playbook-record` reports the fitted weight, and the only automatic Telegram line is the review line in the charter.
- Results alone take thousands of bets to prove anything, so the closing number is the scorecard week to week, and results are shown next to it.

## 5. Per sport

### NFL
The full method above. Strongest areas: props from usage and script, team totals, wind totals. Inputs we have free: play-by-play (pace, PROE, EPA, success rate), snap counts, target share and air yards, coverage type (nflverse participation file), blitz and box counts (FTN charting), injury reports, Open-Meteo weather. Not free: route participation, first-read rate, yards per route run. We use snap share times pass plays as the stand-in. Since decision 0049 (Dec 2, Kylor's choice) NFL spreads and totals are sent again and team totals stay tracked; decision 0044 had tracked them all because its weight against the close is below 0 on 2023-2026 in every variant tried, even on games where both teams started their usual quarterback (research 29). An NFL team-total pick is sent when sourced news (a starter out, sized at his own value, decision 0050) is what clears the bar, and the same news moves the staked spreads and totals, so the research agent's NFL job is still finding that news first.

### College football
Script from the spread and total; per-play efficiency (PPA per play, success rate) and tempo (plays per game) from CollegeFootballData's free tier, garbage time removed (decision 0034; research 23: more accurate than points per game, still not better than the close). Quarterback news is the biggest single adjustment: a starter ruled out before the game is worth about 4 points to the market, about 5 when he was the team's weak passer, and only about 1 point of it usually moves after the opener (research 21, corrected by research 22: 21's 3.5 mixed in-game injuries the market could not know). The college script lost its tests (research 16 and 23), as the NFL's did; Kylor chose to stake college spreads and totals anyway (decision 0035), and unpriced, sourced news still moves the number (decision 0029). College team totals are tracked, not sent: break-even at Wagerhouse's -115 to -125 (decision 0044); a team-total news pick is still sent, and paper lane T1 tracks them with the season's scoring level corrected. Bowl season adds opt-outs and portal exits, which land after the lines open: extra college research runs at 12:15 and 4:15 MT from Dec 14 to Jan 12 (decision 0034). No scheme data (stacked box, pressure) without paying, so college picks lean on totals and quarterback situations. Early season: numbers built on last season lose against the close in weeks 1 to 4 since the transfer portal (research 14 2c; research 23 found the same with our own model, with or without returning production, talent and SP+ priors); a 2027 forward test is written down (research 23). Our number against Wagerhouse's first number is kept on paper (`docs/lanes/COLLEGE-OPENERS.md`). The research agent's sheet carries a matchup and a luck block from CollegeFootballData, context only. Wind does not help college totals (research 20).

### NBA
The script is pace and minutes: the expected margin sets blowout risk (starters sit), pace sets possessions, and injuries move minutes and shots to teammates. The props model already does most of this. Sides and totals come from team pace and efficiency adjusted for who plays. Rest and travel are already in the market; they move the script (minutes), but they are not a reason on their own. NBA spreads, totals and team totals are tracked, not sent (decision 0044): the script sits about 2 points a team above the market this season, and with that corrected it has no edge (research 29). NBA props are tracked, not sent, since decision 0052 (Kylor, Dec 2): on 2,796 graded NBA props, the blend that predicts best gives the model about 5% (0.25 predicts worse than Pinnacle alone); the model leans to unders (45% chance of the over on average against 49% that hit), and correcting the lean leaves nothing; its 959 tracked disagreements went 485-474, −36.8 units, though they claimed a 12.4% edge. Research 35 measured NBA player value: a regular out moves the spread about 1.5 points (per player adds nothing over that), a star out lowers the total and a role player out raises it, and Pinnacle moves within minutes of NBA news, faster than our relay, so no NBA news path was built; the sizes are in the NBA agent guide (decision 0053).

## 6. Red team: what we take from published methods, and what we don't

We copy methods, never picks.

**Primary method sources** (research 14a; every point is [ASSERTED]: none shows an audited record):

| Source | Principle | Where it sits in the engine | What testing found |
|---|---|---|---|
| **Billy Walters** (14a §1) | Power ratings give a predicted score to compare to the line; update slowly | Game scripts; market-implied ratings; the early-week NFL paper lane | Ratings, pace, EPA and the scripts lost to the close (research 02-04, 15, 16, 23, 29); early-week lane not graded yet |
| Walters | Player values: a QB about a touchdown, top non-QBs 2.5-3, most about zero | News path, by what Pinnacle hasn't priced (NFL QB 2.5-2.7, college about 4; research 14, 21, 22) | Live; the NFL path has not fired yet |
| Walters | Injury clusters | NFL script adjustment | No held-out gain, off (research 17) |
| Walters | Home field is shrinking | In Pinnacle's line already; never added by hand | Not tested on its own |
| Walters | Key numbers 3, 6, 7, 14 | Landing tables for every price and grade; Wong teasers cross 3 and 7 | **The one lead above luck: underdog teaser legs** (research 33 §2, decision 0048) |
| Walters | Bet favorites early, underdogs late | Tracker results by how early a pick was issued | College 2021-26: fails (research 33 addendum 2, test W2); NFL openers not in free history |
| Walters | Upgrade a team that just lost by 19+ | Not in the engine | Inside luck in the NFL and college (test W1); not adopted |
| Walters | Follow the market-leading books | Pinnacle is the reference for every pick and grade | Built |
| Walters | Unit = 1% of bankroll, 3 units at most | A = 1 unit, B = half | Matches |
| Bill Benter (14a §4) | Fit the market as a feature; judge a model by what it adds over the market, out of sample | The blend toward Pinnacle; every model graded against the close | Built |
| Bob Voulgaris (14a §3) | Minutes and lineups, then a possession simulation, mostly totals; an edge decays once books notice | NBA script and props | NBA script tracked, not sent (decision 0044) |

Walters' edge also came from information and a betting network, which a free-data engine can't copy (14a).

Data points to red-team, never inputs or reasons: Warren Sharp, ArmchairLogan's site (research 33 addendum), handicapper leaderboards (research 33 §5).

| Claim in the wild | What we do with it |
|---|---|
| Game script drives props and totals | **Core of this playbook** |
| Team totals over game totals | Adopted (Step 4 order) |
| Pace and PROE project plays and passes | Adopted. Note: our full-game pace totals model failed against the close (research 02), so here it feeds team totals and props, where it has not been tested yet |
| "Teams with a 100-yard rusher went 48-6" | Hindsight: the rushing came *because* they led. We use the real mechanism (leaders run more) through the script, not the stat |
| "8 of 10 passing leaders won by one score" | Descriptive, not predictive. The mechanism (close games keep passing volume up) is in the script |
| Wind matters from about 8 mph; 15+ is already priced | Matches our own data (strongest at 10 to 19 mph, nothing proven at 20+) |
| Referee ATS records (e.g. 26-47-2) | Small samples. Zero weight until a walk-forward test passes |
| Look-ahead and trap games | Zero weight until tested |
| Correlated parlays on one script | Not now: Wagerhouse's same-game pricing graded as a leak in your audit. Revisit with data |
| Line moves as a signal | The current line is an input to the script (it is where the market thinks the game goes). A move by itself is never a reason (charter) |
| Line shopping across five books | Not available: Wagerhouse only. Other books show as a price check |

## 7. What this replaces

- **Pinnacle is no longer the fair line.** It becomes the sanity check and price filter in Step 4.
- **"A Bet needs news Pinnacle hasn't moved for"** is replaced by Step 4's edge and grades. That old path still runs, but only as a $0 record on the card; it never sends (decision 0027).
- **The stale-number alerts** stay as a price note on the card and a trigger for a research run. They are not Telegram messages (decision 0027).
- **The research agent's job changes.** It no longer hunts for reasons to pass on a price gap. It checks the script's inputs (injuries, who is playing, weather, news the market has), clears CHECK flags, and writes the handicap in plain words. It still cannot type a number.

## 8. Build order (all built by Nov 23: decisions 0019 to 0022)

1. **NFL script engine** (pace, PROE, implied team points, lead path) and **team totals and game totals** priced from it, back-tested walk-forward on 2019 to 2025 to set the starting weights honestly. About 2 to 3 days.
2. **NFL props wired to the script** (the props model exists; it gets plays and pass rate from the script instead of only the spread and total), plus coverage-type splits. About 2 days.
3. **Pick list with A/B/C grades on the card and Telegram, every slate.** About 1 day. Picks start flowing here.
4. **NBA**: script from pace and minutes; props already exist. About 2 days.
5. **College**: script from CollegeFootballData; totals and QB situations first. About 2 days.
6. Per-principle records and re-fitting: the weekly self-review reports what the fit says; weights are frozen at the ones in force (decision 0068, replacing 0057's automatic moves; the one learned weight, NBA team totals 0.0, is kept).

## 9. What is built (2026-11-23)

| Piece | Status | Where |
|---|---|---|
| NFL script, sides, totals, team totals | Live, **spreads and totals staked** (decision 0049, Kylor's choice, Dec 2); **team totals tracked, news picks staked** (decision 0044). History: weight below 0 on 2023-26 in every variant (research 28, 29); before that staked (decision 0026); walk-forward weight 0 for 2024-26 (research 15); fitted without actual weather since decision 0036, plus a forecast-wind term (−0.27 points of total per mph above 6, fitted on 2024-2025 forecasts, better on 2026); per-quarterback points instead of the backup flag, and quarterback news priced by the engine while fresh (decision 0050, research 34) | `models/script.py`, `models/nfl_qb.py`, `picks/playbook.py` |
| NFL props | **Priced and logged for the move test, not issued as picks since decision 0068**; before that live, staked (decision 0040; paper for an hour under 0038): props model + script team points + expected margin (3 stats), blended 0.15 with Pinnacle (decision 0036) | decision 0021, research 16, 24 |
| NBA props | **Priced and logged for the move test, not issued as picks since decision 0068**; before that tracked, not sent (decision 0052, Kylor Dec 2: no information beyond Pinnacle on 2,796 graded props); staked Nov 24-Dec 2 (decision 0040): NBA props model (minutes), re-centred on outcomes, + script team points, blended 0.25 (decision 0036) | decision 0022, research 24 |
| NBA sides, totals, team totals | **Tracked, not sent** (decision 0044): walk-forward lost (research 16), about 2 points a team high this season with no edge once corrected (research 29), and the script cannot see who is injured; no news picks | `models/nba_script.py` |
| College sides, totals, team totals | Sides and totals **staked** by Kylor's choice (decision 0035); team totals **priced, not issued since decision 0068** (they lose at −115/−125), before that tracked, not sent, news picks staked, with paper lane T1 (level corrected) beside them (decision 0044): per-play efficiency and tempo since decision 0034; walk-forward lost (research 16, 23) | `models/college_script.py` |
| College openers | Paper: our number against Wagerhouse's first number, graded on the move to the close; off at 150 graded if the move is under 0.25 points or the record under 52.4% (decision 0034) | `picks/college_openers.py`, `docs/lanes/COLLEGE-OPENERS.md` |
| College matchup and luck blocks for the agent | Live, context only (decision 0034) | `models/college_context.py` |
| NFL Wong teasers | Live, staked (A), 1 NFL unit a ticket (size rule: decision 0062), **underdog legs only** (+1.5 to +2.5, total ≤ 49; decision 0048, Dec 1). Favorite legs (−7.5 to −8.5) are still frozen and graded, tracked, not sent; the record splits the two kinds (decision 0047). Why: underdog legs 266-70 (79.2%) since 2018 and above break-even in every era (2015-17 78.3%, 2018-22 78.7%, 2023-26 79.5%); favorite legs 63.6% in 2023-26; break-even 72.4% (research 33 §2). Kill rule: 100 graded underdog legs since Dec 1 below 72.4% = one Telegram review line; Wagerhouse's 2-team 6-point price worse than −110 = stop sending (each ticket says to check it) | decision 0014, 0019, 0047, 0048, 0055 |
| CHECK clearing by the research agent | Live for all three sports; a cleared pick is staked in a staked lane or market (decision 0027) and tracked in a tracked one (decision 0044) | `docs/cards/decisions/<date>-<sport>-checks.yaml` |
| Per-principle record and weight re-fit on every candidate | Live | `engine playbook-record`, `docs/lanes/PLAYBOOK-RECORD.md` |
| Schedule-adjusted form (NFL script) | Live: the one addition that helped (NFL totals, research 17) | `script.ADJUST` |
| Rain, wind | Actual kickoff weather removed from the NFL script (it was the look-ahead, research 18); forecast wind is a separate term; rain is off (no forecast history) (decision 0036) | `script.FORECAST_WIND` |
| College wind totals | **Failed** on day-before forecasts, 2024-2026: 57-53 at a 1-point edge; the closing total already prices it (research 20, decision 0032). Off | `models/college_wind.py` (test only) |
| Outlier half weight, injury clusters, referees | Built, tested, off (no held-out gain, research 17) | `script.py` |
| Blitz and stacked-box matchup splits for props | Built, tested, off (no held-out gain, research 17) | `props_matchup.py` |
| Coverage-type (man/zone) splits | Not buildable: free data has 2023 only | |
| Never into a move, one unit a game (off since decision 0041), CHECK clears with a reason, closing grades for props and team totals | Live (decision 0025, kept by 0026) | `picks/playbook.py` |
| NFL stop with teasers, review line, edge split (price against handicap); weekly dollar cap built but off | Live (decisions 0027, 0028) | `picks/playbook.py`, `bets/tracker.py` |
| NBA news-timed props | **Cut by decision 0068** (Pinnacle prices NBA news in about 10 minutes, research 35); was a paper test (decision 0025); its record stays on the page | `picks/news_props.py`, `docs/lanes/NEWS-PROPS.md` |
| Paper lanes: Wagerhouse trailing Pinnacle (all sports), early-week NFL against public ratings, NFL first halves and team totals | Wagerhouse trailing Pinnacle (L1) and NFL first halves and team totals (D1b) **cut by decision 0068** (below zero after the price beyond luck; records kept on the page); early-week NFL (F1) still paper, $0, never sent; off at 150 graded unless closing-line value is above zero (decision 0036, research 24 tests L1, F1, D1b); L1 picks are labelled fresh or standing gap and shown both ways, a label only (decision 0043) | `picks/paper_lanes.py`, `docs/lanes/PAPER-LANES.md` |
| Voids, props at the limit price, units-first messages, reads to 9pm | Live (decision 0036) | `picks/playbook.py`, `bets/tracker.py`, `config.yaml` |
| Full reads every 30 minutes in the 3 hours before an NBA tip | Live (decision 0037) | `poll.py`, `config.yaml` `read_pregame_hours` |
| A closing read 8-25 minutes before each NFL and college kickoff, any hour | Live (decision 0039) | `poll.closing_due`, `burst.closing`, `config.yaml` `closing_read` |
| The research agent's Pass vetoes its own news entry for that game and market | Live (decision 0044) | `playbook.agent_passed` |
| Closing-line value after the price, one scale for every market | Live on the tracker and the record (decision 0044); sides and totals on Pinnacle's closing price as well as its line, moved prop closes carried (decision 0069) | `playbook.clv_after_price`, `picks/closing.py`, `bets/tracker.py` |
| Teaser legs read at the bet-time line: E_bet and E_close, leg CLV, a review line on 30+ legs worse beyond luck by 1+ point | Live on the scorecard (decision 0069, Kylor's note 4) | `teasers.expect_legs`, `teasers.bet_time_review` |
| Teaser kill rules on one path: a STOP line when one of Kylor's graded 2-team 6-point tickets paid other than -110; a review line when history plus live underdog legs fall below break-even beyond luck | Live; lines only, the lane is never switched by code (decision 0071) | `teasers.review_events`, `teasers.price_events`, `teasers.pooled_review` |
| News-led picks marked on every lane (`news_edge`, `news_led`), old ones filled from their messages; a news post counts only for a player it names; a scorecard line for them | Live (decision 0072); staking unchanged | `playbook.grade_all`, `player_news.names_player`, `scorecard.news_line` |
| Quarter-Kelly stakes at the lane's low end, caps (1 a game, 3 a day, 8 a week, 1 a shared cause, half size on a second bet), hard stop at -10 units across lanes | **Shadow only** (decision 0073): logged in `shadow_stakes` for every pick and ticket from Dec 17; real money unchanged | `staking.shadow`, `staking.summary` |
| Fixed review dates (Jan 5, Feb 15, Apr 20, Sep 1): the only days a lane's state may change; first looks in `gates.FIRST_LOOK`, read by the self-review and the scorecard | Live (decision 0074) | `gates.next_review`, `self_review.PLAN` |
| Pre-registered gates per lane (scoring, move test, money, results, drawdown), counted since Dec 17 | On the scorecard; a report, never a switch (decision 0069) | `reports/gates.py`, `reports/scorecard.py` |
| Daily check: a staked lane issuing only $0 picks | Live, check 11 (decision 0044) | `checks.zero_stake_lanes` |
| College team totals with the season's level corrected (T1) | Paper, $0, never sent; every college team total, priced from the script fitted on earlier seasons plus this season's level (research 29's test), from 400 team-games played; judged with the tracked live rule at 60 graded with a Pinnacle close (decisions 0044, 0045) | `picks/paper_lanes.py` (`log_t1_games`), `playbook._t1_prior` |
| A $0 tracked pick never blocks a stakeable pick on the same game; the 9am recap names each tracked pick and yesterday's tracked results; lane lines say "sent" and "tracked, not sent" | Live (decision 0045, research 30) | `playbook.grade_all`, `playbook.run`, `bets/tracker.not_sent_line`, `lanes.say_state` |
| Early-week NFL lane (F1) reads the week once the public ratings post (Tuesday or Wednesday), for games 48+ hours out; the old Sunday-to-Tuesday window saw only last week's games and never fired | Paper, $0 (decision 0047 bug fix, research 32) | `paper_lanes.log_f1` |
| Closing-line value by how early each pick was first issued (under 6 hours, 6-24, 1-3 days, 3+ days), sent and tracked | Live on the tracker (decision 0047, research 32 §3) | `bets/tracker.timing_lines` |
| Fixes to 0045: a saved pick's slot (staked or tracked) is a stored column, not read from its note; a tracked pick never takes the `|staked` key; the tracker credits a bet to the sent pick before a $0 one on the same market and side; a paper lane T1 failure is a problem line, not a failed College pass; the recap lists tracked picks in issue order with a short reason, and a tracked teaser by its legs | Live (decision 0046, research 31) | `playbook.run`, `playbook.held_slot`, `playbook._live_college`, `bets/tracker.match`, `bets/tracker.not_sent_line` |
| Teaser tickets pair underdog legs only (`teasers.ticket_legs: underdog`); favorite legs frozen and graded, tracked, not sent; ticket text generated from that switch; kill rule as one review line on the lane-events path | Live (decision 0048, research 33) | `teasers.tickets_to_send`, `teasers.ticket_text`, `teasers.review_events` |
| NFL news desk: ESPN blurbs logged when they change (`injury_comments`); context (concussion, precaution) and practice level from blurbs and posts; play chances re-measured on 2016-2025; a stale uncounted downgrade makes a later return worth 0; partly priced engine entries turn the backup flag on; no double count in totals; other books' lines every read; timing log (`engine news-timing`) | Live, news picks tracked (decision 0056, research 37) | `nfl_qb.context`, `nfl_qb.sit_chance`, `nfl_qb.auto_entries`, `news.check`, `odds/books.py`, `reports/news_timing.py`, `playbook.qb_out`, `playbook.apply_news` |
| Underdog-only teaser tickets sent again | Live (decision 0055) | `teasers.real_money` |
| The recap's model lines lead with closing-line value after the price and its luck range; props paper suggestions count every model version and lead with closing-line value after Pinnacle's price | Live (decision 0061, research 40) | `tracker.clv_lead`, `props.paper_record` |
| Teaser ticket size: 2% of the betting bankroll (quarter Kelly at the low end of the leg rate), 1 to 1.5 NFL units | Built, 1 unit until Kylor gives a bankroll figure (decision 0062) | `teasers.ticket_units` |
| The move test (the share of our disagreement Pinnacle's close later agreed with) in the Monday scorecard; step one of the path back to money: 0.2+ on 100+ games, low end above 0, then tracked picks beat the close after the price, then Kylor's yes. Outside picks Kylor forwards are logged and graded against Pinnacle's close (a red team, never an input) | Built (decision 0063) | `engine scorecard`, `engine redteam` |
| Props lanes the pick rule cannot issue (at -110 the disagreement needed, 4% / weight + the price, is at or above the 15-point CHECK line: today 26 points NBA, 43 NFL) are judged in the scorecard on their paper suggestions and the move test, not on a pick count | Built (decision 0064) | `engine scorecard` |

| College basketball (CBB) lines: Wagerhouse and Pinnacle on every read and 8-25 minutes before each tip time, ESPN results daily, matched by rotation number; data only, no lane (research 42) | Logging (decision 0067) | `odds/cbb_log.py` |

Commands: `engine playbook --dry-run [--sport NFL|NBA|College]` shows the current lists without sending or writing; `engine playbook-record`.
