# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 8-5-0, +1.33 units at the grade's size (+0.86 staked), closing-line value +1.9% win chance; 7 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Jacksonville Jaguars +3.5 (-110) | Jacksonville Jaguars at Chicago Bears | B | tracked, not sent | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.0, Chicago Bears 24.3 (market Jacksonville Jaguars 21.7, Chicago Bears 24.9). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3.5; win chance 60.2% against 52.4% needed. |
| Jacksonville Jaguars +3 (-110) | Jacksonville Jaguars at Chicago Bears | B | $25 | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.3, Chicago Bears 24.6 (market Jacksonville Jaguars 21.3, Chicago Bears 24.5). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3; win chance 55.9% against 52.4% needed. |
| Cleveland Browns +6.5 (-110) | Cincinnati Bengals at Cleveland Browns | B | tracked, not sent | Cleveland Browns +6.5 | Sun 11:00 AM | our handicap Cincinnati Bengals 26.4, Cleveland Browns 16.9 (market Cincinnati Bengals 24.6, Cleveland Browns 17.8). Blended at the playbook weight, our side number is 5.2 against Wagerhouse's 6.5; win chance 55.6% against 52.4% needed. |
| Detroit Lions team total under 30.5 (-105) | Detroit Lions at Atlanta Falcons | B | tracked, not sent | Detroit Lions team total under 30 | Sun 11:00 AM | our handicap Detroit Lions 27.7, Atlanta Falcons 23.1 (market Detroit Lions 30.6, Atlanta Falcons 24.1). Blended at the playbook weight, our team total number is 29.3 against Wagerhouse's 30.5; win chance 55.4% against 51.2% needed. |
| Over 36 (-110) | Miami Dolphins at Denver Broncos | B | tracked, not sent | Over 36.5 | Sun 2:05 PM | our handicap Miami Dolphins 16.5, Denver Broncos 23.6 (market Miami Dolphins 10.0, Denver Broncos 26.5). Blended at the playbook weight, our total number is 37.8 against Wagerhouse's 36; win chance 55.9% against 52.4% needed. |
| Minnesota Vikings team total under 26.5 (-105) | Carolina Panthers at Minnesota Vikings | B | tracked, not sent | Minnesota Vikings team total under 25 | Sun 2:25 PM | our handicap Carolina Panthers 19.8, Minnesota Vikings 22.5 (market Carolina Panthers 18.9, Minnesota Vikings 25.5). Blended at the playbook weight, our team total number is 24.0 against Wagerhouse's 26.5; win chance 60.8% against 51.2% needed. |
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | tracked, not sent | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Dallas Cowboys +7 (-110) | Dallas Cowboys at Seattle Seahawks | +4.6% | -5.9 / -6.8 / -3.3 | CHECK held: The ESPN feed has no quarterback news for Dallas, and Sam Darnold remains Seattle's starter (Curtis Crabtree, Fox 13, ESPN feed Nov 30 16:11 MT), with Drew Lock on injured reserve. The line has barely moved (DraftKings opened Seattle -6.5, Pinnacle -7 now). A web search turned up no dated report for this game that I could trust. I found nothing the market has wrong, so hold. | `401873108|side|away` |
| Arizona Cardinals +4 (-110) | Philadelphia Eagles at Arizona Cardinals | +4.2% | 2.9 / 3.9 / -0.2 | CHECK held: Unchanged from Dec 5. Carson Beck (back) is out and Kedon Slovis starts (Darren Urban, Cardinals site, ESPN feed Dec 4 10:37 and 10:43 MT). The market has had it all week: DraftKings opened Arizona +3.5 and Pinnacle is +4, which prices a first-time starter. Nothing says that is wrong. | `401873104|side|home` |
| New York Giants +7 (+100) | San Francisco 49ers at New York Giants | +3.9% | 6.4 / 7.2 / 4.1 | CHECK held: Brock Purdy has joined the 49ers in New Jersey and will play (Dianna Russini, ESPN feed Dec 5 17:12 MT), after missing the trip for personal reasons. San Francisco moved from a -5.5 DraftKings opener to -7.5 at Pinnacle, so the market prices Purdy playing. Jameis Winston has no designation for the Giants. Nothing says the market has the Giants wrong. Hold. | `401873095|side|home` |
| Over 41.5 (-110) | Washington Commanders at Tennessee Titans | +3.2% | 43.5 / 41.3 / 47.5 | CHECK held: The total fell from a 49.5 DraftKings opener to 41.5 at Pinnacle, a big move. Jayden Daniels and Cam Ward are both active with no note, so it is not a quarterback. The sheet's forecast shows rain (2.9 mm) and 11.8 mph wind, which may explain part of it, and the Commanders' Week 13 report lists guard Sam Cosmi as not practising. The market has clearly moved for something; I could not find a sourced reason it overshot, so hold. | `401873102|total|over` |
| Los Angeles Chargers team total over 17.5 (-105) | Los Angeles Chargers at Tampa Bay Buccaneers | +2.3% | 18.3 / 17.6 / 19.3 | under the minimum edge | `401873101|team_total|away_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Devin Singletary under 14.5 Rush Attempts (Pinnacle -121) | San Francisco 49ers at New York Giants | +4.0% | typical outcome 6 against a line of 14.5; chance over: ours 41%, Pinnacle 48%; out: Cam Skattebo; role down (16% share last two games vs 24%) (+2% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|00-0035250|carries|under|14.5|401873095` |
| Tyler Allgeier under 17.5 Rush Attempts (Pinnacle -103) | Philadelphia Eagles at Arizona Cardinals | +3.5% | typical outcome 11 against a line of 17.5; chance over: ours 46%, Pinnacle 52%; out: Bam Knight (+8% on the projection) | under the minimum edge | `prop|00-0037263|carries|under|17.5|401873104` |
| Roman Wilson over 4.5 Receiving Yards (Pinnacle -101) | Houston Texans at Pittsburgh Steelers | +3.2% | typical outcome 23.8 against a line of 4.5; chance over: ours 53%, Pinnacle 48% | under the minimum edge | `prop|00-0039739|receiving_yards|over|4.5|401873107` |
| Emanuel Wilson over 19.5 Rushing Yards (Pinnacle -112) | Dallas Cowboys at Seattle Seahawks | +3.1% | typical outcome 56.7 against a line of 19.5; chance over: ours 56%, Pinnacle 50%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|19.5|401873108` |
| Justin Jefferson under 6.5 Receptions (Pinnacle +126) | Carolina Panthers at Minnesota Vikings | +2.7% | typical outcome 5 against a line of 6.5; chance over: ours 53%, Pinnacle 58% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873106` |
| Kyle McCord over 14.5 Pass Completions (Pinnacle -115) | Miami Dolphins at Denver Broncos | +2.3% | typical outcome 20 against a line of 14.5; chance over: ours 56%, Pinnacle 51% | under the minimum edge | `prop|00-0040014|completions|over|14.5|401873103` |
| Josh Jacobs under 57.5 Rushing Yards (Pinnacle -112) | Green Bay Packers at New Orleans Saints | +2.2% | typical outcome 31.1 against a line of 57.5; chance over: ours 45%, Pinnacle 50%; listed Questionable (-17% on the projection) | under the minimum edge | `prop|00-0035700|rushing_yards|under|57.5|401873099` |
| Chris Rodriguez Jr. under 13.5 Rush Attempts (Pinnacle -121) | Jacksonville Jaguars at Chicago Bears | +2.2% | typical outcome 8 against a line of 13.5; chance over: ours 43%, Pinnacle 48%; out: Parker Washington, Brenton Strange, Bhayshul Tuten; role up (38% share last two games vs 29%) (+17% on the projection) | under the minimum edge | `prop|00-0038611|carries|under|13.5|401873100` |
| Joe Burrow over 230.5 Passing Yards (Pinnacle +112) | Cincinnati Bengals at Cleveland Browns | +2.0% | typical outcome 265 against a line of 230.5; chance over: ours 49%, Pinnacle 46% | under the minimum edge | `prop|00-0036442|passing_yards|over|230.5|401873097` |
| Devin Singletary under 40.5 Rushing Yards (Pinnacle -110) | San Francisco 49ers at New York Giants | +2.0% | typical outcome 18.4 against a line of 40.5; chance over: ours 46%, Pinnacle 50%; out: Cam Skattebo; role down (16% share last two games vs 24%) (+2% on the projection) | under the minimum edge | `prop|00-0035250|rushing_yards|under|40.5|401873095` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Los Angeles Chargers at Tampa Bay Buccaneers | Los Angeles Chargers +3.1: Engine quarterback value (decisions 0050, 0051): ESPN: "Herbert (concussion) is expected to start Sunday's game against the Buccaneers, Adam Schefter of ESPN re | NO: priced: the news broke 2026-12-01 07:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Los Angeles Chargers at Tampa Bay Buccaneers | total +2.3: Engine quarterback value (decisions 0050, 0051): ESPN: "Herbert (concussion) is expected to start Sunday's game against the Buccaneers, Adam Schefter of ESPN re | NO: priced: the news broke 2026-12-01 07:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| San Francisco 49ers at New York Giants | San Francisco 49ers +2.8: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Active. Brock Purdy is worth 3.6 points over Mac Jones (EPA a dropback +0.138 against +0. | NO: priced: the news broke 2026-11-29 12:57 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| San Francisco 49ers at New York Giants | total +2: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Active. Brock Purdy is worth 3.6 points over Mac Jones (EPA a dropback +0.138 against +0. | NO: priced: the news broke 2026-11-29 12:57 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Green Bay Packers at New Orleans Saints | New Orleans Saints -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Out. Tyler Shough is worth 3.2 points over Spencer Rattler (EPA a dropback -0.018 against | NO: priced: the news broke 2026-11-29 13:02 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Green Bay Packers at New Orleans Saints | total -2.3: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Out. Tyler Shough is worth 3.2 points over Spencer Rattler (EPA a dropback -0.018 against | NO: not applied: the script counts New Orleans Saints's backup quarterback, so its total has the absence already, decision 0056 |
| Detroit Lions at Atlanta Falcons | Atlanta Falcons -1.8: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Michael Penix Jr. is worth 4.2 points over Cooper Rush (EPA a dropback -0.042 aga | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Detroit Lions at Atlanta Falcons | total -1.4: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Michael Penix Jr. is worth 4.2 points over Cooper Rush (EPA a dropback -0.042 aga | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Cincinnati Bengals at Cleveland Browns | Cleveland Browns -2.5: Deshaun Watson was carted off in the fourth quarter of Sunday night's loss to the Raiders (Daniel Oyefusi, ESPN.com, ESPN feed Nov 29 21:23 MT). He is now Out:  | NO: not applied: the research agent marked this game Pass, decision 0044 |
| Cincinnati Bengals at Cleveland Browns | total -2.7: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Deshaun Watson is worth 3.7 points over Shedeur Sanders (EPA a dropback -0.032 ag | NO: priced: the news broke 2026-11-29 21:32 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Buffalo Bills at New England Patriots | New England Patriots -5.4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: priced: the news broke 2026-11-29 12:38 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Buffalo Bills at New England Patriots | total -4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: not applied: the script counts New England Patriots's backup quarterback, so its total has the absence already, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 40 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Washington Commanders -4.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse +4.5, Pinnacle +5.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals -7 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Atlanta Falcons +5.5 (Detroit Lions at Atlanta Falcons) | -110 | Wagerhouse +5.5, Pinnacle +4.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse 47.5, Pinnacle 48.5 |
| Early-week NFL against public ratings | Washington Commanders -4 (Washington Commanders at Tennessee Titans) | -110 | ratings home margin -5.8, Wagerhouse home spread +4 |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers -7 (Los Angeles Chargers at Tampa Bay Buccaneers) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47 (Jacksonville Jaguars at Chicago Bears) | -110 | Wagerhouse 47, Pinnacle 48 |
| Wagerhouse trailing Pinnacle | Under 42.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse 42.5, Pinnacle 41.5 |
| Early-week NFL against public ratings | Jacksonville Jaguars +3.5 (Jacksonville Jaguars at Chicago Bears) | -110 | ratings home margin -0.3, Wagerhouse home spread -3.5 |
| Early-week NFL against public ratings | New Orleans Saints +7 (Green Bay Packers at New Orleans Saints) | -110 | ratings home margin -3.7, Wagerhouse home spread +7 |
| Wagerhouse trailing Pinnacle | San Francisco 49ers -7 (San Francisco 49ers at New York Giants) | -115 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Early-week NFL against public ratings | Tampa Bay Buccaneers -6 (Los Angeles Chargers at Tampa Bay Buccaneers) | -110 | ratings home margin +8.1, Wagerhouse home spread -6 |
| Early-week NFL against public ratings | Detroit Lions -5.5 (Detroit Lions at Atlanta Falcons) | -110 | ratings home margin -7.3, Wagerhouse home spread +5.5 |
| Wagerhouse trailing Pinnacle | Cleveland Browns +7.5 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7.5, Pinnacle +7 (home spread) |
| Wagerhouse trailing Pinnacle | Green Bay Packers -7 (Green Bay Packers at New Orleans Saints) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 35.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +8.5 (Miami Dolphins at Denver Broncos) | -106 | 1st Half spread: ours 7.1 against Pinnacle -8.5 (-106), +4.3% |
| Early-week NFL against public ratings | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | ratings home margin +12.5, Wagerhouse home spread -16.5 |
| Early-week NFL against public ratings | Arizona Cardinals +4.5 (Philadelphia Eagles at Arizona Cardinals) | -110 | ratings home margin -2.7, Wagerhouse home spread +4.5 |
| Wagerhouse trailing Pinnacle | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse -16.5, Pinnacle -15 (home spread) |
| Wagerhouse trailing Pinnacle | Buffalo Bills -9.5 (Buffalo Bills at New England Patriots) | -110 | Wagerhouse +9.5, Pinnacle +10.5 (home spread) |
| Wagerhouse trailing Pinnacle | Carolina Panthers +7 (Carolina Panthers at Minnesota Vikings) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Early-week NFL against public ratings | New England Patriots +10 (Buffalo Bills at New England Patriots) | -120 | ratings home margin -5.1, Wagerhouse home spread +10 |
| Early-week NFL against public ratings | Carolina Panthers +7 (Carolina Panthers at Minnesota Vikings) | -110 | ratings home margin +5.4, Wagerhouse home spread -7 |
| Early-week NFL against public ratings | Pittsburgh Steelers +2.5 (Houston Texans at Pittsburgh Steelers) | -110 | ratings home margin +1.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
