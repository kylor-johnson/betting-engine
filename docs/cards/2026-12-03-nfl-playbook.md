# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-5-0, +0.86 units at the grade's size (+0.86 staked), closing-line value +2.0% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Jacksonville Jaguars +3.5 (-110) | Jacksonville Jaguars at Chicago Bears | B | tracked, not sent | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.0, Chicago Bears 24.3 (market Jacksonville Jaguars 21.7, Chicago Bears 24.9). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3.5; win chance 60.2% against 52.4% needed. |
| Jacksonville Jaguars +3 (-110) | Jacksonville Jaguars at Chicago Bears | B | $25 | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.3, Chicago Bears 24.6 (market Jacksonville Jaguars 21.3, Chicago Bears 24.5). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3; win chance 55.9% against 52.4% needed. |
| Cleveland Browns +6.5 (-110) | Cincinnati Bengals at Cleveland Browns | B | tracked, not sent | Cleveland Browns +6.5 | Sun 11:00 AM | our handicap Cincinnati Bengals 26.4, Cleveland Browns 16.9 (market Cincinnati Bengals 24.6, Cleveland Browns 17.8). Blended at the playbook weight, our side number is 5.2 against Wagerhouse's 6.5; win chance 55.6% against 52.4% needed. |
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | tracked, not sent | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Carolina Panthers +7 (-110) | Carolina Panthers at Minnesota Vikings | +4.7% | -5.9 / -7.0 / -2.7 | CHECK held: I checked both quarterbacks and found no news the market is missing. Bryce Young is active after a 304-yard game Monday night (ESPN feed Nov 30 22:13 MT). Kirk Cousins started and won Sunday and remains the Vikings' starter; Kyler Murray is healthy but the backup, and the engine already prices his small value. Nothing found is a hold. | `401873106|side|away` |
| Los Angeles Rams team total over 20.5 (-125) | Kansas City Chiefs at Los Angeles Rams | +4.6% | 22.9 / 21.1 / 25.5 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873096|team_total|home_over` |
| Miami Dolphins +16.5 (-110) | Miami Dolphins at Denver Broncos | +4.3% | -14.1 / -16.5 / -7.0 | CHECK held: I checked both quarterbacks. Malik Willis is on injured reserve (groin/core), and Jeff Hafley said Monday he is "not sure" Willis will be ready when eligible after Week 13 (C. Isaiah Smalls II, Miami Herald, ESPN feed Nov 30 10:26 MT). Kyle McCord started Sunday's 23-12 loss to the Jets. Bo Nix is active with no note. If the model is pricing Miami with its usual starter, that is the gap. The market's Denver number prices McCord, and I found nothing that says it is wrong. | `401873103|side|away` |
| Over 46 (-110) | San Francisco 49ers at New York Giants | +3.9% | 47.9 / 46.4 / 50.8 | CHECK held: This run's trigger is on this game, but it does not touch the Giants' starter: Jameis Winston, newly listed Questionable with no detail (ESPN feed Dec 2 05:59 MT), is a backup behind J.J. McCarthy, who is Active after Sunday's win over the Colts. On the 49ers side Brock Purdy is still Questionable and the team will decide Wednesday whether he practices (Matt Barrows, The Athletic, ESPN feed Nov 30 14:19 MT); Mac Jones started Sunday. The market's 46 prices Jones with a chance of Purdy. Nothing says it is wrong. Update 12:34 MT: Purdy will practice Wednesday in a limited capacity (Matt Maiocco, NBC Sports Bay Area, ESPN feed Dec 2 12:27 MT) and Jones is expected to be limited too (ESPN feed Dec 2 12:30 MT). Still unresolved, and the engine prices Purdy's chance itself. | `401873095|total|over` |
| Arizona Cardinals +4.5 (-110) | Philadelphia Eagles at Arizona Cardinals | +3.7% | 3.2 / 4.3 / -0.2 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873104|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Emmett Johnson over 5.5 Rush Attempts (Pinnacle -131) | Kansas City Chiefs at Los Angeles Rams | +3.2% | typical outcome 13 against a line of 5.5; chance over: ours 60%, Pinnacle 54%; role up (80% share last two games vs 36%) (+19% on the projection) | under the minimum edge | `prop|00-0041013|carries|over|5.5|401873096` |
| Konata Mumpfield under 3.5 Receptions (Pinnacle -115) | Kansas City Chiefs at Los Angeles Rams | +2.8% | typical outcome 2 against a line of 3.5; chance over: ours 44%, Pinnacle 49% | under the minimum edge | `prop|00-0040590|receptions|under|3.5|401873096` |
| Emmett Johnson over 0.5 Touchdowns (Pinnacle +298) | Kansas City Chiefs at Los Angeles Rams | +2.0% | typical outcome 0 against a line of 0.5; chance over: ours 27%, Pinnacle 24% | under the minimum edge | `prop|00-0041013|tds|over|0.5|401873096` |
| Konata Mumpfield under 44.5 Receiving Yards (Pinnacle -111) | Kansas City Chiefs at Los Angeles Rams | +1.9% | typical outcome 20.3 against a line of 44.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|00-0040590|receiving_yards|under|44.5|401873096` |
| Emmett Johnson over 21.5 Rushing Yards (Pinnacle -110) | Kansas City Chiefs at Los Angeles Rams | +1.8% | typical outcome 41.5 against a line of 21.5; chance over: ours 54%, Pinnacle 50%; role up (80% share last two games vs 36%) (+19% on the projection) | under the minimum edge | `prop|00-0041013|rushing_yards|over|21.5|401873096` |
| Kyle McCord over 15.5 Pass Completions (Pinnacle +102) | Miami Dolphins at Denver Broncos | +1.3% | typical outcome 20 against a line of 15.5; chance over: ours 51%, Pinnacle 46% | under the minimum edge | `prop|00-0040014|completions|over|15.5|401873103` |
| Jonah Coleman under 76.5 Rushing Yards (Pinnacle -114) | Miami Dolphins at Denver Broncos | +0.9% | typical outcome 51.2 against a line of 76.5; chance over: ours 46%, Pinnacle 50%; role up (64% share last two games vs 47%) (+8% on the projection) | under the minimum edge | `prop|00-0041496|rushing_yards|under|76.5|401873103` |
| David Montgomery under 45.5 Rushing Yards (Pinnacle -115) | Houston Texans at Pittsburgh Steelers | +0.7% | typical outcome 23.1 against a line of 45.5; chance over: ours 46%, Pinnacle 50%; role up (60% share last two games vs 44%); listed Questionable (-8% on the projection) | under the minimum edge | `prop|00-0035685|rushing_yards|under|45.5|401873107` |
| Justin Jefferson under 81.5 Receiving Yards (Pinnacle -114) | Carolina Panthers at Minnesota Vikings | +0.4% | typical outcome 54.3 against a line of 81.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|81.5|401873106` |
| Quinshon Judkins over 1.5 Receptions (Pinnacle +116) | Cincinnati Bengals at Cleveland Browns | +0.2% | typical outcome 2 against a line of 1.5; chance over: ours 46%, Pinnacle 43% | under the minimum edge | `prop|00-0040784|receptions|over|1.5|401873097` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Los Angeles Chargers at Tampa Bay Buccaneers | Los Angeles Chargers +1.1: Engine quarterback value (decisions 0050, 0051): Noah Furtado: "Justin Herbert (concussion) will resume practicing on Wednesday.". Justin Herbert is worth 3.1 p | NO: priced: the news broke 2026-11-25 13:18 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Los Angeles Chargers at Tampa Bay Buccaneers | total +0.8: Engine quarterback value (decisions 0050, 0051): Noah Furtado: "Justin Herbert (concussion) will resume practicing on Wednesday.". Justin Herbert is worth 3.1 p | NO: priced: the news broke 2026-11-25 13:18 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| San Francisco 49ers at New York Giants | San Francisco 49ers +1.3: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Questionable. Brock Purdy is worth 3.6 points over Mac Jones (EPA a dropback +0.138 against +0.025 | NO: priced: the news broke 2026-11-25 13:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| San Francisco 49ers at New York Giants | total +0.9: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Questionable. Brock Purdy is worth 3.6 points over Mac Jones (EPA a dropback +0.138 against +0.025 | NO: priced: the news broke 2026-11-25 13:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Green Bay Packers at New Orleans Saints | New Orleans Saints -3.2: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Out. Tyler Shough is worth 3.2 points over Spencer Rattler (EPA a dropback -0.018 against | NO: priced: the news broke 2026-11-29 13:02 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Green Bay Packers at New Orleans Saints | total -2.3: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Out. Tyler Shough is worth 3.2 points over Spencer Rattler (EPA a dropback -0.018 against | NO: not applied: the script counts New Orleans Saints's backup quarterback, so its total has the absence already, decision 0056 |
| Cincinnati Bengals at Cleveland Browns | Cleveland Browns -2.5: Deshaun Watson was carted off in the fourth quarter of Sunday night's loss to the Raiders (Daniel Oyefusi, ESPN.com, ESPN feed Nov 29 21:23 MT). He is now Out:  | NO: not applied: the research agent marked this game Pass, decision 0044 |
| Cincinnati Bengals at Cleveland Browns | total -2.7: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Injured Reserve. Deshaun Watson is worth 3.7 points over Shedeur Sanders (EPA a dropback -0.032 ag | NO: priced: the news broke 2026-11-29 21:32 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Cincinnati Bengals at Cleveland Browns | Cincinnati Bengals -2.3: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle) was listed as a limited participant on Wednesday's practice report, Ben Baby of ESPN.com  | yes: unpriced: Pinnacle has not moved since the news |
| Cincinnati Bengals at Cleveland Browns | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: "Burrow (ankle) was listed as a limited participant on Wednesday's practice report, Ben Baby of ESPN.com  | NO: priced: Pinnacle moved -1.5 of the -1.6 expected; Pinnacle has reacted, and its size beats ours (decision 0051) |
| Buffalo Bills at New England Patriots | New England Patriots -5.4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: priced: the news broke 2026-11-29 12:38 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Buffalo Bills at New England Patriots | total -4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: not applied: the script counts New England Patriots's backup quarterback, so its total has the absence already, decision 0056 |
| Carolina Panthers at Minnesota Vikings | Minnesota Vikings +1.1: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Active. Kyler Murray is worth 1.4 points over Kirk Cousins (EPA a dropback -0.026 against | NO: priced: the news broke 2026-11-27 14:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |
| Carolina Panthers at Minnesota Vikings | total +0.8: Engine quarterback value (decisions 0050, 0051): ESPN: Questionable to Active. Kyler Murray is worth 1.4 points over Kirk Cousins (EPA a dropback -0.026 against | NO: priced: the news broke 2026-11-27 14:02 MT, more than 6 hours ago, so the market has it; the model rates the team with its current starter |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Kansas City Chiefs -1.5 (Kansas City Chiefs at Los Angeles Rams) | -110 | Wagerhouse +1.5, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Los Angeles Rams +2.5 (Kansas City Chiefs at Los Angeles Rams) | -110 | Wagerhouse +2.5, Pinnacle +1.5 (home spread) |
| Early-week NFL against public ratings | Los Angeles Rams +2 (Kansas City Chiefs at Los Angeles Rams) | -110 | ratings home margin +1.9, Wagerhouse home spread +2 |
| Early-week NFL against public ratings | New Orleans Saints +7 (Green Bay Packers at New Orleans Saints) | -110 | ratings home margin -3.7, Wagerhouse home spread +7 |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals -7 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Atlanta Falcons +5.5 (Detroit Lions at Atlanta Falcons) | -110 | Wagerhouse +5.5, Pinnacle +4.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse 47.5, Pinnacle 48.5 |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers -7 (Los Angeles Chargers at Tampa Bay Buccaneers) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Green Bay Packers -7 (Green Bay Packers at New Orleans Saints) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47 (Jacksonville Jaguars at Chicago Bears) | -110 | Wagerhouse 47, Pinnacle 48 |
| Early-week NFL against public ratings | Jacksonville Jaguars +3.5 (Jacksonville Jaguars at Chicago Bears) | -110 | ratings home margin -0.3, Wagerhouse home spread -3.5 |
| Wagerhouse trailing Pinnacle | Cleveland Browns +7.5 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7.5, Pinnacle +7 (home spread) |
| Wagerhouse trailing Pinnacle | Washington Commanders -4.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse +4.5, Pinnacle +5.5 (home spread) |
| Early-week NFL against public ratings | Detroit Lions -5.5 (Detroit Lions at Atlanta Falcons) | -110 | ratings home margin -7.3, Wagerhouse home spread +5.5 |
| Early-week NFL against public ratings | Washington Commanders -4 (Washington Commanders at Tennessee Titans) | -110 | ratings home margin -5.8, Wagerhouse home spread +4 |
| Wagerhouse trailing Pinnacle | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse -16.5, Pinnacle -15 (home spread) |
| Early-week NFL against public ratings | Arizona Cardinals +4.5 (Philadelphia Eagles at Arizona Cardinals) | -110 | ratings home margin -2.7, Wagerhouse home spread +4.5 |
| Early-week NFL against public ratings | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | ratings home margin +12.5, Wagerhouse home spread -16.5 |
| Wagerhouse trailing Pinnacle | Over 35.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +8.5 (Miami Dolphins at Denver Broncos) | -106 | 1st Half spread: ours 7.1 against Pinnacle -8.5 (-106), +4.3% |
| Early-week NFL against public ratings | New England Patriots +10 (Buffalo Bills at New England Patriots) | -120 | ratings home margin -5.1, Wagerhouse home spread +10 |
| Wagerhouse trailing Pinnacle | Buffalo Bills -9.5 (Buffalo Bills at New England Patriots) | -110 | Wagerhouse +9.5, Pinnacle +10.5 (home spread) |
| Wagerhouse trailing Pinnacle | Carolina Panthers +7 (Carolina Panthers at Minnesota Vikings) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Early-week NFL against public ratings | Carolina Panthers +7 (Carolina Panthers at Minnesota Vikings) | -110 | ratings home margin +5.4, Wagerhouse home spread -7 |
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
| Early-week NFL against public ratings | Pittsburgh Steelers +2.5 (Houston Texans at Pittsburgh Steelers) | -110 | ratings home margin +1.1, Wagerhouse home spread +2.5 |
