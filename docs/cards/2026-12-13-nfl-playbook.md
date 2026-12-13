# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-11-0, +0.67 units at the grade's size (+0.36 staked), closing-line value +0.5% win chance; 8 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Los Angeles Chargers +3 (+100) | Los Angeles Chargers at Las Vegas Raiders | B | tracked, not sent | Los Angeles Chargers +3 | Sun 2:05 PM | our handicap Los Angeles Chargers 22.0, Las Vegas Raiders 23.5 (market Los Angeles Chargers 20.6, Las Vegas Raiders 23.4). Blended at the playbook weight, our side number is -2.5 against Wagerhouse's -3; win chance 55.5% against 50.0% needed. |
| Over 40 (-110) | New York Giants at Seattle Seahawks | B | tracked, not sent | Over 40 | Sun 2:25 PM | our handicap New York Giants 18.3, Seattle Seahawks 25.5 (market New York Giants 16.6, Seattle Seahawks 23.6). Blended at the playbook weight, our total number is 41.4 against Wagerhouse's 40; win chance 55.9% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 37.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +5.5% | 40.3 / 37.6 / 45.2 | CHECK held: Kept and rechecked at 10:57 MT. Rudolph has nothing newer on the ESPN feed and Lawrence is not listed. The Steelers' Thursday report has no quarterback; it lists Dowdle (concussion, limited) and two tight ends who did not practice. Nothing says the total is wrong; finding nothing is a hold. | `401873123|total|over` |
| Los Angeles Rams team total over 20.5 (-105) | Los Angeles Rams at San Francisco 49ers | +5.0% | 21.9 / 20.1 / 24.6 | CHECK held: The market knows something the model does not: Ian Rapoport reported Stafford has been playing through a UCL sprain in his throwing elbow, with no Week 14 designation (ESPN feed Dec 13 12:31 UTC, 05:31 MT). The model only knows he is the usual starter, so a lower Rams number than ours fits that news. Rechecked at 10:57 MT: nothing newer on the feed and no inactives posted; hold. | `401873120|team_total|away_over` |
| Over 40 (-110) | New York Giants at Seattle Seahawks | +2.7% | 41.2 / 39.9 / 43.7 | under the minimum edge | `401873121|total|over` |
| Los Angeles Chargers +3 (-110) | Los Angeles Chargers at Las Vegas Raiders | +2.6% | -2.6 / -2.9 / -1.5 | under the minimum edge | `401873118|side|away` |
| Over 51 (-110) | Buffalo Bills at Green Bay Packers | -0.7% | 51.3 / 51.3 / 51.2 | under the minimum edge | `401873122|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Konata Mumpfield under 52.5 Receiving Yards (Pinnacle -113) | Los Angeles Rams at San Francisco 49ers | +2.6% | typical outcome 20.6 against a line of 52.5; chance over: ours 44%, Pinnacle 49% | under the minimum edge | `prop|00-0040590|receiving_yards|under|52.5|401873120` |
| Konata Mumpfield under 3.5 Receptions (Pinnacle -105) | Los Angeles Rams at San Francisco 49ers | +2.5% | typical outcome 2 against a line of 3.5; chance over: ours 46%, Pinnacle 51% | under the minimum edge | `prop|00-0040590|receptions|under|3.5|401873120` |
| Kyren Williams over 6.5 Rush Attempts (Pinnacle +112) | Los Angeles Rams at San Francisco 49ers | +1.9% | typical outcome 9 against a line of 6.5; chance over: ours 49%, Pinnacle 45%; role down (20% share last two games vs 43%) (-16% on the projection) | under the minimum edge | `prop|00-0037840|carries|over|6.5|401873120` |
| Emanuel Wilson over 24.5 Rushing Yards (Pinnacle -115) | New York Giants at Seattle Seahawks | +1.8% | typical outcome 57.3 against a line of 24.5; chance over: ours 55%, Pinnacle 50%; out: Jadarian Price (+8% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|24.5|401873121` |
| Cam Skattebo over 30.5 Rushing Yards (Pinnacle -109) | New York Giants at Seattle Seahawks | +1.6% | typical outcome 52.2 against a line of 30.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0040715|rushing_yards|over|30.5|401873121` |
| Cam Skattebo over 11.5 Rush Attempts (Pinnacle +106) | New York Giants at Seattle Seahawks | +1.4% | typical outcome 14 against a line of 11.5; chance over: ours 50%, Pinnacle 46% | under the minimum edge | `prop|00-0040715|carries|over|11.5|401873121` |
| Josh Jacobs under 15.5 Rush Attempts (Pinnacle -109) | Buffalo Bills at Green Bay Packers | +1.2% | typical outcome 12 against a line of 15.5; chance over: ours 47%, Pinnacle 50%; role down (41% share last two games vs 55%) (-7% on the projection) | under the minimum edge | `prop|00-0035700|carries|under|15.5|401873122` |
| Ashton Jeanty over 25.5 Receiving Yards (Pinnacle -118) | Los Angeles Chargers at Las Vegas Raiders | +1.0% | typical outcome 45.6 against a line of 25.5; chance over: ours 55%, Pinnacle 52% | under the minimum edge | `prop|00-0040122|receiving_yards|over|25.5|401873118` |
| Isaiah Likely over 0.5 Touchdowns (Pinnacle +319) | New York Giants at Seattle Seahawks | +0.9% | typical outcome 0 against a line of 0.5; chance over: ours 25%, Pinnacle 23% | under the minimum edge | `prop|00-0037838|tds|over|0.5|401873121` |
| Michael Pittman Jr. over 1.5 Receptions (Pinnacle +111) | Pittsburgh Steelers at Jacksonville Jaguars | +0.9% | typical outcome 3 against a line of 1.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0036252|receptions|over|1.5|401873123` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Early-week NFL against public ratings | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | ratings home margin +5.0, Wagerhouse home spread -3 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers +3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43 (Los Angeles Chargers at Las Vegas Raiders) | -110 | Wagerhouse 43, Pinnacle 44 |
| Wagerhouse trailing Pinnacle | Over 46.5 (Los Angeles Rams at San Francisco 49ers) | -110 | Wagerhouse 46.5, Pinnacle 47.5 |
| Early-week NFL against public ratings | Los Angeles Rams +6.5 (Los Angeles Rams at San Francisco 49ers) | -110 | ratings home margin +4.4, Wagerhouse home spread -6.5 |
| Early-week NFL against public ratings | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | ratings home margin +8.7, Wagerhouse home spread -7 |
| Wagerhouse trailing Pinnacle | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | New York Giants +9 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -9, Pinnacle -8 (home spread) |
| NFL derivatives (halves, team totals) | Los Angeles Rams team total over 21.5 (Los Angeles Rams at San Francisco 49ers) | +118 | Game away team total: ours 21.9 against Pinnacle 21.5 (+118), +5.9% |
| Early-week NFL against public ratings | Buffalo Bills -2.5 (Buffalo Bills at Green Bay Packers) | -110 | ratings home margin -4.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
| NFL derivatives (halves, team totals) | 1st Half Over 20.5 (Pittsburgh Steelers at Jacksonville Jaguars) | +133 | 1st Half total: ours 19.8 against Pinnacle 20.5 (+133), +4.0% |
