# Research 42: Men's college basketball (CBB): where an edge could come from at Wagerhouse (Dec 14, 2026)

Handoff: `docs/handoffs/2026-12-14-college-basketball.md`. Kylor's research pack: `docs/research/context/cbb-research-pack-2026-12-14.md`.
Scripts: `scripts/research42/`. Logging of live CBB lines: decision 0067 (built Dec 14, 9pm MT; first line reads Dec 15).

**Pinnacle** is the sharpest bookmaker; its last line before tip-off (**the close**) is the best free estimate of each team's true chance.
**Closing-line value (CLV)** is the chance of winning by Pinnacle's close minus the chance the price you took needs. At Wagerhouse's -110
that price needs 52.4%, so a bet must beat the close by about 2.4 points of win chance just to break even.

## The answer

**No CBB bet today, and no CBB model.** Every public angle in your research pack fails against the close on seasons it never saw:
the rating systems, early-season roster turnover, totals at the start of the season and of league play, home court, and the mined
neutral-court spot. That is 8 judged tests and 0 passes, which is what a market with no edge on these angles looks like.

**The one place an edge could live is a stale number at Wagerhouse.** CBB lines move a lot between open and close: about 1.2 points on
sides and about 2 points on totals, more in November and December. If you could still bet the opening number after Pinnacle had moved,
that is worth about 3.5-5% of win chance, above the 2.4% a -110 bet needs. So the real question is whether Wagerhouse is slow to follow
Pinnacle on CBB, especially on totals and low-major games. Your pack never asks it, and history can't answer it: only our own log can.
That log started tonight (decision 0067). The test is written and waiting (`w_test.py`). First verdict in about 1-2 weeks.

