# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked. Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-4-0, -0.03 units at the grade's size (-0.03 staked), closing-line value +0.9% win chance; 4 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Arizona Cardinals team total over 17.5 (+100) | Washington Commanders at Arizona Cardinals | +7.9% | 19.2 / 17.3 / 22.2 | CHECK held: The market knows what the model does not: Carson Beck (back) is out and Josh Johnson starts (Mike LaFleur via Josh Weinfuss and Darren Urban, ESPN feed Nov 27 10:36 and 10:40 MT). The model assumes the usual starter; a 17.5 team total prices the backup. Nothing newer in the feed Sunday morning. | `401873092|team_total|home_over` |
| Over 36.5 (-110) | New England Patriots at Los Angeles Chargers | +4.6% | 38.8 / 36.4 / 43.1 | CHECK held: The market knows what the model does not: Justin Herbert (concussion) was ruled out Friday (ESPN feed Nov 27 15:24 MT) and DJ Uiagalelei starts (Mike Garafolo, NFL Network, Nov 27 15:29 MT), and Drake Maye is out with Tommy DeVito starting for New England (Vrabel via Mike Reiss, Nov 23). The model assumes both usual starters; a 35 total prices two backups. | `401873093|total|over` |
| Over 38 (-110) | Las Vegas Raiders at Cleveland Browns | +2.6% | 39.7 / 37.8 / 43.1 | under the minimum edge | `401873086|total|over` |
| Over 40.5 (-110) | Seattle Seahawks at San Francisco 49ers | +2.2% | 41.7 / 40.6 / 44.0 | under the minimum edge | `401873091|total|over` |
| Over 43.5 (-110) | Carolina Panthers at Tampa Bay Buccaneers | +1.1% | 44.6 / 43.9 / 45.9 | under the minimum edge | `401873094|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Rhamondre Stevenson under 12.5 Rush Attempts (Pinnacle +112) | New England Patriots at Los Angeles Chargers | +1.9% | typical outcome 10 against a line of 12.5; chance over: ours 51%, Pinnacle 55%; out: Drake Maye, A.J. Brown (-1% on the projection) | under the minimum edge | `prop|00-0036875|carries|under|12.5|401873093` |
| Quinshon Judkins under 15.5 Rush Attempts (Pinnacle +118) | Las Vegas Raiders at Cleveland Browns | +1.8% | typical outcome 13 against a line of 15.5; chance over: ours 52%, Pinnacle 56%; role down (44% share last two games vs 57%) (-6% on the projection) | under the minimum edge | `prop|00-0040784|carries|under|15.5|401873086` |
| Quinshon Judkins over 1.5 Receptions (Pinnacle +118) | Las Vegas Raiders at Cleveland Browns | +1.7% | typical outcome 2 against a line of 1.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0040784|receptions|over|1.5|401873086` |
| Deshaun Watson over 18.5 Pass Completions (Pinnacle +109) | Las Vegas Raiders at Cleveland Browns | +1.6% | typical outcome 22 against a line of 18.5; chance over: ours 49%, Pinnacle 46% | under the minimum edge | `prop|00-0033537|completions|over|18.5|401873086` |
| Bam Knight under 9.5 Rush Attempts (Pinnacle -146) | Washington Commanders at Arizona Cardinals | +1.2% | typical outcome 5 against a line of 9.5; chance over: ours 39%, Pinnacle 43%; role up (39% share last two games vs 31%) (+6% on the projection) | under the minimum edge | `prop|00-0037157|carries|under|9.5|401873092` |
| Brock Bowers over 0.5 Touchdowns (Pinnacle +278) | Las Vegas Raiders at Cleveland Browns | +1.1% | typical outcome 0 against a line of 0.5; chance over: ours 28%, Pinnacle 25% | under the minimum edge | `prop|00-0039338|tds|over|0.5|401873086` |
| Deshaun Watson over 206.5 Passing Yards (Pinnacle -108) | Las Vegas Raiders at Cleveland Browns | +0.9% | typical outcome 252.3 against a line of 206.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0033537|passing_yards|over|206.5|401873086` |
| Ashton Jeanty under 11.5 Rush Attempts (Pinnacle +105) | Las Vegas Raiders at Cleveland Browns | +0.8% | typical outcome 9 against a line of 11.5; chance over: ours 50%, Pinnacle 53%; role down (42% share last two games vs 51%) (-5% on the projection) | under the minimum edge | `prop|00-0040122|carries|under|11.5|401873086` |
| John Metchie III over 10.5 Receiving Yards (Pinnacle +121) | Carolina Panthers at Tampa Bay Buccaneers | +0.8% | typical outcome 15.8 against a line of 10.5; chance over: ours 46%, Pinnacle 43% | under the minimum edge | `prop|00-0037614|receiving_yards|over|10.5|401873094` |
| Mack Hollins over 31.5 Receiving Yards (Pinnacle +102) | New England Patriots at Los Angeles Chargers | +0.8% | typical outcome 45.5 against a line of 31.5; chance over: ours 50%, Pinnacle 47% | under the minimum edge | `prop|00-0033555|receiving_yards|over|31.5|401873093` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| New England Patriots at Los Angeles Chargers | Los Angeles Chargers -2.5: Justin Herbert (concussion) was ruled out for Sunday against the Patriots (ESPN feed, Nov 27 15:24 MT); DJ Uiagalelei starts (Mike Garafolo, NFL Network, ESPN f | NO: priced: Pinnacle moved +4.5 since the news |
| Seattle Seahawks at San Francisco 49ers | San Francisco 49ers -2.5: Kyle Shanahan ruled Brock Purdy (ankle) out for Sunday against Seattle (Jennifer Lee Chan, NBC Sports Bay Area, ESPN feed Nov 27 15:25 MT); Mac Jones starts (ES | NO: priced: Pinnacle moved +3.5 since the news |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Los Angeles Chargers pick (New England Patriots at Los Angeles Chargers) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Over 17.5 (New England Patriots at Los Angeles Chargers) | +102 | 1st Half total: ours 18.4 against Pinnacle 17.5 (+102), +4.6% |
| Wagerhouse trailing Pinnacle | New England Patriots -3 (New England Patriots at Los Angeles Chargers) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders -7 (Washington Commanders at Arizona Cardinals) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Seattle Seahawks +3 (Seattle Seahawks at San Francisco 49ers) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Arizona Cardinals +7 (Washington Commanders at Arizona Cardinals) | -120 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| NFL derivatives (halves, team totals) | Arizona Cardinals team total over 16.5 (Washington Commanders at Arizona Cardinals) | -129 | Game home team total: ours 19.3 against Pinnacle 16.5 (-129), +6.0% |
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Under 38.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 38.5, Pinnacle 37.5 |
