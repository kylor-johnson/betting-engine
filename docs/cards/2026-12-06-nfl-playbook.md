# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 8-5-0, +1.33 units at the grade's size (+0.86 staked), closing-line value +1.9% win chance; 8 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 36 (-110) | Miami Dolphins at Denver Broncos | B | tracked, not sent | Over 36.5 | Sun 2:05 PM | our handicap Miami Dolphins 16.5, Denver Broncos 23.6 (market Miami Dolphins 10.0, Denver Broncos 26.5). Blended at the playbook weight, our total number is 37.8 against Wagerhouse's 36; win chance 55.9% against 52.4% needed. |
| Minnesota Vikings team total under 26.5 (-105) | Carolina Panthers at Minnesota Vikings | B | tracked, not sent | Minnesota Vikings team total under 25 | Sun 2:25 PM | our handicap Carolina Panthers 19.8, Minnesota Vikings 22.5 (market Carolina Panthers 18.9, Minnesota Vikings 25.5). Blended at the playbook weight, our team total number is 24.0 against Wagerhouse's 26.5; win chance 60.8% against 51.2% needed. |
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | tracked, not sent | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Dallas Cowboys +7 (-110) | Dallas Cowboys at Seattle Seahawks | +4.6% | -5.9 / -6.8 / -3.3 | CHECK held: The ESPN feed has no quarterback news for Dallas, and Sam Darnold remains Seattle's starter (Curtis Crabtree, Fox 13, ESPN feed Nov 30 16:11 MT), with Drew Lock on injured reserve. The line has barely moved (DraftKings opened Seattle -6.5, Pinnacle -7 now). A web search turned up no dated report for this game that I could trust. I found nothing the market has wrong, so hold. | `401873108|side|away` |
| Arizona Cardinals +4 (-110) | Philadelphia Eagles at Arizona Cardinals | +3.8% | 2.9 / 4.0 / -0.2 | CHECK held: Unchanged from Dec 5. Carson Beck (back) is out and Kedon Slovis starts (Darren Urban, Cardinals site, ESPN feed Dec 4 10:37 and 10:43 MT). The market has had it all week: DraftKings opened Arizona +3.5 and Pinnacle is +4, which prices a first-time starter. Nothing says that is wrong. | `401873104|side|home` |
| New England Patriots team total over 17.5 (-105) | Buffalo Bills at New England Patriots | +2.4% | 18.3 / 17.7 / 19.1 | under the minimum edge | `401873105|team_total|home_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Tyler Allgeier under 17.5 Rush Attempts (Pinnacle +108) | Philadelphia Eagles at Arizona Cardinals | +3.9% | typical outcome 11 against a line of 17.5; chance over: ours 48%, Pinnacle 54%; out: Bam Knight (+8% on the projection) | under the minimum edge | `prop|00-0037263|carries|under|17.5|401873104` |
| Roman Wilson over 4.5 Receiving Yards (Pinnacle -101) | Houston Texans at Pittsburgh Steelers | +3.4% | typical outcome 24.5 against a line of 4.5; chance over: ours 54%, Pinnacle 48% | under the minimum edge | `prop|00-0039739|receiving_yards|over|4.5|401873107` |
| Emanuel Wilson over 19.5 Rushing Yards (Pinnacle -112) | Dallas Cowboys at Seattle Seahawks | +3.1% | typical outcome 56.7 against a line of 19.5; chance over: ours 56%, Pinnacle 50%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|19.5|401873108` |
| Justin Jefferson under 6.5 Receptions (Pinnacle +126) | Carolina Panthers at Minnesota Vikings | +2.7% | typical outcome 5 against a line of 6.5; chance over: ours 53%, Pinnacle 58% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873106` |
| Kyle McCord over 14.5 Pass Completions (Pinnacle -115) | Miami Dolphins at Denver Broncos | +2.3% | typical outcome 20 against a line of 14.5; chance over: ours 56%, Pinnacle 51% | under the minimum edge | `prop|00-0040014|completions|over|14.5|401873103` |
| C.J. Stroud over 1.5 Touchdown Passes (Pinnacle +210) | Houston Texans at Pittsburgh Steelers | +2.3% | typical outcome 2 against a line of 1.5; chance over: ours 35%, Pinnacle 31% | under the minimum edge | `prop|00-0039163|passing_tds|over|1.5|401873107` |
| Justin Jefferson under 82.5 Receiving Yards (Pinnacle -103) | Carolina Panthers at Minnesota Vikings | +2.0% | typical outcome 54.3 against a line of 82.5; chance over: ours 47%, Pinnacle 52% | under the minimum edge | `prop|00-0036322|receiving_yards|under|82.5|401873106` |
| Zach Charbonnet under 0.5 Touchdowns (Pinnacle +148) | Dallas Cowboys at Seattle Seahawks | +1.8% | typical outcome 0 against a line of 0.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0039165|tds|under|0.5|401873108` |
| Woody Marks over 8.5 Rush Attempts (Pinnacle +106) | Houston Texans at Pittsburgh Steelers | +1.8% | typical outcome 11 against a line of 8.5; chance over: ours 50%, Pinnacle 46%; role down (38% share last two games vs 48%) (-5% on the projection) | under the minimum edge | `prop|00-0040583|carries|over|8.5|401873107` |
| Jonah Coleman under 19.5 Rush Attempts (Pinnacle -117) | Miami Dolphins at Denver Broncos | +1.8% | typical outcome 15 against a line of 19.5; chance over: ours 44%, Pinnacle 48%; role up (64% share last two games vs 47%) (+8% on the projection) | under the minimum edge | `prop|00-0041496|carries|under|19.5|401873103` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Buffalo Bills at New England Patriots | New England Patriots -5.4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: priced: the news broke 2026-11-29 12:38 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Buffalo Bills at New England Patriots | total -4: Engine quarterback value (decisions 0050, 0051): a reporter: "Patriots declared CB Carlton Davis, DT Joshua Farmer, OG Walter Rouse, QB Drake Maye, OT Dametriou | NO: not applied: the script counts New England Patriots's backup quarterback, so its total has the absence already, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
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
| NFL derivatives (halves, team totals) | Pittsburgh Steelers team total over 19.5 (Houston Texans at Pittsburgh Steelers) | +126 | Game home team total: ours 19.2 against Pinnacle 19.5 (+126), +4.2% |
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
