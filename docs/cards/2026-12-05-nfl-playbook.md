# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 8-5-0, +1.33 units at the grade's size (+0.86 staked), closing-line value +1.9% win chance; 5 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Jacksonville Jaguars +3.5 (-110) | Jacksonville Jaguars at Chicago Bears | B | tracked, not sent | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.0, Chicago Bears 24.3 (market Jacksonville Jaguars 21.7, Chicago Bears 24.9). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3.5; win chance 60.2% against 52.4% needed. |
| Jacksonville Jaguars +3 (-110) | Jacksonville Jaguars at Chicago Bears | B | $25 | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.3, Chicago Bears 24.6 (market Jacksonville Jaguars 21.3, Chicago Bears 24.5). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3; win chance 55.9% against 52.4% needed. |
| Cleveland Browns +6.5 (-110) | Cincinnati Bengals at Cleveland Browns | B | tracked, not sent | Cleveland Browns +6.5 | Sun 11:00 AM | our handicap Cincinnati Bengals 26.4, Cleveland Browns 16.9 (market Cincinnati Bengals 24.6, Cleveland Browns 17.8). Blended at the playbook weight, our side number is 5.2 against Wagerhouse's 6.5; win chance 55.6% against 52.4% needed. |
| Over 36 (-110) | Miami Dolphins at Denver Broncos | B | tracked, not sent | Over 36.5 | Sun 2:05 PM | our handicap Miami Dolphins 16.5, Denver Broncos 23.6 (market Miami Dolphins 10.0, Denver Broncos 26.5). Blended at the playbook weight, our total number is 37.8 against Wagerhouse's 36; win chance 55.9% against 52.4% needed. |
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | tracked, not sent | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Miami Dolphins +17 (-110) | Miami Dolphins at Denver Broncos | +4.9% | -14.4 / -16.9 / -7.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873103|side|away` |
| Carolina Panthers +7 (-110) | Carolina Panthers at Minnesota Vikings | +4.5% | -5.9 / -7.0 / -2.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873106|side|away` |
| Dallas Cowboys +7 (-110) | Dallas Cowboys at Seattle Seahawks | +4.2% | -6.0 / -6.9 / -3.3 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873108|side|away` |
| Over 36.5 (-110) | Houston Texans at Pittsburgh Steelers | +3.8% | 38.6 / 36.4 / 42.6 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873107|total|over` |
| Arizona Cardinals +4 (-110) | Philadelphia Eagles at Arizona Cardinals | +3.8% | 2.9 / 4.0 / -0.2 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873104|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Devin Singletary under 14.5 Rush Attempts (Pinnacle -119) | San Francisco 49ers at New York Giants | +3.8% | typical outcome 6 against a line of 14.5; chance over: ours 42%, Pinnacle 49%; out: Cam Skattebo; role down (16% share last two games vs 24%) (+2% on the projection) | under the minimum edge | `prop|00-0035250|carries|under|14.5|401873095` |
| Tyler Allgeier under 17.5 Rush Attempts (Pinnacle -105) | Philadelphia Eagles at Arizona Cardinals | +3.0% | typical outcome 11 against a line of 17.5; chance over: ours 46%, Pinnacle 51%; out: Bam Knight (+8% on the projection) | under the minimum edge | `prop|00-0037263|carries|under|17.5|401873104` |
| Justin Jefferson under 6.5 Receptions (Pinnacle +114) | Carolina Panthers at Minnesota Vikings | +2.0% | typical outcome 5 against a line of 6.5; chance over: ours 51%, Pinnacle 56% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873106` |
| Kyle McCord over 14.5 Pass Completions (Pinnacle -117) | Miami Dolphins at Denver Broncos | +1.9% | typical outcome 20 against a line of 14.5; chance over: ours 56%, Pinnacle 51% | under the minimum edge | `prop|00-0040014|completions|over|14.5|401873103` |
| Josh Jacobs under 57.5 Rushing Yards (Pinnacle -111) | Green Bay Packers at New Orleans Saints | +1.9% | typical outcome 31.5 against a line of 57.5; chance over: ours 46%, Pinnacle 50%; listed Questionable (-17% on the projection) | under the minimum edge | `prop|00-0035700|rushing_yards|under|57.5|401873099` |
| Chris Rodriguez Jr. under 13.5 Rush Attempts (Pinnacle -121) | Jacksonville Jaguars at Chicago Bears | +1.7% | typical outcome 8 against a line of 13.5; chance over: ours 44%, Pinnacle 48%; out: Parker Washington, Bhayshul Tuten, Brenton Strange; role up (38% share last two games vs 29%) (+17% on the projection) | under the minimum edge | `prop|00-0038611|carries|under|13.5|401873100` |
| Jonah Coleman under 76.5 Rushing Yards (Pinnacle -108) | Miami Dolphins at Denver Broncos | +1.7% | typical outcome 49.4 against a line of 76.5; chance over: ours 46%, Pinnacle 51%; role up (64% share last two games vs 47%) (+8% on the projection) | under the minimum edge | `prop|00-0041496|rushing_yards|under|76.5|401873103` |
| Justin Jefferson under 82.5 Receiving Yards (Pinnacle -105) | Carolina Panthers at Minnesota Vikings | +1.5% | typical outcome 54.3 against a line of 82.5; chance over: ours 47%, Pinnacle 51% | under the minimum edge | `prop|00-0036322|receiving_yards|under|82.5|401873106` |
| C.J. Stroud over 1.5 Touchdown Passes (Pinnacle +177) | Houston Texans at Pittsburgh Steelers | +1.4% | typical outcome 2 against a line of 1.5; chance over: ours 37%, Pinnacle 34% | under the minimum edge | `prop|00-0039163|passing_tds|over|1.5|401873107` |
| Woody Marks over 8.5 Rush Attempts (Pinnacle +104) | Houston Texans at Pittsburgh Steelers | +1.4% | typical outcome 11 against a line of 8.5; chance over: ours 50%, Pinnacle 46%; role down (38% share last two games vs 48%) (-5% on the projection) | under the minimum edge | `prop|00-0040583|carries|over|8.5|401873107` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Los Angeles Chargers at Tampa Bay Buccaneers | Los Angeles Chargers +1.6: Engine quarterback value (decisions 0050, 0051): ESPN: "Herbert (concussion) was listed as a full participant in Thursday's practice.". Justin Herbert is worth  | NO: priced: the news broke 2026-11-27 15:13 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Los Angeles Chargers at Tampa Bay Buccaneers | total +1.2: Engine quarterback value (decisions 0050, 0051): ESPN: "Herbert (concussion) was listed as a full participant in Thursday's practice.". Justin Herbert is worth  | NO: priced: the news broke 2026-11-27 15:13 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Los Angeles Chargers at Tampa Bay Buccaneers | Los Angeles Chargers +1.5: Engine quarterback value (decisions 0050, 0051): Adam Schefter: "ESPN’s Adam Schefter reports Chargers QB Justin Herbert (concussion) will start in Week 13 agai | NO: not applied: no Pinnacle read since the news yet, so it cannot be shown unpriced |
| Los Angeles Chargers at Tampa Bay Buccaneers | total +1.1: Engine quarterback value (decisions 0050, 0051): Adam Schefter: "ESPN’s Adam Schefter reports Chargers QB Justin Herbert (concussion) will start in Week 13 agai | NO: not applied: no Pinnacle read since the news yet, so it cannot be shown unpriced |
| San Francisco 49ers at New York Giants | San Francisco 49ers +1.4: Engine quarterback value (decisions 0050, 0051): Nick Wagoner: "Brock Purdy (personal) is questionable for Week 13 against the Giants.". Brock Purdy is worth 3. | NO: priced: the news broke 2026-11-27 15:21 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| San Francisco 49ers at New York Giants | total +1: Engine quarterback value (decisions 0050, 0051): Nick Wagoner: "Brock Purdy (personal) is questionable for Week 13 against the Giants.". Brock Purdy is worth 3. | NO: priced: the news broke 2026-11-27 15:21 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Green Bay Packers at New Orleans Saints | New Orleans Saints -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Out. Tyler Shough is worth 3.2 points over Spencer Rattler (EPA a dropback -0.018 against | NO: priced: the news broke 2026-11-29 13:02 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Green Bay Packers at New Orleans Saints | total -2.3: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Out. Tyler Shough is worth 3.2 points over Spencer Rattler (EPA a dropback -0.018 against | NO: not applied: the script counts New Orleans Saints's backup quarterback, so its total has the absence already, decision 0056 |
| Detroit Lions at Atlanta Falcons | Atlanta Falcons -1.8: Engine quarterback value (decisions 0050, 0051): Adam Schefter: "Michael Penix (back) is questionable to play in Week 13 against the Lions.". Michael Penix Jr.  | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Detroit Lions at Atlanta Falcons | total -1.4: Engine quarterback value (decisions 0050, 0051): Adam Schefter: "Michael Penix (back) is questionable to play in Week 13 against the Lions.". Michael Penix Jr.  | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Cincinnati Bengals at Cleveland Browns | Cleveland Browns -2.5: Deshaun Watson was carted off in the fourth quarter of Sunday night's loss to the Raiders (Daniel Oyefusi, ESPN.com, ESPN feed Nov 29 21:23 MT). He is now Out:  | NO: not applied: the research agent marked this game Pass, decision 0044 |
| Cincinnati Bengals at Cleveland Browns | total -2.7: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Deshaun Watson is worth 3.7 points over Shedeur Sanders (EPA a dropback -0.032 ag | NO: priced: the news broke 2026-11-29 21:32 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Cincinnati Bengals at Cleveland Browns | Cincinnati Bengals -0.5: Engine quarterback value (decisions 0050, 0051): Cincinnati Bengals: "Joe Burrow (ankle) is questionable for Week 13 against the Browns.". Joe Burrow is worth 5 | NO: priced: the news broke 2026-11-29 15:02 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Cincinnati Bengals at Cleveland Browns | total -0.3: Engine quarterback value (decisions 0050, 0051): Cincinnati Bengals: "Joe Burrow (ankle) is questionable for Week 13 against the Browns.". Joe Burrow is worth 5 | NO: priced: the news broke 2026-11-29 15:02 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Buffalo Bills at New England Patriots | New England Patriots -5.4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: priced: the news broke 2026-11-29 12:38 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Buffalo Bills at New England Patriots | total -4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: not applied: the script counts New England Patriots's backup quarterback, so its total has the absence already, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Early-week NFL against public ratings | Washington Commanders -4 (Washington Commanders at Tennessee Titans) | -110 | ratings home margin -5.8, Wagerhouse home spread +4 |
| Wagerhouse trailing Pinnacle | Over 47 (Jacksonville Jaguars at Chicago Bears) | -110 | Wagerhouse 47, Pinnacle 48 |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals -7 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Atlanta Falcons +5.5 (Detroit Lions at Atlanta Falcons) | -110 | Wagerhouse +5.5, Pinnacle +4.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse 47.5, Pinnacle 48.5 |
| Wagerhouse trailing Pinnacle | San Francisco 49ers -7 (San Francisco 49ers at New York Giants) | -115 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers -7 (Los Angeles Chargers at Tampa Bay Buccaneers) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Green Bay Packers -7 (Green Bay Packers at New Orleans Saints) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Early-week NFL against public ratings | Jacksonville Jaguars +3.5 (Jacksonville Jaguars at Chicago Bears) | -110 | ratings home margin -0.3, Wagerhouse home spread -3.5 |
| Early-week NFL against public ratings | New Orleans Saints +7 (Green Bay Packers at New Orleans Saints) | -110 | ratings home margin -3.7, Wagerhouse home spread +7 |
| Wagerhouse trailing Pinnacle | Cleveland Browns +7.5 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7.5, Pinnacle +7 (home spread) |
| Early-week NFL against public ratings | Tampa Bay Buccaneers -6 (Los Angeles Chargers at Tampa Bay Buccaneers) | -110 | ratings home margin +8.1, Wagerhouse home spread -6 |
| Wagerhouse trailing Pinnacle | Washington Commanders -4.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse +4.5, Pinnacle +5.5 (home spread) |
| Early-week NFL against public ratings | Detroit Lions -5.5 (Detroit Lions at Atlanta Falcons) | -110 | ratings home margin -7.3, Wagerhouse home spread +5.5 |
| Wagerhouse trailing Pinnacle | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse -16.5, Pinnacle -15 (home spread) |
| Early-week NFL against public ratings | Arizona Cardinals +4.5 (Philadelphia Eagles at Arizona Cardinals) | -110 | ratings home margin -2.7, Wagerhouse home spread +4.5 |
| Early-week NFL against public ratings | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | ratings home margin +12.5, Wagerhouse home spread -16.5 |
| Wagerhouse trailing Pinnacle | Over 35.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +8.5 (Miami Dolphins at Denver Broncos) | -106 | 1st Half spread: ours 7.1 against Pinnacle -8.5 (-106), +4.3% |
| Early-week NFL against public ratings | New England Patriots +10 (Buffalo Bills at New England Patriots) | -120 | ratings home margin -5.1, Wagerhouse home spread +10 |
| Wagerhouse trailing Pinnacle | Buffalo Bills -9.5 (Buffalo Bills at New England Patriots) | -110 | Wagerhouse +9.5, Pinnacle +10.5 (home spread) |
| Early-week NFL against public ratings | Carolina Panthers +7 (Carolina Panthers at Minnesota Vikings) | -110 | ratings home margin +5.4, Wagerhouse home spread -7 |
| Wagerhouse trailing Pinnacle | Carolina Panthers +7 (Carolina Panthers at Minnesota Vikings) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Early-week NFL against public ratings | Pittsburgh Steelers +2.5 (Houston Texans at Pittsburgh Steelers) | -110 | ratings home margin +1.1, Wagerhouse home spread +2.5 |
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
