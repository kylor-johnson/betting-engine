# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-11-0, +0.19 units at the grade's size (+0.36 staked), closing-line value +0.7% win chance; 6 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Indianapolis Colts +3 (+100) | Indianapolis Colts at Philadelphia Eagles | B | tracked, not sent | Indianapolis Colts +3 | Sun 11:00 AM | our handicap Indianapolis Colts 20.8, Philadelphia Eagles 22.5 (market Indianapolis Colts 19.4, Philadelphia Eagles 22.2). Blended at the playbook weight, our side number is -2.6 against Wagerhouse's -3; win chance 55.1% against 50.0% needed. |
| Under 55 (-110) | Tennessee Titans at Detroit Lions | B | tracked, not sent | Under 54.5 | Sun 11:00 AM | our handicap Tennessee Titans 21.3, Detroit Lions 30.3 (market Tennessee Titans 23.0, Detroit Lions 31.5). Blended at the playbook weight, our total number is 53.5 against Wagerhouse's 55; win chance 55.4% against 52.4% needed. |
| Washington Commanders +3 (-110) | Houston Texans at Washington Commanders | B | tracked, not sent | Washington Commanders +3 | Sun 11:00 AM | our handicap Houston Texans 23.0, Washington Commanders 21.9 (market Houston Texans 23.8, Washington Commanders 21.0). Blended at the playbook weight, our side number is 2.4 against Wagerhouse's 3; win chance 55.9% against 52.4% needed. |
| Kansas City Chiefs -3 (+100) | Kansas City Chiefs at Cincinnati Bengals | B | tracked, not sent | Kansas City Chiefs -3 | Sun 11:00 AM | our handicap Kansas City Chiefs 22.8, Cincinnati Bengals 24.7 (market Kansas City Chiefs 24.8, Cincinnati Bengals 21.9). Blended at the playbook weight, our side number is 3.8 against Wagerhouse's 3; win chance 55.7% against 50.0% needed. |
| Los Angeles Chargers +3 (+100) | Los Angeles Chargers at Las Vegas Raiders | B | tracked, not sent | Los Angeles Chargers +3 | Sun 2:05 PM | our handicap Los Angeles Chargers 22.0, Las Vegas Raiders 23.5 (market Los Angeles Chargers 20.6, Las Vegas Raiders 23.4). Blended at the playbook weight, our side number is -2.5 against Wagerhouse's -3; win chance 55.5% against 50.0% needed. |
| Over 40 (-110) | New York Giants at Seattle Seahawks | B | tracked, not sent | Over 40 | Sun 2:25 PM | our handicap New York Giants 18.3, Seattle Seahawks 25.5 (market New York Giants 16.6, Seattle Seahawks 23.6). Blended at the playbook weight, our total number is 41.4 against Wagerhouse's 40; win chance 55.9% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| New England Patriots +4.5 (-110) | Minnesota Vikings at New England Patriots | +8.7% | 2.7 / 4.5 / -2.6 | CHECK held: Vrabel said Wednesday that Maye (fibula) is "quite a ways away" from playing (ESPN feed Dec 9 19:52 UTC), so DeVito starts Thursday night, which the number already prices. Van Ginkel's season-ending injury (Boston.com, Dec 8) came after the line had already moved toward New England. I found no dated news since that the market has missed, so it is held. | `401873109|side|home` |
| Denver Broncos -2.5 (-110) | Denver Broncos at New York Jets | +5.7% | 3.3 / 3.0 / 4.4 | Not issued: Pinnacle moved 1 against this side since we first priced it (3.5 to 2.5). | `401873112|side|away` |
| Miami Dolphins +16 (-110) | Chicago Bears at Miami Dolphins | +5.6% | 13.2 / 15.5 / 6.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873111|side|home` |
| Over 46.5 (-110) | Los Angeles Rams at San Francisco 49ers | +4.6% | 48.7 / 46.6 / 52.4 | CHECK held: Stafford is still tagged Questionable in the ESPN feed with no update since Dec 4 21:45 UTC. Searches at 08:15, 12:03 and 14:56 MT found no Wednesday practice report or coach's comment on the shoulder. Nothing sourced says the market has his status wrong. | `401873120|total|over` |
| Cincinnati Bengals +3 (-120) | Kansas City Chiefs at Cincinnati Bengals | +3.2% | 1.6 / 2.9 / -2.0 | CHECK held: New since the noon run: the Bengals' Wednesday report lists Burrow limited with ankle and ribs and ESPN tagged him Questionable at 14:43 MT (Dec 9 21:43 UTC), while NBC Sports reports he practiced in full. If anything this cuts against the Bengals, and Pinnacle has already moved from 1.5 at the DraftKings open to 2.5. Nothing says the market is wrong on Cincinnati, so it is held. | `401873119|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Romeo Doubs over 21.5 Receiving Yards (Pinnacle -114) | Minnesota Vikings at New England Patriots | -0.0% | typical outcome 34.3 against a line of 21.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0037816|receiving_yards|over|21.5|401873109` |
| Justin Jefferson under 87.5 Receiving Yards (Pinnacle -116) | Minnesota Vikings at New England Patriots | -0.0% | typical outcome 63.4 against a line of 87.5; chance over: ours 46%, Pinnacle 49% | under the minimum edge | `prop|00-0036322|receiving_yards|under|87.5|401873109` |
| Jordan Addison under 39.5 Receiving Yards (Pinnacle -120) | Minnesota Vikings at New England Patriots | -0.4% | typical outcome 25.3 against a line of 39.5; chance over: ours 46%, Pinnacle 48% | under the minimum edge | `prop|00-0038994|receiving_yards|under|39.5|401873109` |
| DeMario Douglas over 29.5 Receiving Yards (Pinnacle +105) | Minnesota Vikings at New England Patriots | -1.0% | typical outcome 35.5 against a line of 29.5; chance over: ours 48%, Pinnacle 46% | under the minimum edge | `prop|00-0038621|receiving_yards|over|29.5|401873109` |
| Aaron Jones over 9.5 Rush Attempts (Pinnacle +105) | Minnesota Vikings at New England Patriots | -1.2% | typical outcome 10 against a line of 9.5; chance over: ours 48%, Pinnacle 46%; role down (34% share last two games vs 45%) (-6% on the projection) | under the minimum edge | `prop|00-0033293|carries|over|9.5|401873109` |
| Justin Jefferson under 7.5 Receptions (Pinnacle -148) | Minnesota Vikings at New England Patriots | -1.2% | typical outcome 6 against a line of 7.5; chance over: ours 42%, Pinnacle 43% | under the minimum edge | `prop|00-0036322|receptions|under|7.5|401873109` |
| Hunter Henry over 23.5 Receiving Yards (Pinnacle +101) | Minnesota Vikings at New England Patriots | -1.3% | typical outcome 27.4 against a line of 23.5; chance over: ours 48%, Pinnacle 47% | under the minimum edge | `prop|00-0033090|receiving_yards|over|23.5|401873109` |
| Kirk Cousins over 21.5 Pass Completions (Pinnacle +102) | Minnesota Vikings at New England Patriots | -1.3% | typical outcome 22 against a line of 21.5; chance over: ours 48%, Pinnacle 47% | under the minimum edge | `prop|00-0029604|completions|over|21.5|401873109` |
| Jordan Addison under 3.5 Receptions (Pinnacle -163) | Minnesota Vikings at New England Patriots | -1.4% | typical outcome 2 against a line of 3.5; chance over: ours 39%, Pinnacle 41% | under the minimum edge | `prop|00-0038994|receptions|under|3.5|401873109` |
| Will Reichard under 1.5 Field Goals (Pinnacle +127) | Minnesota Vikings at New England Patriots | -1.5% | typical outcome 2 against a line of 1.5; chance over: ours 57%, Pinnacle 58% | under the minimum edge | `prop|00-0039404|fg_made|under|1.5|401873109` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Houston Texans at Washington Commanders | Washington Commanders -0.9: Engine quarterback value (decisions 0050, 0051): Nicki Jhabvala: "Jayden Daniels (ankle) was limited at practice Wednesday.". Jayden Daniels is worth 2 points o | NO: priced: the news broke 2026-12-06 11:15 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Houston Texans at Washington Commanders | total -0.6: Engine quarterback value (decisions 0050, 0051): Nicki Jhabvala: "Jayden Daniels (ankle) was limited at practice Wednesday.". Jayden Daniels is worth 2 points o | NO: priced: the news broke 2026-12-06 11:15 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Atlanta Falcons at Cleveland Browns | Atlanta Falcons -4.4: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: priced: the news broke 2026-12-04 11:31 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Atlanta Falcons at Cleveland Browns | total -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: not applied: the script counts Atlanta Falcons's backup quarterback, so its total has the absence already, decision 0056 |
| Kansas City Chiefs at Cincinnati Bengals | Cincinnati Bengals -2.1: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle/ribs) was a limited participant in Wednesday's practice, Charlie Goldsmith of FOX19 report | NO: priced: the news broke 2026-12-02 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Kansas City Chiefs at Cincinnati Bengals | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle/ribs) was a limited participant in Wednesday's practice, Charlie Goldsmith of FOX19 report | NO: priced: the news broke 2026-12-02 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | Los Angeles Rams -2.2: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Aidan O'Connell (EPA a dropback +0.105  | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Aidan O'Connell (EPA a dropback +0.105  | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Early-week NFL against public ratings | New England Patriots +5 (Minnesota Vikings at New England Patriots) | -110 | ratings home margin +0.1, Wagerhouse home spread +5 |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | Wagerhouse -2.5, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals +2.5 (Kansas City Chiefs at Cincinnati Bengals) | -110 | Wagerhouse +2.5, Pinnacle +1 (home spread) |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +9.5 (Chicago Bears at Miami Dolphins) | -109 | 1st Half spread: ours -7.9 against Pinnacle 9.5 (-109), +4.2% |
| Wagerhouse trailing Pinnacle | Detroit Lions -9 (Tennessee Titans at Detroit Lions) | -110 | Wagerhouse -9, Pinnacle -10 (home spread) |
| Wagerhouse trailing Pinnacle | Under 42.5 (Denver Broncos at New York Jets) | -110 | Wagerhouse 42.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Cleveland Browns -3 (Atlanta Falcons at Cleveland Browns) | -125 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 41.5 (Indianapolis Colts at Philadelphia Eagles) | -110 | Wagerhouse 41.5, Pinnacle 42.5 |
| Wagerhouse trailing Pinnacle | Houston Texans -2.5 (Houston Texans at Washington Commanders) | -110 | Wagerhouse +2.5, Pinnacle +3 (home spread) |
| Wagerhouse trailing Pinnacle | Over 35.5 (Atlanta Falcons at Cleveland Browns) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| Early-week NFL against public ratings | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | ratings home margin -0.9, Wagerhouse home spread -2.5 |
| Early-week NFL against public ratings | Detroit Lions -8.5 (Tennessee Titans at Detroit Lions) | -110 | ratings home margin +14.5, Wagerhouse home spread -8.5 |
| Early-week NFL against public ratings | Miami Dolphins +17 (Chicago Bears at Miami Dolphins) | -110 | ratings home margin -13.0, Wagerhouse home spread +17 |
| Early-week NFL against public ratings | Denver Broncos -3 (Denver Broncos at New York Jets) | +100 | ratings home margin -7.0, Wagerhouse home spread +3 |
| Wagerhouse trailing Pinnacle | New York Jets +3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders +3 (Houston Texans at Washington Commanders) | -120 | Wagerhouse +3, Pinnacle +2 (home spread) |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Early-week NFL against public ratings | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | ratings home margin +5.0, Wagerhouse home spread -3 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers +3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43 (Los Angeles Chargers at Las Vegas Raiders) | -110 | Wagerhouse 43, Pinnacle 44 |
| Wagerhouse trailing Pinnacle | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Early-week NFL against public ratings | Los Angeles Rams +6.5 (Los Angeles Rams at San Francisco 49ers) | -110 | ratings home margin +4.4, Wagerhouse home spread -6.5 |
| Early-week NFL against public ratings | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | ratings home margin +8.7, Wagerhouse home spread -7 |
| Wagerhouse trailing Pinnacle | Over 46.5 (Los Angeles Rams at San Francisco 49ers) | -110 | Wagerhouse 46.5, Pinnacle 47.5 |
| Early-week NFL against public ratings | Buffalo Bills -2.5 (Buffalo Bills at Green Bay Packers) | -110 | ratings home margin -4.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
