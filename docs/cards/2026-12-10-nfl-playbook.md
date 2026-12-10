# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-11-0, +0.19 units at the grade's size (+0.36 staked), closing-line value +0.7% win chance; 7 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Minnesota Vikings team total under 22.5 (-105) | Minnesota Vikings at New England Patriots | B | tracked, not sent | Minnesota Vikings team total under 22 | Thu 6:15 PM | our handicap Minnesota Vikings 19.2, New England Patriots 21.8 (market Minnesota Vikings 22.2, New England Patriots 17.9). Blended at the playbook weight, our team total number is 21.4 against Wagerhouse's 22.5; win chance 54.9% against 51.2% needed. |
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
| Miami Dolphins +16 (-110) | Chicago Bears at Miami Dolphins | +5.6% | 13.2 / 15.5 / 6.4 | CHECK held: Miami's quarterback picture is public: Hafley said McCord and Willis would share first-team reps Wednesday (ESPN feed Dec 9 16:56 UTC) and Willis (groin, injured reserve) returned to a limited practice (Dec 9 23:07 UTC). Williams is off Chicago's report (Dec 9 22:30 UTC). The market has all of this; I found nothing it has wrong. | `401873111|side|home` |
| Denver Broncos -2.5 (-110) | Denver Broncos at New York Jets | +5.5% | 3.3 / 3.0 / 4.4 | Not issued: Pinnacle moved 1 against this side since we first priced it (3.5 to 2.5). | `401873112|side|away` |
| Over 46.5 (-110) | Los Angeles Rams at San Francisco 49ers | +4.6% | 48.7 / 46.6 / 52.4 | CHECK held: Stafford (right elbow) practiced fully Wednesday per Adam Caplan (ESPN feed Dec 10 00:17 UTC), more than 15 hours ago, so the market has had it. Mac Jones is limited for San Francisco but Purdy is the starter. Nothing sourced says the total is wrong. | `401873120|total|over` |
| Over 38.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +4.3% | 40.5 / 38.4 / 44.4 | CHECK held: 14:33 MT run. Rudolph started and played all of Pittsburgh's win Sunday (ESPN feed Dec 7 04:57 UTC) and Lawrence played all of Jacksonville's loss (Dec 6 23:27 UTC); neither is on the ESPN injury feed this week, and a search found no Week 14 injury report or weather change for this game. I found nothing the market has wrong, so held. | `401873123|total|over` |
| Cincinnati Bengals +3 (-120) | Kansas City Chiefs at Cincinnati Bengals | +3.2% | 1.6 / 2.9 / -2.0 | CHECK held: Rapoport reports Burrow (ankle, ribs) is expected to play Sunday (ESPN feed Dec 10 15:05 UTC), but NBC Sports already reported a full practice Wednesday, so the market likely assumed he plays; I cannot show Pinnacle priced a real chance he sits. The tag is still Questionable while the words say he plays. Held. | `401873119|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Konata Mumpfield under 3.5 Receptions (Pinnacle +108) | Los Angeles Rams at San Francisco 49ers | +2.1% | typical outcome 2 against a line of 3.5; chance over: ours 50%, Pinnacle 55% | under the minimum edge | `prop|00-0040590|receptions|under|3.5|401873120` |
| Omar Cooper Jr. over 30.5 Receiving Yards (Pinnacle -114) | Denver Broncos at New York Jets | +1.9% | typical outcome 66.2 against a line of 30.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|00-0041511|receiving_yards|over|30.5|401873112` |
| Konata Mumpfield under 51.5 Receiving Yards (Pinnacle -114) | Los Angeles Rams at San Francisco 49ers | +1.6% | typical outcome 20.6 against a line of 51.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|00-0040590|receiving_yards|under|51.5|401873120` |
| Emmett Johnson over 9.5 Rushing Yards (Pinnacle -128) | Kansas City Chiefs at Cincinnati Bengals | +1.3% | typical outcome 33.4 against a line of 9.5; chance over: ours 57%, Pinnacle 52%; role up (44% share last two games vs 32%) (+8% on the projection) | under the minimum edge | `prop|00-0041013|rushing_yards|over|9.5|401873119` |
| Josh Jacobs under 16.5 Rush Attempts (Pinnacle -126) | Buffalo Bills at Green Bay Packers | +1.1% | typical outcome 11 against a line of 16.5; chance over: ours 43%, Pinnacle 48%; role down (41% share last two games vs 55%); listed Questionable (-16% on the projection) | under the minimum edge | `prop|00-0035700|carries|under|16.5|401873122` |
| Corey Kiner over 0.5 Touchdowns (Pinnacle +761) | Minnesota Vikings at New England Patriots | +1.0% | typical outcome 0 against a line of 0.5; chance over: ours 13%, Pinnacle 11% | under the minimum edge | `prop|00-0040556|tds|over|0.5|401873109` |
| Josh Jacobs under 57.5 Rushing Yards (Pinnacle -124) | Buffalo Bills at Green Bay Packers | +0.9% | typical outcome 30.7 against a line of 57.5; chance over: ours 44%, Pinnacle 48%; role down (41% share last two games vs 55%); listed Questionable (-21% on the projection) | under the minimum edge | `prop|00-0035700|rushing_yards|under|57.5|401873122` |
| Romeo Doubs over 21.5 Receiving Yards (Pinnacle -112) | Minnesota Vikings at New England Patriots | +0.6% | typical outcome 35.7 against a line of 21.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0037816|receiving_yards|over|21.5|401873109` |
| Carnell Tate under 5.5 Receptions (Pinnacle +115) | Tennessee Titans at Detroit Lions | +0.6% | typical outcome 4 against a line of 5.5; chance over: ours 53%, Pinnacle 57% | under the minimum edge | `prop|00-0041438|receptions|under|5.5|401873117` |
| Justin Jefferson under 88.5 Receiving Yards (Pinnacle -111) | Minnesota Vikings at New England Patriots | +0.6% | typical outcome 63.4 against a line of 88.5; chance over: ours 47%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|88.5|401873109` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Houston Texans at Washington Commanders | Washington Commanders -0.2: Engine quarterback value (decisions 0050, 0051): Nicki Jhabvala: "Jayden Daniels (ankle) was a full participant in Thursday’s practice.". Jayden Daniels is wort | NO: priced: the news broke 2026-12-06 11:15 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Houston Texans at Washington Commanders | total -0.1: Engine quarterback value (decisions 0050, 0051): Nicki Jhabvala: "Jayden Daniels (ankle) was a full participant in Thursday’s practice.". Jayden Daniels is wort | NO: priced: the news broke 2026-12-06 11:15 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Atlanta Falcons at Cleveland Browns | Atlanta Falcons -4.4: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: priced: the news broke 2026-12-04 11:31 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Atlanta Falcons at Cleveland Browns | total -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 aga | NO: not applied: the script counts Atlanta Falcons's backup quarterback, so its total has the absence already, decision 0056 |
| Kansas City Chiefs at Cincinnati Bengals | Cincinnati Bengals -2.1: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle/ribs) is expected to play Sunday against the Chiefs, Ian Rapoport of NFL Network reports." | NO: priced: the news broke 2026-12-03 07:02 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Kansas City Chiefs at Cincinnati Bengals | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle/ribs) is expected to play Sunday against the Chiefs, Ian Rapoport of NFL Network reports." | NO: priced: the news broke 2026-12-03 07:02 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| NFL derivatives (halves, team totals) | Minnesota Vikings team total under 22.5 (Minnesota Vikings at New England Patriots) | -101 | Game away team total: ours 21.4 against Pinnacle 22.5 (-101), +4.8% |
| Early-week NFL against public ratings | New England Patriots +5 (Minnesota Vikings at New England Patriots) | -110 | ratings home margin +0.1, Wagerhouse home spread +5 |
| Wagerhouse trailing Pinnacle | Under 40.5 (Minnesota Vikings at New England Patriots) | -110 | Wagerhouse 40.5, Pinnacle 39.5 |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +9.5 (Chicago Bears at Miami Dolphins) | -109 | 1st Half spread: ours -7.9 against Pinnacle 9.5 (-109), +4.2% |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals +2.5 (Kansas City Chiefs at Cincinnati Bengals) | -110 | Wagerhouse +2.5, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Detroit Lions -9 (Tennessee Titans at Detroit Lions) | -110 | Wagerhouse -9, Pinnacle -10 (home spread) |
| Wagerhouse trailing Pinnacle | Under 42.5 (Denver Broncos at New York Jets) | -110 | Wagerhouse 42.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Indianapolis Colts +3 (Indianapolis Colts at Philadelphia Eagles) | -110 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 41.5 (Indianapolis Colts at Philadelphia Eagles) | -110 | Wagerhouse 41.5, Pinnacle 42.5 |
| Wagerhouse trailing Pinnacle | Houston Texans -2.5 (Houston Texans at Washington Commanders) | -110 | Wagerhouse +2.5, Pinnacle +3 (home spread) |
| Wagerhouse trailing Pinnacle | Over 35.5 (Atlanta Falcons at Cleveland Browns) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| Early-week NFL against public ratings | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | ratings home margin -0.9, Wagerhouse home spread -2.5 |
| Early-week NFL against public ratings | Detroit Lions -8.5 (Tennessee Titans at Detroit Lions) | -110 | ratings home margin +14.5, Wagerhouse home spread -8.5 |
| Early-week NFL against public ratings | Miami Dolphins +17 (Chicago Bears at Miami Dolphins) | -110 | ratings home margin -13.0, Wagerhouse home spread +17 |
| Early-week NFL against public ratings | Denver Broncos -3 (Denver Broncos at New York Jets) | +100 | ratings home margin -7.0, Wagerhouse home spread +3 |
| Wagerhouse trailing Pinnacle | New York Jets +3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders +3 (Houston Texans at Washington Commanders) | -120 | Wagerhouse +3, Pinnacle +2 (home spread) |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers +2.5 (Tampa Bay Buccaneers at Baltimore Ravens) | -110 | Wagerhouse -2.5, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Cleveland Browns -3 (Atlanta Falcons at Cleveland Browns) | -125 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Early-week NFL against public ratings | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | ratings home margin +5.0, Wagerhouse home spread -3 |
| Wagerhouse trailing Pinnacle | Los Angeles Chargers +3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43 (Los Angeles Chargers at Las Vegas Raiders) | -110 | Wagerhouse 43, Pinnacle 44 |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Early-week NFL against public ratings | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | ratings home margin +8.7, Wagerhouse home spread -7 |
| Early-week NFL against public ratings | Los Angeles Rams +6.5 (Los Angeles Rams at San Francisco 49ers) | -110 | ratings home margin +4.4, Wagerhouse home spread -6.5 |
| Wagerhouse trailing Pinnacle | Seattle Seahawks -7 (New York Giants at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 46.5 (Los Angeles Rams at San Francisco 49ers) | -110 | Wagerhouse 46.5, Pinnacle 47.5 |
| Early-week NFL against public ratings | Buffalo Bills -2.5 (Buffalo Bills at Green Bay Packers) | -110 | ratings home margin -4.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
