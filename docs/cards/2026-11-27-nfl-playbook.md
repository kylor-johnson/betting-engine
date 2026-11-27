# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked. Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-4-0, -0.03 units at the grade's size (-0.03 staked), closing-line value +0.9% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Under 42.5 (-110) | Atlanta Falcons at Minnesota Vikings | B | $25 | Under 41.5 | Sun 11:00 AM | our handicap Atlanta Falcons 17.2, Minnesota Vikings 21.3 (market Atlanta Falcons 17.2, Minnesota Vikings 24.2). Blended at the playbook weight, our total number is 40.4 against Wagerhouse's 42.5; win chance 56.5% against 52.4% needed. |
| Tennessee Titans +15 (-110) | Tennessee Titans at Jacksonville Jaguars | B | $25 | Tennessee Titans +14.5 | Sun 11:00 AM | our handicap Tennessee Titans 20.1, Jacksonville Jaguars 31.0 (market Tennessee Titans 16.5, Jacksonville Jaguars 31.0). Blended at the playbook weight, our side number is -13.6 against Wagerhouse's -15; win chance 56.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 35.5 (-110) | New England Patriots at Los Angeles Chargers | +8.7% | 39.1 / 35.4 / 45.8 | CHECK held: Drake Maye is out and Tommy DeVito starts (Vrabel via Mike Reiss, ESPN feed Nov 23 18:15 MT); Justin Herbert (concussion) did not practice Wednesday or Thursday and is Questionable (ESPN feed Nov 26 14:00 MT), and the Chargers signed Jake Browning Thursday (ESPN feed Nov 26 11:51 MT). Friday 09:12 MT: no newer Herbert note in the feed and a web search found no Friday report. The model assumes both usual starters; a 35.5 total prices a backup for New England and a doubtful Herbert, so nothing says the market is wrong. | `401873093|total|over` |
| Pittsburgh Steelers team total over 16.5 (-105) | Denver Broncos at Pittsburgh Steelers | +6.4% | 18.2 / 16.2 / 21.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873083|team_total|home_over` |
| Over 40 (-110) | New York Jets at Miami Dolphins | +4.2% | 41.8 / 40.1 / 45.1 | CHECK held: Malik Willis is on injured reserve (groin/core; Hafley via Joe Schad, ESPN feed Nov 23 10:19 MT) and Kyle McCord starts for Miami; Geno Smith is active for the Jets with no note. The model assumes the usual Miami starter and a 40 total already prices the backup. No newer Jets or Dolphins quarterback news in the feed Friday morning. | `401873089|total|over` |
| Arizona Cardinals +7 (-120) | Washington Commanders at Arizona Cardinals | +3.3% | 5.6 / 6.6 / 2.7 | CHECK held: Carson Beck (back) was a non-participant Wednesday and Thursday (Darren Urban, ESPN feed Nov 26 13:11 MT), Josh Johnson is preparing to start (LaFleur, ESPN feed Nov 25 12:27 MT) and Minshew is on injured reserve. The model assumes the usual starter; Washington laying 7 on the road already prices a backup. No Friday report yet in the feed or a web search. | `401873092|side|home` |
| Over 39.5 (-110) | Las Vegas Raiders at Cleveland Browns | +3.2% | 40.8 / 39.4 / 43.6 | CHECK held: New CHECK row this morning. Deshaun Watson and Fernando Mendoza are both listed Active in the ESPN feed with no injury note (Watson's last entry Nov 15, Mendoza's Nov 22), and a web search found no dated Browns or Raiders injury report for this week yet. The model sits about four points above a total that has been 40 to 40.5 since it opened, and I found nothing saying the market is wrong. Open-Meteo has 5 mph wind, so weather is not a factor. | `401873086|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Michael Pittman Jr. over 1.5 Receptions (Pinnacle +106) | Denver Broncos at Pittsburgh Steelers | +2.9% | typical outcome 3 against a line of 1.5; chance over: ours 51%, Pinnacle 46% | under the minimum edge | `prop|00-0036252|receptions|over|1.5|401873083` |
| Jonah Coleman under 19.5 Rush Attempts (Pinnacle -116) | Denver Broncos at Pittsburgh Steelers | +1.3% | typical outcome 15 against a line of 19.5; chance over: ours 45%, Pinnacle 49%; out: J.K. Dobbins; role up (67% share last two games vs 45%) (+17% on the projection) | under the minimum edge | `prop|00-0041496|carries|under|19.5|401873083` |
| Jaylen Warren under 14.5 Rush Attempts (Pinnacle -101) | Denver Broncos at Pittsburgh Steelers | +1.2% | typical outcome 11 against a line of 14.5; chance over: ours 49%, Pinnacle 52%; role down (38% share last two games vs 56%) (-9% on the projection) | under the minimum edge | `prop|00-0037228|carries|under|14.5|401873083` |
| Tory Horton over 3.5 Receiving Yards (Pinnacle -114) | Seattle Seahawks at San Francisco 49ers | +1.2% | typical outcome 13.6 against a line of 3.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0040648|receiving_yards|over|3.5|401873091` |
| Michael Pittman Jr. over 10.5 Receiving Yards (Pinnacle -121) | Denver Broncos at Pittsburgh Steelers | +1.0% | typical outcome 26.4 against a line of 10.5; chance over: ours 56%, Pinnacle 52% | under the minimum edge | `prop|00-0036252|receiving_yards|over|10.5|401873083` |
| Theo Johnson over 6.5 Receiving Yards (Pinnacle -108) | New York Giants at Indianapolis Colts | +0.9% | typical outcome 19.4 against a line of 6.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|00-0039847|receiving_yards|over|6.5|401873088` |
| Justin Jefferson under 85.5 Receiving Yards (Pinnacle -114) | Atlanta Falcons at Minnesota Vikings | +0.9% | typical outcome 52.3 against a line of 85.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|85.5|401873084` |
| Quinshon Judkins over 1.5 Receptions (Pinnacle +116) | Las Vegas Raiders at Cleveland Browns | +0.8% | typical outcome 2 against a line of 1.5; chance over: ours 47%, Pinnacle 43% | under the minimum edge | `prop|00-0040784|receptions|over|1.5|401873086` |
| Jack Bech over 1.5 Receptions (Pinnacle +105) | Las Vegas Raiders at Cleveland Browns | +0.7% | typical outcome 2 against a line of 1.5; chance over: ours 50%, Pinnacle 46% | under the minimum edge | `prop|00-0040729|receptions|over|1.5|401873086` |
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
| NFL derivatives (halves, team totals) | Pittsburgh Steelers team total over 16.5 (Denver Broncos at Pittsburgh Steelers) | -103 | Game home team total: ours 18.4 against Pinnacle 16.5 (-103), +7.8% |
| Wagerhouse trailing Pinnacle | Baltimore Ravens +7 (Baltimore Ravens at Houston Texans) | -120 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40 (New York Jets at Miami Dolphins) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Over 49 (Tennessee Titans at Jacksonville Jaguars) | -110 | Wagerhouse 49, Pinnacle 50 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers pick (New England Patriots at Los Angeles Chargers) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Over 17.5 (New England Patriots at Los Angeles Chargers) | +102 | 1st Half total: ours 18.4 against Pinnacle 17.5 (+102), +4.6% |
| Wagerhouse trailing Pinnacle | Washington Commanders -7 (Washington Commanders at Arizona Cardinals) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Seattle Seahawks +3 (Seattle Seahawks at San Francisco 49ers) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Arizona Cardinals +7 (Washington Commanders at Arizona Cardinals) | -120 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
