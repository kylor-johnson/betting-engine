# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 15-14-1, +0.12 units at the grade's size (+0.36 staked), closing-line value +0.5% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 37.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +4.9% | 40.1 / 37.4 / 45.2 | CHECK held: Kept and rechecked at 13:04 MT (Monday night game). Rudolph has nothing newer on the ESPN feed and Lawrence is not listed. The Steelers' Thursday report has no quarterback; it lists Dowdle (concussion, limited) and two tight ends who did not practice. Nothing says the total is wrong; finding nothing is a hold. | `401873123|total|over` |
| Green Bay Packers +2.5 (+100) | Buffalo Bills at Green Bay Packers | -0.5% | 2.6 / 2.8 / 1.9 | under the minimum edge | `401873122|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Josh Jacobs under 15.5 Rush Attempts (Pinnacle -109) | Buffalo Bills at Green Bay Packers | +1.2% | typical outcome 12 against a line of 15.5; chance over: ours 47%, Pinnacle 50%; role down (41% share last two games vs 55%) (-7% on the projection) | under the minimum edge | `prop|00-0035700|carries|under|15.5|401873122` |
| Kaleb Johnson over 6.5 Rushing Yards (Pinnacle -103) | Buffalo Bills at Green Bay Packers | +1.0% | typical outcome 17.9 against a line of 6.5; chance over: ours 52%, Pinnacle 48%; role up (38% share last two games vs 31%) (+5% on the projection) | under the minimum edge | `prop|00-0040142|rushing_yards|over|6.5|401873122` |
| Michael Pittman Jr. over 1.5 Receptions (Pinnacle +111) | Pittsburgh Steelers at Jacksonville Jaguars | +0.9% | typical outcome 3 against a line of 1.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0036252|receptions|over|1.5|401873123` |
| Josh Cameron under 35.5 Receiving Yards (Pinnacle -103) | Pittsburgh Steelers at Jacksonville Jaguars | +0.5% | typical outcome 19.2 against a line of 35.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|00-0041100|receiving_yards|under|35.5|401873123` |
| James Cook under 20.5 Rush Attempts (Pinnacle -108) | Buffalo Bills at Green Bay Packers | +0.4% | typical outcome 18 against a line of 20.5; chance over: ours 48%, Pinnacle 50% | under the minimum edge | `prop|00-0037248|carries|under|20.5|401873122` |
| Josh Jacobs under 54.5 Rushing Yards (Pinnacle -116) | Buffalo Bills at Green Bay Packers | +0.3% | typical outcome 37.8 against a line of 54.5; chance over: ours 46%, Pinnacle 49%; role down (41% share last two games vs 55%) (-7% on the projection) | under the minimum edge | `prop|00-0035700|rushing_yards|under|54.5|401873122` |
| Matthew Golden under 5.5 Receptions (Pinnacle -124) | Buffalo Bills at Green Bay Packers | +0.2% | typical outcome 4 against a line of 5.5; chance over: ours 44%, Pinnacle 47% | under the minimum edge | `prop|00-0040667|receptions|under|5.5|401873122` |
| Josh Allen under 6.5 Rush Attempts (Pinnacle +109) | Buffalo Bills at Green Bay Packers | +0.2% | typical outcome 5 against a line of 6.5; chance over: ours 52%, Pinnacle 54% | under the minimum edge | `prop|00-0034857|carries|under|6.5|401873122` |
| Josh Jacobs under 0.5 Touchdowns (Pinnacle +110) | Buffalo Bills at Green Bay Packers | -0.1% | typical outcome 0 against a line of 0.5; chance over: ours 52%, Pinnacle 55% | under the minimum edge | `prop|00-0035700|tds|under|0.5|401873122` |
| Josh Jacobs under 19.5 Receiving Yards (Pinnacle -122) | Buffalo Bills at Green Bay Packers | -0.2% | typical outcome 10.9 against a line of 19.5; chance over: ours 45%, Pinnacle 48% | under the minimum edge | `prop|00-0035700|receiving_yards|under|19.5|401873122` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Early-week NFL against public ratings | Buffalo Bills -2.5 (Buffalo Bills at Green Bay Packers) | -110 | ratings home margin -4.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
| NFL derivatives (halves, team totals) | 1st Half Over 20.5 (Pittsburgh Steelers at Jacksonville Jaguars) | +133 | 1st Half total: ours 19.8 against Pinnacle 20.5 (+133), +4.0% |
