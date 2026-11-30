# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked. Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-5-0, +0.86 units at the grade's size (+0.86 staked), closing-line value +2.0% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 43.5 (-110) | Carolina Panthers at Tampa Bay Buccaneers | +0.7% | 44.4 / 43.5 / 46.2 | under the minimum edge | `401873094|total|over` |
| Over 43.5 (-110) | Kansas City Chiefs at Los Angeles Rams | +0.0% | 44.2 / 43.3 / 45.9 | under the minimum edge | `401873096|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| John Metchie III over 10.5 Receiving Yards (Pinnacle +119) | Carolina Panthers at Tampa Bay Buccaneers | +0.7% | typical outcome 15.8 against a line of 10.5; chance over: ours 46%, Pinnacle 43% | under the minimum edge | `prop|00-0037614|receiving_yards|over|10.5|401873094` |
| John Metchie III over 1.5 Receptions (Pinnacle +135) | Carolina Panthers at Tampa Bay Buccaneers | +0.5% | typical outcome 2 against a line of 1.5; chance over: ours 43%, Pinnacle 40% | under the minimum edge | `prop|00-0037614|receptions|over|1.5|401873094` |
| Cade Otton under 24.5 Receiving Yards (Pinnacle -110) | Carolina Panthers at Tampa Bay Buccaneers | -0.7% | typical outcome 18.6 against a line of 24.5; chance over: ours 48%, Pinnacle 50% | under the minimum edge | `prop|00-0038129|receiving_yards|under|24.5|401873094` |
| Jalen Coker over 0.5 Touchdowns (Pinnacle +277) | Carolina Panthers at Tampa Bay Buccaneers | -0.7% | typical outcome 0 against a line of 0.5; chance over: ours 26%, Pinnacle 25% | under the minimum edge | `prop|00-0039491|tds|over|0.5|401873094` |
| Bucky Irving under 3.5 Receptions (Pinnacle -185) | Carolina Panthers at Tampa Bay Buccaneers | -0.7% | typical outcome 2 against a line of 3.5; chance over: ours 36%, Pinnacle 39% | under the minimum edge | `prop|00-0039361|receptions|under|3.5|401873094` |
| Bucky Irving under 16.5 Receiving Yards (Pinnacle -112) | Carolina Panthers at Tampa Bay Buccaneers | -1.0% | typical outcome 11.1 against a line of 16.5; chance over: ours 48%, Pinnacle 50% | under the minimum edge | `prop|00-0039361|receiving_yards|under|16.5|401873094` |
| Emeka Egbuka under 38.5 Receiving Yards (Pinnacle -112) | Carolina Panthers at Tampa Bay Buccaneers | -1.1% | typical outcome 29.9 against a line of 38.5; chance over: ours 48%, Pinnacle 50% | under the minimum edge | `prop|00-0040129|receiving_yards|under|38.5|401873094` |
| Ted Hurst under 1.5 Receptions (Pinnacle +136) | Carolina Panthers at Tampa Bay Buccaneers | -1.1% | typical outcome 2 against a line of 1.5; chance over: ours 59%, Pinnacle 60% | under the minimum edge | `prop|00-0041048|receptions|under|1.5|401873094` |
| Ted Hurst under 23.5 Receiving Yards (Pinnacle -111) | Carolina Panthers at Tampa Bay Buccaneers | -1.2% | typical outcome 19 against a line of 23.5; chance over: ours 49%, Pinnacle 50% | under the minimum edge | `prop|00-0041048|receiving_yards|under|23.5|401873094` |
| Baker Mayfield under 18.5 Pass Completions (Pinnacle +100) | Carolina Panthers at Tampa Bay Buccaneers | -1.3% | typical outcome 17 against a line of 18.5; chance over: ours 51%, Pinnacle 53% | under the minimum edge | `prop|00-0034855|completions|under|18.5|401873094` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers -3 (Carolina Panthers at Tampa Bay Buccaneers) | -125 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
