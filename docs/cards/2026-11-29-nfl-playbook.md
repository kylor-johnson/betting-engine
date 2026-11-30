# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked. Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-5-0, +0.86 units at the grade's size (+0.86 staked), closing-line value +2.0% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 37 (-110) | Las Vegas Raiders at Cleveland Browns | +5.1% | 39.4 / 37.0 / 44.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873086|total|over` |
| Over 43.5 (-110) | Carolina Panthers at Tampa Bay Buccaneers | +1.4% | 44.7 / 43.9 / 46.2 | under the minimum edge | `401873094|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Deshaun Watson over 18.5 Pass Completions (Pinnacle +120) | Las Vegas Raiders at Cleveland Browns | +2.1% | typical outcome 22 against a line of 18.5; chance over: ours 48%, Pinnacle 43% | under the minimum edge | `prop|00-0033537|completions|over|18.5|401873086` |
| Dylan Sampson over 0.5 Touchdowns (Pinnacle +458) | Las Vegas Raiders at Cleveland Browns | +1.6% | typical outcome 0 against a line of 0.5; chance over: ours 20%, Pinnacle 17% | under the minimum edge | `prop|00-0040162|tds|over|0.5|401873086` |
| Quinshon Judkins under 15.5 Rush Attempts (Pinnacle +114) | Las Vegas Raiders at Cleveland Browns | +1.5% | typical outcome 13 against a line of 15.5; chance over: ours 52%, Pinnacle 55%; role down (44% share last two games vs 57%) (-6% on the projection) | under the minimum edge | `prop|00-0040784|carries|under|15.5|401873086` |
| Tre Tucker over 0.5 Touchdowns (Pinnacle +513) | Las Vegas Raiders at Cleveland Browns | +1.5% | typical outcome 0 against a line of 0.5; chance over: ours 18%, Pinnacle 16% | under the minimum edge | `prop|00-0038563|tds|over|0.5|401873086` |
| Quinshon Judkins over 1.5 Receptions (Pinnacle +113) | Las Vegas Raiders at Cleveland Browns | +1.5% | typical outcome 2 against a line of 1.5; chance over: ours 48%, Pinnacle 45% | under the minimum edge | `prop|00-0040784|receptions|over|1.5|401873086` |
| Deshaun Watson over 203.5 Passing Yards (Pinnacle -110) | Las Vegas Raiders at Cleveland Browns | +0.9% | typical outcome 252.3 against a line of 203.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0033537|passing_yards|over|203.5|401873086` |
| Ashton Jeanty under 11.5 Rush Attempts (Pinnacle +105) | Las Vegas Raiders at Cleveland Browns | +0.8% | typical outcome 9 against a line of 11.5; chance over: ours 50%, Pinnacle 53%; role down (42% share last two games vs 51%) (-5% on the projection) | under the minimum edge | `prop|00-0040122|carries|under|11.5|401873086` |
| John Metchie III over 10.5 Receiving Yards (Pinnacle +121) | Carolina Panthers at Tampa Bay Buccaneers | +0.7% | typical outcome 15.7 against a line of 10.5; chance over: ours 46%, Pinnacle 43% | under the minimum edge | `prop|00-0037614|receiving_yards|over|10.5|401873094` |
| John Metchie III over 1.5 Receptions (Pinnacle +135) | Carolina Panthers at Tampa Bay Buccaneers | +0.5% | typical outcome 2 against a line of 1.5; chance over: ours 43%, Pinnacle 40% | under the minimum edge | `prop|00-0037614|receptions|over|1.5|401873094` |
| Mike Washington over 0.5 Touchdowns (Pinnacle +564) | Las Vegas Raiders at Cleveland Browns | +0.4% | typical outcome 0 against a line of 0.5; chance over: ours 15%, Pinnacle 14% | under the minimum edge | `prop|00-0040878|tds|over|0.5|401873086` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Under 38.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 38.5, Pinnacle 37.5 |
| NFL derivatives (halves, team totals) | 1st Half Over 18.5 (Las Vegas Raiders at Cleveland Browns) | -101 | 1st Half total: ours 19.4 against Pinnacle 18.5 (-101), +4.0% |
