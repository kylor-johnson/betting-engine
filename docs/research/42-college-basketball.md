# Research 42: Men's college basketball (CBB): where an edge could come from at Wagerhouse (Dec 14, 2026)

Handoff: `docs/handoffs/2026-12-14-college-basketball.md`. Kylor's research pack: `docs/research/context/cbb-research-pack-2026-12-14.md`.
Scripts: `scripts/research42/`. Logging of live CBB lines: decision 0067 (built Dec 14, 9pm MT; first line reads Dec 15).

**Pinnacle** is the sharpest bookmaker; its last line before tip-off (**the close**) is the best free estimate of each team's true chance.
**Closing-line value (CLV)** is the chance of winning by Pinnacle's close minus the chance the price you took needs. At Wagerhouse's -110
that price needs 52.4%, so a bet must beat the close by about 2.4 points of win chance just to break even.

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
