# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked. Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-4-0, -0.03 units at the grade's size (-0.03 staked), closing-line value +0.9% win chance; 4 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Under 42.5 (-110) | Atlanta Falcons at Minnesota Vikings | B | $25 | Under 41.5 | Sun 11:00 AM | our handicap Atlanta Falcons 17.2, Minnesota Vikings 21.3 (market Atlanta Falcons 17.2, Minnesota Vikings 24.2). Blended at the playbook weight, our total number is 40.4 against Wagerhouse's 42.5; win chance 56.5% against 52.4% needed. |
| Tennessee Titans +15 (-110) | Tennessee Titans at Jacksonville Jaguars | B | $25 | Tennessee Titans +14.5 | Sun 11:00 AM | our handicap Tennessee Titans 20.1, Jacksonville Jaguars 31.0 (market Tennessee Titans 16.5, Jacksonville Jaguars 31.0). Blended at the playbook weight, our side number is -13.6 against Wagerhouse's -15; win chance 56.4% against 52.4% needed. |
| Indianapolis Colts team total over 17.5 (-115) | New York Giants at Indianapolis Colts | B | $25 | Indianapolis Colts team total over 18.5 | Sun 11:00 AM | our handicap New York Giants 22.9, Indianapolis Colts 21.9 (market New York Giants 23.1, Indianapolis Colts 18.7). Blended at the playbook weight, our team total number is 19.7 against Wagerhouse's 17.5; win chance 59.6% against 53.5% needed. |
| Cincinnati Bengals team total under 30 (+100) | New Orleans Saints at Cincinnati Bengals | B | $25 | Cincinnati Bengals team total under 30 | Sun 11:00 AM | our handicap New Orleans Saints 20.0, Cincinnati Bengals 29.0 (market New Orleans Saints 20.1, Cincinnati Bengals 28.0). Blended at the playbook weight, our team total number is 29.3 against Wagerhouse's 30; win chance 53.1% against 50.0% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Arizona Cardinals team total over 17.5 (+100) | Washington Commanders at Arizona Cardinals | +8.4% | 19.5 / 17.6 / 22.2 | CHECK held: The market knows what the model does not: Carson Beck (back) is out and Josh Johnson starts (Mike LaFleur via Josh Weinfuss and Darren Urban, ESPN feed Nov 27 10:36 and 10:40 MT). The model assumes the usual starter; a 17.5 team total prices the backup. Nothing newer in the feed Sunday morning. | `401873092|team_total|home_over` |
| Miami Dolphins team total over 16.5 (-110) | New York Jets at Miami Dolphins | +7.0% | 18.6 / 15.0 / 23.9 | CHECK held: The market knows what the model does not: Malik Willis is on injured reserve (Hafley via Joe Schad, ESPN feed Nov 23 10:19 MT) and the backup starts for Miami. The model's 23.9 assumes the usual starter; the spread has moved from DraftKings' Miami +3.5 opener to +6 at Pinnacle and Wagerhouse. No newer Jets or Dolphins quarterback news in the feed Sunday morning, so nothing says the market is wrong. | `401873089|team_total|home_over` |
| Over 36.5 (-110) | New England Patriots at Los Angeles Chargers | +4.6% | 38.8 / 36.4 / 43.1 | CHECK held: The market knows what the model does not: Justin Herbert (concussion) was ruled out Friday (ESPN feed Nov 27 15:24 MT) and DJ Uiagalelei starts (Mike Garafolo, NFL Network, Nov 27 15:29 MT), and Drake Maye is out with Tommy DeVito starting for New England (Vrabel via Mike Reiss, Nov 23). The model assumes both usual starters; a 35 total prices two backups. | `401873093|total|over` |
| Over 38 (-110) | Las Vegas Raiders at Cleveland Browns | +2.8% | 39.7 / 37.9 / 43.1 | under the minimum edge | `401873086|total|over` |
| Indianapolis Colts team total over 18.5 (-115) | New York Giants at Indianapolis Colts | +2.3% | 19.8 / 18.4 / 21.9 | under the minimum edge | `401873088|team_total|home_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Chris Rodriguez Jr. under 18.5 Rush Attempts (Pinnacle -112) | Tennessee Titans at Jacksonville Jaguars | +4.8% | typical outcome 6 against a line of 18.5; chance over: ours 42%, Pinnacle 50%; out: Bhayshul Tuten, Parker Washington; role down (17% share last two games vs 26%) (+2% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|00-0038611|carries|under|18.5|401873090` |
| Chris Rodriguez Jr. under 76.5 Rushing Yards (Pinnacle -110) | Tennessee Titans at Jacksonville Jaguars | +4.0% | typical outcome 27 against a line of 76.5; chance over: ours 44%, Pinnacle 50%; out: Bhayshul Tuten, Parker Washington; role down (17% share last two games vs 26%) (+2% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|00-0038611|rushing_yards|under|76.5|401873090` |
| Justin Jefferson under 6.5 Receptions (Pinnacle +119) | Atlanta Falcons at Minnesota Vikings | +3.2% | typical outcome 5 against a line of 6.5; chance over: ours 51%, Pinnacle 56% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873084` |
| Tony Pollard under 2.5 Receptions (Pinnacle +151) | Tennessee Titans at Jacksonville Jaguars | +2.5% | typical outcome 2 against a line of 2.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0035261|receptions|under|2.5|401873090` |
| Woody Marks over 8.5 Rush Attempts (Pinnacle -117) | Baltimore Ravens at Houston Texans | +2.3% | typical outcome 14 against a line of 8.5; chance over: ours 56%, Pinnacle 52% | under the minimum edge | `prop|00-0040583|carries|over|8.5|401873085` |
| Justin Jefferson under 88.5 Receiving Yards (Pinnacle -109) | Atlanta Falcons at Minnesota Vikings | +1.9% | typical outcome 53.2 against a line of 88.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|88.5|401873084` |
| Deshaun Watson over 18.5 Pass Completions (Pinnacle +115) | Las Vegas Raiders at Cleveland Browns | +1.9% | typical outcome 22 against a line of 18.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0033537|completions|over|18.5|401873086` |
| Chris Rodriguez Jr. under 0.5 Touchdowns (Pinnacle +139) | Tennessee Titans at Jacksonville Jaguars | +1.9% | typical outcome 0 against a line of 0.5; chance over: ours 56%, Pinnacle 60% | under the minimum edge | `prop|00-0038611|tds|under|0.5|401873090` |
| Rhamondre Stevenson under 12.5 Rush Attempts (Pinnacle +111) | New England Patriots at Los Angeles Chargers | +1.9% | typical outcome 10 against a line of 12.5; chance over: ours 51%, Pinnacle 55%; out: A.J. Brown, Drake Maye (-1% on the projection) | under the minimum edge | `prop|00-0036875|carries|under|12.5|401873093` |
| Quinshon Judkins under 15.5 Rush Attempts (Pinnacle +118) | Las Vegas Raiders at Cleveland Browns | +1.8% | typical outcome 13 against a line of 15.5; chance over: ours 52%, Pinnacle 56%; role down (44% share last two games vs 57%) (-6% on the projection) | under the minimum edge | `prop|00-0040784|carries|under|15.5|401873086` |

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
| Wagerhouse trailing Pinnacle | Cincinnati Bengals -9.5 (New Orleans Saints at Cincinnati Bengals) | -110 | Wagerhouse -9.5, Pinnacle -10.5 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +3 (New York Jets at Miami Dolphins) | +109 | 1st Half spread: ours -2.5 against Pinnacle 3 (+109), +4.3% |
| Wagerhouse trailing Pinnacle | Minnesota Vikings -6.5 (Atlanta Falcons at Minnesota Vikings) | -110 | Wagerhouse -6.5, Pinnacle -7 (home spread) |
| NFL derivatives (halves, team totals) | Miami Dolphins team total over 17.5 (New York Jets at Miami Dolphins) | +120 | Game home team total: ours 19.2 against Pinnacle 17.5 (+120), +12.2% |
| NFL derivatives (halves, team totals) | Indianapolis Colts team total over 16.5 (New York Giants at Indianapolis Colts) | -150 | Game home team total: ours 19.7 against Pinnacle 16.5 (-150), +4.0% |
| Wagerhouse trailing Pinnacle | New York Giants -4 (New York Giants at Indianapolis Colts) | -110 | Wagerhouse +4, Pinnacle +5 (home spread) |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers pick (New England Patriots at Los Angeles Chargers) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Over 17.5 (New England Patriots at Los Angeles Chargers) | +102 | 1st Half total: ours 18.4 against Pinnacle 17.5 (+102), +4.6% |
| Wagerhouse trailing Pinnacle | New England Patriots -3 (New England Patriots at Los Angeles Chargers) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders -7 (Washington Commanders at Arizona Cardinals) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Seattle Seahawks +3 (Seattle Seahawks at San Francisco 49ers) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Arizona Cardinals +7 (Washington Commanders at Arizona Cardinals) | -120 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| NFL derivatives (halves, team totals) | Arizona Cardinals team total over 16.5 (Washington Commanders at Arizona Cardinals) | -129 | Game home team total: ours 19.3 against Pinnacle 16.5 (-129), +6.0% |
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Under 38.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 38.5, Pinnacle 37.5 |
