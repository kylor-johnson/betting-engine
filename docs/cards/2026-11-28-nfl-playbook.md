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
| Over 35 (-110) | New England Patriots at Los Angeles Chargers | +8.5% | 38.6 / 34.7 / 45.8 | CHECK held: Drake Maye is out and Tommy DeVito starts (Vrabel via Mike Reiss, ESPN feed Nov 23 18:15 MT); Justin Herbert (concussion) did not practice Wednesday or Thursday and is Questionable (ESPN feed Nov 26 14:00 MT), and the Chargers signed Jake Browning Thursday (ESPN feed Nov 26 11:51 MT). Friday 09:12 MT: no newer Herbert note in the feed and a web search found no Friday report. The model assumes both usual starters; a 35.5 total prices a backup for New England and a doubtful Herbert, so nothing says the market is wrong. Rechecked 13:35 MT: still no Friday Herbert status in the feed or a web search. | `401873093|total|over` |
| Over 42.5 (-110) | Seattle Seahawks at San Francisco 49ers | +4.2% | 44.4 / 42.5 / 47.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873091|total|over` |
| Over 40 (-110) | New York Jets at Miami Dolphins | +4.0% | 41.6 / 40.1 / 44.5 | CHECK held: Malik Willis is on injured reserve (groin/core; Hafley via Joe Schad, ESPN feed Nov 23 10:19 MT) and Kyle McCord starts for Miami; Geno Smith is active for the Jets with no note. The model assumes the usual Miami starter and a 40 total already prices the backup. No newer Jets or Dolphins quarterback news in the feed Friday morning. | `401873089|total|over` |
| Arizona Cardinals +7 (-120) | Washington Commanders at Arizona Cardinals | +3.3% | 5.6 / 6.6 / 2.7 | CHECK held: Friday 11:34 MT: Mike LaFleur ruled Carson Beck (back) out for Sunday and Josh Johnson starts (Josh Weinfuss and Darren Urban, ESPN feed Nov 27 10:36 and 10:40 MT). This confirms what the market has priced since the line opened: Johnson started last Sunday's 34-7 loss and was named the likely starter Nov 25 12:27 MT, and Minshew is on injured reserve. The model assumes the usual starter; Washington around 7 on the road (DraftKings opened 7.5, Pinnacle 6.5 now) already prices Johnson, so nothing says the market is wrong. | `401873092|side|home` |
| Under 41.5 (-110) | Atlanta Falcons at Minnesota Vikings | +2.9% | 40.2 / 41.5 / 37.8 | under the minimum edge | `401873084|total|under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Chris Rodriguez Jr. under 18.5 Rush Attempts (Pinnacle -114) | Tennessee Titans at Jacksonville Jaguars | +4.0% | typical outcome 6 against a line of 18.5; chance over: ours 43%, Pinnacle 50%; out: Parker Washington, Bhayshul Tuten; role down (17% share last two games vs 26%) (+2% on the projection) | under the minimum edge | `prop|00-0038611|carries|under|18.5|401873090` |
| Chris Rodriguez Jr. under 76.5 Rushing Yards (Pinnacle -114) | Tennessee Titans at Jacksonville Jaguars | +3.1% | typical outcome 27.4 against a line of 76.5; chance over: ours 44%, Pinnacle 50%; out: Parker Washington, Bhayshul Tuten; role down (17% share last two games vs 26%) (+2% on the projection) | under the minimum edge | `prop|00-0038611|rushing_yards|under|76.5|401873090` |
| Jakobi Meyers under 4.5 Receptions (Pinnacle +124) | Tennessee Titans at Jacksonville Jaguars | +1.9% | typical outcome 3 against a line of 4.5; chance over: ours 53%, Pinnacle 58% | under the minimum edge | `prop|00-0034960|receptions|under|4.5|401873090` |
| Woody Marks over 8.5 Rush Attempts (Pinnacle -122) | Baltimore Ravens at Houston Texans | +1.1% | typical outcome 14 against a line of 8.5; chance over: ours 56%, Pinnacle 51% | under the minimum edge | `prop|00-0040583|carries|over|8.5|401873085` |
| Chris Rodriguez Jr. under 0.5 Touchdowns (Pinnacle +131) | Tennessee Titans at Jacksonville Jaguars | +1.0% | typical outcome 0 against a line of 0.5; chance over: ours 56%, Pinnacle 60% | under the minimum edge | `prop|00-0038611|tds|under|0.5|401873090` |
| Quinshon Judkins over 1.5 Receptions (Pinnacle +120) | Las Vegas Raiders at Cleveland Browns | +1.0% | typical outcome 2 against a line of 1.5; chance over: ours 46%, Pinnacle 42% | under the minimum edge | `prop|00-0040784|receptions|over|1.5|401873086` |
| Theo Johnson over 6.5 Receiving Yards (Pinnacle -108) | New York Giants at Indianapolis Colts | +0.9% | typical outcome 19.8 against a line of 6.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|00-0039847|receiving_yards|over|6.5|401873088` |
| Justin Jefferson under 85.5 Receiving Yards (Pinnacle -114) | Atlanta Falcons at Minnesota Vikings | +0.9% | typical outcome 52.3 against a line of 85.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|85.5|401873084` |
| Tory Horton over 3.5 Receiving Yards (Pinnacle -115) | Seattle Seahawks at San Francisco 49ers | +0.8% | typical outcome 13.7 against a line of 3.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0040648|receiving_yards|over|3.5|401873091` |
| Rhamondre Stevenson under 12.5 Rush Attempts (Pinnacle +103) | New England Patriots at Los Angeles Chargers | +0.8% | typical outcome 10 against a line of 12.5; chance over: ours 50%, Pinnacle 54%; out: Drake Maye, A.J. Brown (-1% on the projection) | under the minimum edge | `prop|00-0036875|carries|under|12.5|401873093` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Baltimore Ravens +7 (Baltimore Ravens at Houston Texans) | -120 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40 (New York Jets at Miami Dolphins) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Over 49 (Tennessee Titans at Jacksonville Jaguars) | -110 | Wagerhouse 49, Pinnacle 50 |
| Wagerhouse trailing Pinnacle | Over 48 (New Orleans Saints at Cincinnati Bengals) | -110 | Wagerhouse 48, Pinnacle 49 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers pick (New England Patriots at Los Angeles Chargers) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Over 17.5 (New England Patriots at Los Angeles Chargers) | +102 | 1st Half total: ours 18.4 against Pinnacle 17.5 (+102), +4.6% |
| Wagerhouse trailing Pinnacle | Washington Commanders -7 (Washington Commanders at Arizona Cardinals) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Seattle Seahawks +3 (Seattle Seahawks at San Francisco 49ers) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Arizona Cardinals +7 (Washington Commanders at Arizona Cardinals) | -120 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40.5 (Las Vegas Raiders at Cleveland Browns) | -110 | Wagerhouse 40.5, Pinnacle 41.5 |
