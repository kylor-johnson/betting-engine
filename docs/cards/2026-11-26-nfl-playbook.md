# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked. Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-2-0, +0.51 units at the grade's size (+0.51 staked), closing-line value -0.1% win chance; 5 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Under 42.5 (-110) | Atlanta Falcons at Minnesota Vikings | B | $25 | Under 41.5 | Sun 11:00 AM | our handicap Atlanta Falcons 17.2, Minnesota Vikings 21.3 (market Atlanta Falcons 17.2, Minnesota Vikings 24.2). Blended at the playbook weight, our total number is 40.4 against Wagerhouse's 42.5; win chance 56.5% against 52.4% needed. |
| Tennessee Titans +15 (-110) | Tennessee Titans at Jacksonville Jaguars | B | $25 | Tennessee Titans +14.5 | Sun 11:00 AM | our handicap Tennessee Titans 20.1, Jacksonville Jaguars 31.0 (market Tennessee Titans 16.5, Jacksonville Jaguars 31.0). Blended at the playbook weight, our side number is -13.6 against Wagerhouse's -15; win chance 56.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 35.5 (-110) | New England Patriots at Los Angeles Chargers | +8.6% | 39.0 / 35.4 / 45.8 | CHECK held: Drake Maye is out and Tommy DeVito starts (Vrabel via Mike Reiss, ESPN feed Nov 23 18:15 MT), and Justin Herbert (concussion) did not practice Wednesday and is still Questionable (Noah Furtado, The Athletic, ESPN feed Nov 25 13:27 MT). The model assumes both usual starters; a 35.5 total prices a backup and a doubtful Herbert. Rechecked 13:34 MT: Herbert again did not practice Thursday (Furtado, ESPN feed Nov 26 11:59 MT) and the Chargers signed Jake Browning (ESPN feed Nov 26 11:51 MT), which points the same way the market already has. | `401873093|total|over` |
| Over 40 (-110) | New York Jets at Miami Dolphins | +3.9% | 41.6 / 39.9 / 44.7 | CHECK held: Malik Willis is on injured reserve with a groin/core injury (Hafley Monday, via Joe Schad, ESPN feed Nov 23 10:19 MT) and Kyle McCord starts for Miami; the model assumes the usual starter, and a 40 total already prices the backup. No newer Jets or Dolphins news found this morning. | `401873089|total|over` |
| Arizona Cardinals +7 (-120) | Washington Commanders at Arizona Cardinals | +3.3% | 5.6 / 6.6 / 2.7 | CHECK held: Same game as the total row: Josh Johnson is preparing to start with Beck (back) out of practice and Minshew on injured reserve (ESPN feed Nov 25). The model assumes the usual starter; Washington at 7.5 on the road already prices a backup. Rechecked 13:34 MT: Beck was a non-participant again Thursday (Darren Urban, ESPN feed Nov 26 13:11 MT), so the backup the market prices is still the likely starter. | `401873092|side|home` |
| Over 37 (-110) | Denver Broncos at Pittsburgh Steelers | +3.1% | 38.8 / 36.7 / 42.9 | CHECK held: Same game as the side row: Rudolph replaces the waived Rodgers (ESPN feed Nov 25). The model assumes Rodgers; a 36.5 to 37 total prices the backup. Nothing found that the market has wrong. | `401873083|total|over` |
| Under 41.5 (-110) | Atlanta Falcons at Minnesota Vikings | +2.9% | 40.2 / 41.5 / 37.8 | under the minimum edge | `401873084|total|under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Michael Pittman Jr. over 1.5 Receptions (Pinnacle +113) | Denver Broncos at Pittsburgh Steelers | +2.8% | typical outcome 3 against a line of 1.5; chance over: ours 50%, Pinnacle 44% | under the minimum edge | `prop|00-0036252|receptions|over|1.5|401873083` |
| Tory Horton over 3.5 Receiving Yards (Pinnacle -114) | Seattle Seahawks at San Francisco 49ers | +1.2% | typical outcome 13.6 against a line of 3.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0040648|receiving_yards|over|3.5|401873091` |
| Jaylen Warren under 14.5 Rush Attempts (Pinnacle +101) | Denver Broncos at Pittsburgh Steelers | +1.0% | typical outcome 11 against a line of 14.5; chance over: ours 49%, Pinnacle 53%; role down (38% share last two games vs 56%) (-9% on the projection) | under the minimum edge | `prop|00-0037228|carries|under|14.5|401873083` |
| Jack Bech over 1.5 Receptions (Pinnacle +111) | Las Vegas Raiders at Cleveland Browns | +1.0% | typical outcome 2 against a line of 1.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0040729|receptions|over|1.5|401873086` |
| Theo Johnson over 6.5 Receiving Yards (Pinnacle -108) | New York Giants at Indianapolis Colts | +1.0% | typical outcome 19.4 against a line of 6.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|00-0039847|receiving_yards|over|6.5|401873088` |
| Michael Pittman Jr. over 10.5 Receiving Yards (Pinnacle -112) | Denver Broncos at Pittsburgh Steelers | +0.9% | typical outcome 26.3 against a line of 10.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0036252|receiving_yards|over|10.5|401873083` |
| Justin Jefferson under 85.5 Receiving Yards (Pinnacle -114) | Atlanta Falcons at Minnesota Vikings | +0.9% | typical outcome 52.3 against a line of 85.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|85.5|401873084` |
| Quinshon Judkins over 1.5 Receptions (Pinnacle +116) | Las Vegas Raiders at Cleveland Browns | +0.8% | typical outcome 2 against a line of 1.5; chance over: ours 47%, Pinnacle 43% | under the minimum edge | `prop|00-0040784|receptions|over|1.5|401873086` |
| Jonah Coleman under 18.5 Rush Attempts (Pinnacle +100) | Denver Broncos at Pittsburgh Steelers | +0.8% | typical outcome 15 against a line of 18.5; chance over: ours 49%, Pinnacle 53%; out: J.K. Dobbins; role up (67% share last two games vs 45%) (+17% on the projection) | under the minimum edge | `prop|00-0041496|carries|under|18.5|401873083` |
| Justin Jefferson under 6.5 Receptions (Pinnacle -118) | Atlanta Falcons at Minnesota Vikings | +0.7% | typical outcome 5 against a line of 6.5; chance over: ours 45%, Pinnacle 49% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873084` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Denver Broncos at Pittsburgh Steelers | Pittsburgh Steelers -2.5: Mason Rudolph will start Friday against Denver in place of Aaron Rodgers (Tom Pelissero, Rotoworld relay via ESPN feed, Nov 24 21:25 MT); Rodgers was not at the | yes: partly priced: Pinnacle moved +2 of the +2.5 expected, -0.5 points still applied |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Pittsburgh Steelers +3 (Denver Broncos at Pittsburgh Steelers) | -120 | Wagerhouse +3, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 37 (Denver Broncos at Pittsburgh Steelers) | -110 | Wagerhouse 37, Pinnacle 36 |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at Pittsburgh Steelers) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Baltimore Ravens +7 (Baltimore Ravens at Houston Texans) | -120 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40 (New York Jets at Miami Dolphins) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Over 49 (Tennessee Titans at Jacksonville Jaguars) | -110 | Wagerhouse 49, Pinnacle 50 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers pick (New England Patriots at Los Angeles Chargers) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Over 17.5 (New England Patriots at Los Angeles Chargers) | +102 | 1st Half total: ours 18.4 against Pinnacle 17.5 (+102), +4.6% |
| Wagerhouse trailing Pinnacle | Washington Commanders -7 (Washington Commanders at Arizona Cardinals) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Seattle Seahawks +3 (Seattle Seahawks at San Francisco 49ers) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Arizona Cardinals +7 (Washington Commanders at Arizona Cardinals) | -120 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