| Test | Verdict | The numbers |
|---|---|---|
| E1. Public ratings beat the close | **no** | 0 of 33 systems clear 52.4% beyond luck and hold up in the last three seasons. Best: ESPN BPI 51.5% (50.7-52.3) on 14,744 games |
| E5. Fade 15+ point neutral-site favorites, Nov-Dec | **no** | On 2005-2015, seasons the rule never saw: favorites covered 52.5% (luck 44-61), the opposite way |
| T. Early-season turnover (the pack's only grade-A lead) | **no** | Weeks 1-4, 2015-2026: last season's strength explains +0.01 of what the close missed (luck −0.02 to +0.04) on 9,835 games. Bar: 0.2. 2005-2014: −0.01 |
| E4. Totals miss early in the season | **no** | Last 5 seasons: off by +0.53 points on average, beyond luck in 1 of 5. Needs 1.01 points to pay |
| E4. Totals miss when league play starts | **no** | Last 5 seasons: +0.71 points, beyond luck in 1 of 5. Needs 1.01 |
| V. Home court at neutral sites | **no** | −0.15 points (luck −0.45 to +0.14), 2015-2026, opposite sign to 2005-2014. Needs 0.68 |
| V. Home court at true home games, by tier | **no** | Every tier and era within 0.2 points of zero, none beyond luck. Needs 0.68 |
| W. Wagerhouse slow on CBB, by tier | **too early** | Logging started Dec 14, 9pm MT. Needs 100+ gaps in one tier |

## My point of view

**At Wagerhouse, a CBB edge can only come from Wagerhouse's own number lagging the market, not from out-handicapping it.**

- **Why not a model.** The close is about as sharp in low-major games as in the big conferences: the final margin misses it by 11.2
  points in every tier. Four different public angles add nothing to it. This engine's football and NBA models also added nothing (research 40).
  A CBB model would most likely be the same, so building one before W answers would be the over-engineering the handoff warns about.
- **Why the stale number is worth testing.** The open-to-close move is big: totals move 2 points or more in about half of games. A
  totals point is worth 2.4% of win chance, so a bet at a number 2 points stale is worth about 4-5% before the price, nearly double the
  2.4% hurdle. Sides move less, but a point is worth 3.5% there.
- **Why it might still fail.** In the NFL, college football and the NBA, Wagerhouse moved toward Pinnacle by tip-off on only 17% of
  gaps, but the gaps worth money were few. Fresh gaps averaged +2.1% on the number, −0.4% after the price (research 40). CBB has
  50-150 games a day and less attention per game, so Wagerhouse may lag more. Or it may simply post fewer games, or post them late.
- **Where to look first:** totals, November-December lines, and low-major games. That's where the market moves most. Pinnacle's own
  limits are small there, so its close is a weaker yardstick; W reports each tier separately for that reason.
- **One side note from T.** Early-season openers lean too little on last season: the close moves about a tenth of the way toward last
  season's strength (0.10, luck 0.09-0.11, 2015-2026; it was 0.48 in 2005-2014). The market fixes it before tip-off, so it's not a
  bet. It does say the openers are the soft part of this market, which is the same story as above.

## Questions for you

None today. Nothing here is a money decision yet. If W passes for a tier, I'll ask one yes/no question with an example bet, after the
picks have been tracked at $0.

## Pre-registration (written Dec 14, 9:30pm MT, before any test below was run)

Each test states its data, its one measurement and its pass bar. Held-out means seasons the rule never saw; nothing below is fitted
except where it says so, and anything fitted is fitted on 2004-05 to 2013-14 and judged on 2014-15 to 2025-26. Luck range = two standard
errors. A pass earns more logging or a tracked lane, never money.

Data:
- **PT**: The Prediction Tracker season files, 2003-04 to 2025-26 (`data.nosync/raw/tracker/cbb/`): final scores, `line` (a late
  line; publication time not recorded), `lineopen` (from 2003-04), `neutral` (from 2004-05). Spreads only.
- **CBBD**: CollegeBasketballData free API, `/lines` by season and month, 2013-14 to 2026-27 (`data.nosync/raw/cbbd/`): conferences,
  final scores, a closing spread and total from the providers it carries. About 70 calls of the 959 left this month.
- **AN**: Action Network's public scoreboard, one call per date, Nov 2 to Dec 13, 2026 (`data.nosync/raw/an_cbb/`): opener, consensus
  close and US books, spreads and totals. This season only.
- **Tiers**: power = ACC, Big 12, Big East, Big Ten, SEC (and Pac-12 through 2023-24); mid = A-10, American, Mountain West, WCC, MVC;
  low = every other Division I conference. A game's tier is its lower team's tier.

| # | Hypothesis (source) | Measurement | Pass bar |
|---|---|---|---|
| M | **Market map** (handoff step 2): where are CBB lines least settled? | Open-to-close move (spreads: PT 2003-26 and AN; totals: AN) by tier, month and spread size; the close's miss by tier and month | Descriptive, no pass bar. A segment is "worth watching live" if its average open-to-close move is worth 2.4%+ of win chance: that is the most a stale opener there could pay |
| T | **Early-season roster turnover** (Hickman and Metz 2025, grade A) | Weeks 1-4 of each season: does the close underrate last season's strength? Signal = last season's market rating gap (ratings fitted by least squares on each team's closing lines in the last 30 days of the prior season, home court fitted the same way, zero at neutral sites) minus this game's line. Regress final margin minus the line on the signal. Also: does the open-to-close move go toward the signal? | Slope 0.2+ with its luck range above 0 on 2014-15 to 2025-26, and the same sign on 2004-05 to 2013-14 |
| E4 | **Totals level shifts** (Action Network, VSiN; grade B/C): closing totals miss early in the season and at the start of conference play | CBBD: mean of final total minus closing total in weeks 1-4, and in each conference's first two weeks of league games, per season | Same sign with a luck range excluding zero in 3+ of the last 5 completed seasons (2021-22 to 2025-26), and the average miss worth 2.4%+ of win chance |
| V | **Venue / home court** (VSiN, KenPom; grade B) | PT: final margin minus the line for the listed home team, at neutral sites and at true home games; CBBD: true home games by tier | Same sign in 2004-05 to 2013-14 and 2014-15 to 2025-26, beyond luck in each, and worth 2.4%+ of win chance (about 0.7 points) |
| W | **Wagerhouse slow on the long tail** (the engine's own question) | From `cbb_lines`: each first read where Wagerhouse differs from Pinnacle on a side or total; CLV of Wagerhouse's number against Pinnacle's close, before and after Wagerhouse's price; how long the gap stood; by tier and time of day | CLV after Wagerhouse's price above 0, luck range above 0, on 100+ gaps in one tier. Needs live data: expected about 1-2 weeks of logging |
| E1 | Public rating systems beat the close (pack E1) | Done Dec 14 before this session (handoff note 2) | Failed |
| E5 | Neutral-site 15+ point favorites, Nov-Dec (pack E5) | Done Dec 14 before this session (handoff note 3) | Failed |

Not tested, by design: the pack's other grade-C spots (idle teams, slow-tempo dogs, three-point regression, rematches, veteran mid-majors,
heavy favorites). Each is a trend mined in-sample, E5 already showed the type fails out of sample, and heavy-favorite results are where
point-shaving lives. Count of looks: M is descriptive; T, E4 and V are 1 + 2 + 5 judged cuts; W is one per tier.

## Results in full (run Dec 14, 10pm MT, after the pre-registration commit 55f1ced)

Scripts: `fetch_history.py` (data pulls), `data.py` (loaders), `tests.py` (M, T, E4, V), `over_rate.py` (one extra look),
`w_test.py` (W, on the live log), `e1_precheck.py`, `e5_precheck.py`. Run from the repo root with `python3` (standard library only),
except `w_test.py`, which needs `uv run`.

### Data pulled

- **CBBD:** 67 calls (the shared free pool had 959 left for December; 892 now). 2013-14 to 2026-27: 79,000 games listed, 62,300 played with a closing
  spread and 61,600 with a closing total. Providers change by season: consensus and TeamRankings to 2022-23, ESPN BET 2023-25,
  DraftKings and Bovada since (with openers). Games with a 0-0 score are left out.
- **Action Network:** 42 calls, one per date, Nov 2 to Dec 13, 2026, about 1,900 games. It is thin on past seasons (14 games on
  Dec 1, 2025), so it serves this season only.
- **Team names:** Prediction Tracker names were matched to CBBD conferences through a 58-name alias list. 99.7% of team-games matched.
- Two sanity checks: the Prediction Tracker line misses the final margin by 11.33 points RMS, and CBBD's by 11.22. Closing totals miss
  by about 16.8, which no source in the pack gave.

### M. Market map

Spreads, Prediction Tracker opener to late line ("worth" = win chance a bet at the opener gains if it takes the side the line later
moved to, with the late line as the truth: the most a stale opener could pay):

| Cut | Games | Average move | Moved 2+ points | Worth |
|---|---|---|---|---|
| All, 2003-2026 | 89,788 | 1.18 | 17% | 3.8% |
| November | 14,535 | 1.64 | 26% | 4.9% |
| December | 16,128 | 1.36 | 22% | 4.4% |
| January | 24,141 | 1.06 | 16% | 3.6% |
| February-March | 34,984 | 0.99 | 13% | 3.3% |
| Spread 20+ points | 4,573 | 2.26 | 32% | 6.0% (where point-shaving lives: don't mine it) |
| Power conferences, 2014-2026 | 11,916 | 0.96 | 15% | 3.4% |
| Mid-majors | 9,825 | 1.01 | 15% | 3.4% |
| Low-majors | 38,675 | 1.14 | 18% | 3.7% |

This season and last, with a sportsbook opener (CBBD, DraftKings and Bovada):

| Season | Market | Power | Mid | Low |
|---|---|---|---|---|
| 2025-26 | spread move / worth | 1.24 / 4.3% | 1.09 / 3.7% | 1.11 / 3.9% |
| 2025-26 | total move / worth | 2.07 / 4.9% | 1.88 / 4.4% | 1.92 / 4.5% |
| 2026-27 to date | spread move / worth | 1.38 / 4.8% | 1.21 / 4.2% | 1.31 / 4.6% |
| 2026-27 to date | total move / worth | 1.84 / 4.3% | 1.89 / 4.5% | 2.13 / 5.0% |

- About half of all totals move 2+ points from open to close. Only about a quarter to a third of sides do.
- **How sharp the close is**, as the RMS miss of the final (CBBD 2014-2027):
  - spreads: power 11.19, mid 11.19, low 11.21;
  - totals: 16.51, 16.70, 16.93;
  - by month: November 12.19, December 11.49, January 10.90, February 10.73.

  The close is as good in low-major games as in the big conferences. All of it is noisier early in the season.
- **US books at the close** (Action Network, this season): FanDuel, DraftKings, BetRivers, BetMGM and bet365 are half a point or more
  off the consensus on 22% of quotes in every tier, and 1.5+ points off on 1.5%. At the close, US books mostly agree.

### T. Early-season turnover

Per season, weeks 1-4: the slope of (final margin − line) on (last season's market rating gap − line). It swings between −0.16 and
+0.17 from 2006-07 on, and is beyond luck in a handful of seasons in both directions (+0.42 in 2004-05; +0.17 in 2021-22; −0.16 in
2014-15; −0.09 in 2025-26). Pooled: 2005-2014 −0.005 (luck −0.055 to +0.045) on 4,478 games; 2015-2026 +0.013 (−0.015 to +0.041) on
9,835. **Fail.** The open-to-close move goes toward last season's number by 0.48 (2005-2014) and 0.10 (2015-2026), both beyond luck.
The market has learned to set early openers closer to last season, and what is left is fixed before tip-off.

### E4. Totals level

Final minus closing total, CBBD, per season. Weeks 1-4: beyond luck in 2016-17 (under, −1.32) and 2023-24 (over, +1.36) only.
League play, first two weeks: over beyond luck in 2015-16, 2016-17 and 2025-26 (+1.65, +2.02, +1.95), inside luck elsewhere. Both
**fail** the bar (3 of the last 5 seasons, and 1.01 points). The rest of the season also runs about +0.8 points over on average, but
that's overtime stretching the average, not a lean: against the closing total, overs won 49.3% (2014-2019, 23,667 games) and 50.4%
(2020-2026, 35,676), and the median miss is ±0.5 (`over_rate.py`, a look outside the pre-registration).

### V. Venue

| Cut | 2005-2014 (PT) / 2014-2019 (tier) | 2015-2026 (PT) / 2020-2026 (tier) |
|---|---|---|
| Neutral site, listed home team | +0.23 (−0.15 to +0.61), 3,329 | −0.15 (−0.45 to +0.14), 7,526 |
| True home team | +0.06 (−0.08 to +0.20), 27,064 | +0.08 (−0.02 to +0.18), 50,122 |
| True home, power | +0.07 (−0.25 to +0.39) | +0.17 (−0.14 to +0.47) |
| True home, mid | +0.16 (−0.19 to +0.52) | +0.11 (−0.24 to +0.46) |
| True home, low | −0.05 (−0.24 to +0.14) | +0.05 (−0.10 to +0.21) |

All **fail.** The market prices home court and neutral sites to within about a quarter of a point.

### W. Wagerhouse slow on CBB: how it will be judged

- `w_test.py` reads the live log. For each game, market and side, it finds the first read where Wagerhouse's number is half a point or
  more better than Pinnacle's, and prices it at Pinnacle's last read before tip, no vig, on a normal curve:
  - spreads: SD 11.3;
  - totals: SD 16.8.
- It reports by tier:
  - the gap size and how long it stood;
  - CLV before and after Wagerhouse's price;
  - fresh gaps (Pinnacle just moved) apart from standing ones;
  - how often Wagerhouse matched a half-point Pinnacle move by the next read.
- It was checked on made-up rows (a 1.5-point stale spread prices at +5.3% on the number and +2.9% after −110), not yet on real ones.
- **Limits of the log:**
  - reads are hourly from 7am to 9pm MT, plus one closing read before each tip time, so a gap shorter than an hour can be missed;
  - Wagerhouse's own CBB limits aren't readable;
  - Pinnacle's limit is logged per market, and low limits mean a weaker close.
- Pass (pre-registered): CLV after Wagerhouse's price above 0, luck range above 0, 100+ gaps in a tier. A pass makes a tracked $0 lane
  the next build (decision note, tests, the move test and the scorecard), never money by itself.

### Count the looks

8 judged cuts (T 1, E4 2, V 5), plus E1's 33 systems and E5's 2 eras before this session. At two standard errors, chance alone would put
about 0.2 of the 8 above the bar. None passed. The market map is descriptive and judged nothing. `over_rate.py` is one extra look.

### Not done, on purpose

- **No ratings challenger:** E1 failed, and nothing in M needs a model number to measure moves against.
- **No cbbdata (Torvik) key:** point-in-time ratings were only needed for a ratings model.
- **No daily Prediction Tracker logging:** the systems fail against the close, so timestamps for them buy nothing.
- **No props, first halves, March tournament or news lane:** the pack's own integrity section, and CBB news is thin.
- **The pack's other grade-C spots** (idle teams, tempo mismatches, three-point regression, rematches, veteran mid-majors, heavy
  favorites): each was mined in-sample, and E5 showed that type fails out of sample.
