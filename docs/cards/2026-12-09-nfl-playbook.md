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
| New England Patriots +4.5 (-110) | Minnesota Vikings at New England Patriots | +5.6% | 2.8 / 4.7 / -2.6 | CHECK held: Vrabel said Wednesday that Maye (fibula) is "quite a ways away" from playing (ESPN feed Dec 9 19:52 UTC), so DeVito starts Thursday night, which the number already prices. Van Ginkel's season-ending injury (Boston.com, Dec 8) came after the line had already moved toward New England. I found no dated news since that the market has missed, so it is held. | `401873109|side|home` |
| Denver Broncos -2.5 (-110) | Denver Broncos at New York Jets | +5.4% | 3.3 / 2.9 / 4.4 | Not issued: Pinnacle moved 1 against this side since we first priced it (3.5 to 2.5). | `401873112|side|away` |
| Over 46.5 (-110) | Los Angeles Rams at San Francisco 49ers | +4.4% | 48.6 / 46.6 / 52.4 | CHECK held: Stafford is still tagged Questionable in the ESPN feed with no update since Dec 4 21:45 UTC. Searches at 08:15, 12:03 and 14:56 MT found no Wednesday practice report or coach's comment on the shoulder. Nothing sourced says the market has his status wrong. | `401873120|total|over` |
| Over 38.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +2.9% | 40.2 / 37.9 / 44.5 | under the minimum edge | `401873123|total|over` |
| Under 54.5 (-110) | Tennessee Titans at Detroit Lions | +2.5% | 53.2 / 54.0 / 51.6 | under the minimum edge | `401873117|total|under` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Houston Texans at Washington Commanders | Washington Commanders -0.9: Engine quarterback value (decisions 0050, 0051): Nicki Jhabvala: "Jayden Daniels (ankle) was limited at practice Wednesday.". Jayden Daniels is worth 2 points o | NO: priced: the news broke 2026-12-06 11:15 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Houston Texans at Washington Commanders | total -0.6: Engine quarterback value (decisions 0050, 0051): Nicki Jhabvala: "Jayden Daniels (ankle) was limited at practice Wednesday.". Jayden Daniels is worth 2 points o | NO: priced: the news broke 2026-12-06 11:15 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Atlanta Falcons at Cleveland Browns | Atlanta Falcons -4.4: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: priced: the news broke 2026-12-04 11:31 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Atlanta Falcons at Cleveland Browns | total -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: not applied: the script counts Atlanta Falcons's backup quarterback, so its total has the absence already, decision 0056 |
| Kansas City Chiefs at Cincinnati Bengals | Cincinnati Bengals -2.1: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle/ribs) was a limited participant in Wednesday's practice, Charlie Goldsmith of FOX19 report | yes: unpriced: Pinnacle has not moved since the news |
| Kansas City Chiefs at Cincinnati Bengals | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle/ribs) was a limited participant in Wednesday's practice, Charlie Goldsmith of FOX19 report | yes: unpriced: Pinnacle has not moved since the news |
| Los Angeles Rams at San Francisco 49ers | Los Angeles Rams -2.2: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Joe Milton III (EPA a dropback +0.105 a | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Joe Milton III (EPA a dropback +0.105 a | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Early-week NFL against public ratings | New England Patriots +5 (Minnesota Vikings at New England Patriots) | -110 | ratings home margin +0.1, Wagerhouse home spread +5 |
| Wagerhouse trailing Pinnacle | Washington Commanders +3 (Houston Texans at Washington Commanders) | -120 | Wagerhouse +3, Pinnacle +2 (home spread) |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals +2.5 (Kansas City Chiefs at Cincinnati Bengals) | -110 | Wagerhouse +2.5, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Cleveland Browns -3 (Atlanta Falcons at Cleveland Browns) | -125 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Detroit Lions -9 (Tennessee Titans at Detroit Lions) | -110 | Wagerhouse -9, Pinnacle -10 (home spread) |
| Wagerhouse trailing Pinnacle | Under 42.5 (Denver Broncos at New York Jets) | -110 | Wagerhouse 42.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | Wagerhouse -2.5, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 41.5 (Indianapolis Colts at Philadelphia Eagles) | -110 | Wagerhouse 41.5, Pinnacle 42.5 |
| Wagerhouse trailing Pinnacle | Houston Texans -2.5 (Houston Texans at Washington Commanders) | -110 | Wagerhouse +2.5, Pinnacle +3 (home spread) |
| Wagerhouse trailing Pinnacle | Over 35.5 (Atlanta Falcons at Cleveland Browns) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| Early-week NFL against public ratings | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | ratings home margin -0.9, Wagerhouse home spread -2.5 |
| Early-week NFL against public ratings | Detroit Lions -8.5 (Tennessee Titans at Detroit Lions) | -110 | ratings home margin +14.5, Wagerhouse home spread -8.5 |
| Early-week NFL against public ratings | Miami Dolphins +17 (Chicago Bears at Miami Dolphins) | -110 | ratings home margin -13.0, Wagerhouse home spread +17 |
| Early-week NFL against public ratings | Denver Broncos -3 (Denver Broncos at New York Jets) | +100 | ratings home margin -7.0, Wagerhouse home spread +3 |
| Wagerhouse trailing Pinnacle | New York Jets +3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Early-week NFL against public ratings | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | ratings home margin +5.0, Wagerhouse home spread -3 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers +3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Early-week NFL against public ratings | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | ratings home margin +8.7, Wagerhouse home spread -7 |
| Wagerhouse trailing Pinnacle | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Early-week NFL against public ratings | Los Angeles Rams +6.5 (Los Angeles Rams at San Francisco 49ers) | -110 | ratings home margin +4.4, Wagerhouse home spread -6.5 |
| Wagerhouse trailing Pinnacle | Over 46.5 (Los Angeles Rams at San Francisco 49ers) | -110 | Wagerhouse 46.5, Pinnacle 47.5 |
| Early-week NFL against public ratings | Buffalo Bills -2.5 (Buffalo Bills at Green Bay Packers) | -110 | ratings home margin -4.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
