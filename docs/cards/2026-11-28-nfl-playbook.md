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
| Over 35 (-110) | New England Patriots at Los Angeles Chargers | +7.4% | 38.2 / 35.6 / 43.1 | CHECK held: The market knows what the model does not: Justin Herbert (concussion) was ruled out Friday (ESPN feed Nov 27 15:24 MT) and DJ Uiagalelei starts (Mike Garafolo, NFL Network, Nov 27 15:29 MT), and Drake Maye is out with Tommy DeVito starting for New England (Vrabel via Mike Reiss, Nov 23). The model assumes both usual starters; a 35 total prices two backups. | `401873093|total|over` |
| Over 40 (-110) | New York Jets at Miami Dolphins | +4.2% | 41.8 / 40.0 / 45.2 | CHECK held: Malik Willis is on injured reserve (Hafley via Joe Schad, ESPN feed Nov 23 10:19 MT) and Kyle McCord starts for Miami; Geno Smith is active for the Jets. The model assumes the usual Miami starter and a 40 total already prices the backup. No newer Jets or Dolphins quarterback news Saturday morning. | `401873089|total|over` |
| Over 41.5 (-110) | Washington Commanders at Arizona Cardinals | +3.5% | 43.5 / 41.6 / 47.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873092|total|over` |
| Under 41.5 (-110) | Atlanta Falcons at Minnesota Vikings | +2.9% | 40.2 / 41.5 / 37.8 | under the minimum edge | `401873084|total|under` |
| Tennessee Titans +14 (-110) | Tennessee Titans at Jacksonville Jaguars | +2.3% | -12.6 / -13.2 / -10.9 | under the minimum edge | `401873090|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Chris Rodriguez Jr. under 18.5 Rush Attempts (Pinnacle -112) | Tennessee Titans at Jacksonville Jaguars | +4.4% | typical outcome 6 against a line of 18.5; chance over: ours 43%, Pinnacle 50%; out: Parker Washington, Bhayshul Tuten; role down (17% share last two games vs 26%) (+2% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|00-0038611|carries|under|18.5|401873090` |
| Chris Rodriguez Jr. under 76.5 Rushing Yards (Pinnacle -112) | Tennessee Titans at Jacksonville Jaguars | +3.5% | typical outcome 27.5 against a line of 76.5; chance over: ours 44%, Pinnacle 50%; out: Parker Washington, Bhayshul Tuten; role down (17% share last two games vs 26%) (+2% on the projection) | under the minimum edge | `prop|00-0038611|rushing_yards|under|76.5|401873090` |
| Rhamondre Stevenson under 12.5 Rush Attempts (Pinnacle +135) | New England Patriots at Los Angeles Chargers | +2.5% | typical outcome 10 against a line of 12.5; chance over: ours 55%, Pinnacle 60%; out: Drake Maye, A.J. Brown (-1% on the projection) | under the minimum edge | `prop|00-0036875|carries|under|12.5|401873093` |
| Justin Jefferson under 6.5 Receptions (Pinnacle +103) | Atlanta Falcons at Minnesota Vikings | +2.2% | typical outcome 5 against a line of 6.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873084` |
| Jakobi Meyers under 4.5 Receptions (Pinnacle +117) | Tennessee Titans at Jacksonville Jaguars | +2.1% | typical outcome 3 against a line of 4.5; chance over: ours 52%, Pinnacle 56% | under the minimum edge | `prop|00-0034960|receptions|under|4.5|401873090` |
| Tony Pollard under 2.5 Receptions (Pinnacle +149) | Tennessee Titans at Jacksonville Jaguars | +2.1% | typical outcome 2 against a line of 2.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0035261|receptions|under|2.5|401873090` |
| Woody Marks over 8.5 Rush Attempts (Pinnacle -119) | Baltimore Ravens at Houston Texans | +1.8% | typical outcome 14 against a line of 8.5; chance over: ours 56%, Pinnacle 51% | under the minimum edge | `prop|00-0040583|carries|over|8.5|401873085` |
| Chris Rodriguez Jr. under 0.5 Touchdowns (Pinnacle +136) | Tennessee Titans at Jacksonville Jaguars | +1.7% | typical outcome 0 against a line of 0.5; chance over: ours 56%, Pinnacle 60% | under the minimum edge | `prop|00-0038611|tds|under|0.5|401873090` |
| Tory Horton over 3.5 Receiving Yards (Pinnacle -112) | Seattle Seahawks at San Francisco 49ers | +1.5% | typical outcome 13.4 against a line of 3.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0040648|receiving_yards|over|3.5|401873091` |
| Theo Johnson over 6.5 Receiving Yards (Pinnacle -106) | New York Giants at Indianapolis Colts | +1.3% | typical outcome 19.6 against a line of 6.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|00-0039847|receiving_yards|over|6.5|401873088` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| New England Patriots at Los Angeles Chargers | Los Angeles Chargers -2.5: Justin Herbert (concussion) was ruled out for Sunday against the Patriots (ESPN feed, Nov 27 15:24 MT); DJ Uiagalelei starts (Mike Garafolo, NFL Network, ESPN f | NO: priced: Pinnacle moved +4.5 since the news |
| Seattle Seahawks at San Francisco 49ers | San Francisco 49ers -2.5: Kyle Shanahan ruled Brock Purdy (ankle) out for Sunday against Seattle (Jennifer Lee Chan, NBC Sports Bay Area, ESPN feed Nov 27 15:25 MT); Mac Jones starts (ES | NO: priced: Pinnacle moved +3.5 since the news |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Baltimore Ravens +7 (Baltimore Ravens at Houston Texans) | -120 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40 (New York Jets at Miami Dolphins) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Over 49 (Tennessee Titans at Jacksonville Jaguars) | -110 | Wagerhouse 49, Pinnacle 50 |
| Wagerhouse trailing Pinnacle | Over 48 (New Orleans Saints at Cincinnati Bengals) | -110 | Wagerhouse 48, Pinnacle 49 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers pick (New England Patriots at Los Angeles Chargers) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Over 17.5 (New England Patriots at Los Angeles Chargers) | +102 | 1st Half total: ours 18.4 against Pinnacle 17.5 (+102), +4.6% |
| Wagerhouse trailing Pinnacle | New England Patriots -3 (New England Patriots at Los Angeles Chargers) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders -7 (Washington Commanders at Arizona Cardinals) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Seattle Seahawks +3 (Seattle Seahawks at San Francisco 49ers) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Arizona Cardinals +7 (Washington Commanders at Arizona Cardinals) | -120 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Under 38.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 38.5, Pinnacle 37.5 |
