# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-11-0, +0.67 units at the grade's size (+0.36 staked), closing-line value +0.5% win chance; 8 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Indianapolis Colts +3 (+100) | Indianapolis Colts at Philadelphia Eagles | B | tracked, not sent | Indianapolis Colts +3 | Sun 11:00 AM | our handicap Indianapolis Colts 20.8, Philadelphia Eagles 22.5 (market Indianapolis Colts 19.4, Philadelphia Eagles 22.2). Blended at the playbook weight, our side number is -2.6 against Wagerhouse's -3; win chance 55.1% against 50.0% needed. |
| Under 55 (-110) | Tennessee Titans at Detroit Lions | B | tracked, not sent | Under 54.5 | Sun 11:00 AM | our handicap Tennessee Titans 21.3, Detroit Lions 30.3 (market Tennessee Titans 23.0, Detroit Lions 31.5). Blended at the playbook weight, our total number is 53.5 against Wagerhouse's 55; win chance 55.4% against 52.4% needed. |
| Washington Commanders +3 (-110) | Houston Texans at Washington Commanders | B | tracked, not sent | Washington Commanders +3 | Sun 11:00 AM | our handicap Houston Texans 23.0, Washington Commanders 21.9 (market Houston Texans 23.8, Washington Commanders 21.0). Blended at the playbook weight, our side number is 2.4 against Wagerhouse's 3; win chance 55.9% against 52.4% needed. |
| Kansas City Chiefs -3 (+100) | Kansas City Chiefs at Cincinnati Bengals | B | tracked, not sent | Kansas City Chiefs -3 | Sun 11:00 AM | our handicap Kansas City Chiefs 22.8, Cincinnati Bengals 24.7 (market Kansas City Chiefs 24.8, Cincinnati Bengals 21.9). Blended at the playbook weight, our side number is 3.8 against Wagerhouse's 3; win chance 55.7% against 50.0% needed. |
| Denver Broncos -3 (+100) | Denver Broncos at New York Jets | B | tracked, not sent | Denver Broncos -3 | Sun 11:00 AM | our handicap Denver Broncos 24.5, New York Jets 20.0 (market Denver Broncos 23.0, New York Jets 20.0). Blended at the playbook weight, our side number is 3.3 against Wagerhouse's 3; win chance 53.6% against 50.0% needed. |
| Chicago Bears team total under 28.5 (-110) | Chicago Bears at Miami Dolphins | B | tracked, not sent | Chicago Bears team total under 28 | Sun 11:00 AM | our handicap Chicago Bears 25.0, Miami Dolphins 18.6 (market Chicago Bears 28.3, Miami Dolphins 11.5). Blended at the playbook weight, our team total number is 26.7 against Wagerhouse's 28.5; win chance 57.7% against 52.4% needed. |
| Los Angeles Chargers +3 (+100) | Los Angeles Chargers at Las Vegas Raiders | B | tracked, not sent | Los Angeles Chargers +3 | Sun 2:05 PM | our handicap Los Angeles Chargers 22.0, Las Vegas Raiders 23.5 (market Los Angeles Chargers 20.6, Las Vegas Raiders 23.4). Blended at the playbook weight, our side number is -2.5 against Wagerhouse's -3; win chance 55.5% against 50.0% needed. |
| Over 40 (-110) | New York Giants at Seattle Seahawks | B | tracked, not sent | Over 40 | Sun 2:25 PM | our handicap New York Giants 18.3, Seattle Seahawks 25.5 (market New York Giants 16.6, Seattle Seahawks 23.6). Blended at the playbook weight, our total number is 41.4 against Wagerhouse's 40; win chance 55.9% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Los Angeles Rams team total over 20.5 (+100) | Los Angeles Rams at San Francisco 49ers | +6.1% | 21.9 / 20.1 / 24.4 | CHECK held: The market knows something the model does not: Ian Rapoport reported Stafford has been playing through a UCL sprain in his throwing elbow, with no Week 14 designation (ESPN feed Dec 13 12:31 UTC, 05:31 MT). The model only knows he is the usual starter, so a lower Rams number than ours fits that news. A search found no independent page with more detail; hold. | `401873120|team_total|away_over` |
| Over 37.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +5.5% | 40.3 / 37.6 / 45.2 | CHECK held: Kept from yesterday and rechecked. Rudolph has nothing newer on the ESPN feed and Lawrence is not listed. The Steelers' Thursday report has no quarterback; it lists Dowdle (concussion, limited) and two tight ends who did not practice. Nothing says the total is wrong; finding nothing is a hold. | `401873123|total|over` |
| Los Angeles Chargers +3 (-110) | Los Angeles Chargers at Las Vegas Raiders | +2.8% | -2.5 / -2.9 / -1.5 | under the minimum edge | `401873118|side|away` |
| Cleveland Browns -3 (-120) | Atlanta Falcons at Cleveland Browns | +2.7% | -3.9 / -3.1 / -6.4 | under the minimum edge | `401873110|side|home` |
| Over 40 (-110) | New York Giants at Seattle Seahawks | +2.7% | 41.2 / 39.9 / 43.7 | under the minimum edge | `401873121|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Konata Mumpfield under 52.5 Receiving Yards (Pinnacle -110) | Los Angeles Rams at San Francisco 49ers | +2.7% | typical outcome 20.6 against a line of 52.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|00-0040590|receiving_yards|under|52.5|401873120` |
| Emmett Johnson over 10.5 Rushing Yards (Pinnacle -117) | Kansas City Chiefs at Cincinnati Bengals | +2.6% | typical outcome 34.8 against a line of 10.5; chance over: ours 57%, Pinnacle 51%; role up (44% share last two games vs 32%) (+8% on the projection) | under the minimum edge | `prop|00-0041013|rushing_yards|over|10.5|401873119` |
| Omar Cooper Jr. over 33.5 Receiving Yards (Pinnacle -109) | Denver Broncos at New York Jets | +2.5% | typical outcome 66.7 against a line of 33.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|00-0041511|receiving_yards|over|33.5|401873112` |
| Konata Mumpfield under 3.5 Receptions (Pinnacle -105) | Los Angeles Rams at San Francisco 49ers | +2.5% | typical outcome 2 against a line of 3.5; chance over: ours 46%, Pinnacle 51% | under the minimum edge | `prop|00-0040590|receptions|under|3.5|401873120` |
| Emmett Johnson over 0.5 Touchdowns (Pinnacle +400) | Kansas City Chiefs at Cincinnati Bengals | +2.2% | typical outcome 0 against a line of 0.5; chance over: ours 22%, Pinnacle 19% | under the minimum edge | `prop|00-0041013|tds|over|0.5|401873119` |
| Carnell Tate under 5.5 Receptions (Pinnacle +123) | Tennessee Titans at Detroit Lions | +2.0% | typical outcome 4 against a line of 5.5; chance over: ours 53%, Pinnacle 57% | under the minimum edge | `prop|00-0041438|receptions|under|5.5|401873117` |
| Kyren Williams over 6.5 Rush Attempts (Pinnacle +112) | Los Angeles Rams at San Francisco 49ers | +1.9% | typical outcome 9 against a line of 6.5; chance over: ours 49%, Pinnacle 45%; role down (20% share last two games vs 43%) (-16% on the projection) | under the minimum edge | `prop|00-0037840|carries|over|6.5|401873120` |
| Emanuel Wilson over 24.5 Rushing Yards (Pinnacle -115) | New York Giants at Seattle Seahawks | +1.8% | typical outcome 57.3 against a line of 24.5; chance over: ours 55%, Pinnacle 50%; out: Jadarian Price (+8% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|24.5|401873121` |
| Jerry Jeudy over 1.5 Receptions (Pinnacle +128) | Atlanta Falcons at Cleveland Browns | +1.5% | typical outcome 2 against a line of 1.5; chance over: ours 45%, Pinnacle 41% | under the minimum edge | `prop|00-0036407|receptions|over|1.5|401873110` |
| Jawhar Jordan over 21.5 Rushing Yards (Pinnacle -104) | Houston Texans at Washington Commanders | +1.3% | typical outcome 40.9 against a line of 21.5; chance over: ours 52%, Pinnacle 48%; out: David Montgomery; role down (20% share last two games vs 31%) (+2% on the projection) | under the minimum edge | `prop|00-0039405|rushing_yards|over|21.5|401873113` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Atlanta Falcons at Cleveland Browns | Atlanta Falcons -4.4: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Atlanta Falcons at Cleveland Browns | total -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: not applied: the script counts Atlanta Falcons's backup quarterback, so its total has the absence already, decision 0056 |
| Chicago Bears at Miami Dolphins | Miami Dolphins +4.5: Engine quarterback value (decisions 0050, 0051): a reporter: "Kyle McCord will start for the Dolphins in Week 14.". Malik Willis is worth 4.5 points over Kyle M | NO: priced: the news broke 2026-12-09 10:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Chicago Bears at Miami Dolphins | total +3.2: Engine quarterback value (decisions 0050, 0051): a reporter: "Kyle McCord will start for the Dolphins in Week 14.". Malik Willis is worth 4.5 points over Kyle M | NO: priced: the news broke 2026-12-09 10:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Cleveland Browns -3 (Atlanta Falcons at Cleveland Browns) | -125 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals +2.5 (Kansas City Chiefs at Cincinnati Bengals) | -110 | Wagerhouse +2.5, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 53.5 (Tennessee Titans at Detroit Lions) | -110 | Wagerhouse 53.5, Pinnacle 54.5 |
| Wagerhouse trailing Pinnacle | Detroit Lions -9 (Tennessee Titans at Detroit Lions) | -110 | Wagerhouse -9, Pinnacle -10 (home spread) |
| Wagerhouse trailing Pinnacle | Under 42.5 (Denver Broncos at New York Jets) | -110 | Wagerhouse 42.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Chicago Bears -15.5 (Chicago Bears at Miami Dolphins) | -110 | Wagerhouse +15.5, Pinnacle +16.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 41.5 (Indianapolis Colts at Philadelphia Eagles) | -110 | Wagerhouse 41.5, Pinnacle 42.5 |
| Wagerhouse trailing Pinnacle | Houston Texans -2.5 (Houston Texans at Washington Commanders) | -110 | Wagerhouse +2.5, Pinnacle +3 (home spread) |
| Wagerhouse trailing Pinnacle | Over 35.5 (Atlanta Falcons at Cleveland Browns) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| Early-week NFL against public ratings | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | ratings home margin -0.9, Wagerhouse home spread -2.5 |
| Early-week NFL against public ratings | Detroit Lions -8.5 (Tennessee Titans at Detroit Lions) | -110 | ratings home margin +14.5, Wagerhouse home spread -8.5 |
| Early-week NFL against public ratings | Miami Dolphins +17 (Chicago Bears at Miami Dolphins) | -110 | ratings home margin -13.0, Wagerhouse home spread +17 |
| Early-week NFL against public ratings | Denver Broncos -3 (Denver Broncos at New York Jets) | +100 | ratings home margin -7.0, Wagerhouse home spread +3 |
| Wagerhouse trailing Pinnacle | Over 47.5 (Kansas City Chiefs at Cincinnati Bengals) | -110 | Wagerhouse 47.5, Pinnacle 48.5 |
| Wagerhouse trailing Pinnacle | Indianapolis Colts +3 (Indianapolis Colts at Philadelphia Eagles) | -110 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +9.5 (Chicago Bears at Miami Dolphins) | -109 | 1st Half spread: ours -7.9 against Pinnacle 9.5 (-109), +4.2% |
| NFL derivatives (halves, team totals) | Miami Dolphins team total over 12.5 (Chicago Bears at Miami Dolphins) | -101 | Game home team total: ours 14.8 against Pinnacle 12.5 (-101), +9.9% |
| Wagerhouse trailing Pinnacle | New York Jets +3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders +3 (Houston Texans at Washington Commanders) | -120 | Wagerhouse +3, Pinnacle +2 (home spread) |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | Wagerhouse -2.5, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers +3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43 (Los Angeles Chargers at Las Vegas Raiders) | -110 | Wagerhouse 43, Pinnacle 44 |
| Early-week NFL against public ratings | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | ratings home margin +5.0, Wagerhouse home spread -3 |
| Wagerhouse trailing Pinnacle | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Early-week NFL against public ratings | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | ratings home margin +8.7, Wagerhouse home spread -7 |
| Early-week NFL against public ratings | Los Angeles Rams +6.5 (Los Angeles Rams at San Francisco 49ers) | -110 | ratings home margin +4.4, Wagerhouse home spread -6.5 |
| Wagerhouse trailing Pinnacle | New York Giants +9 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -9, Pinnacle -8 (home spread) |
| Wagerhouse trailing Pinnacle | Over 46.5 (Los Angeles Rams at San Francisco 49ers) | -110 | Wagerhouse 46.5, Pinnacle 47.5 |
| NFL derivatives (halves, team totals) | Los Angeles Rams team total over 21.5 (Los Angeles Rams at San Francisco 49ers) | +118 | Game away team total: ours 21.9 against Pinnacle 21.5 (+118), +5.9% |
| Early-week NFL against public ratings | Buffalo Bills -2.5 (Buffalo Bills at Green Bay Packers) | -110 | ratings home margin -4.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
| NFL derivatives (halves, team totals) | 1st Half Over 20.5 (Pittsburgh Steelers at Jacksonville Jaguars) | +133 | 1st Half total: ours 19.8 against Pinnacle 20.5 (+133), +4.0% |
