# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-14-1, +1.08 units at the grade's size (+0.36 staked), closing-line value +0.5% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Los Angeles Chargers +11 (-110) | San Francisco 49ers at Los Angeles Chargers | B | tracked, not sent | Los Angeles Chargers +10 | Thu 6:15 PM | our handicap San Francisco 49ers 28.6, Los Angeles Chargers 22.4 (market San Francisco 49ers 29.6, Los Angeles Chargers 20.9). Blended at the playbook weight, our side number is 8.1 against Wagerhouse's 11; win chance 57.7% against 52.4% needed. |
| Buffalo Bills -2.5 (-110) | Chicago Bears at Buffalo Bills | B | tracked, not sent | Buffalo Bills -2.5 | Sat 6:20 PM | our handicap Chicago Bears 24.5, Buffalo Bills 28.7 (market Chicago Bears 25.8, Buffalo Bills 28.6). Blended at the playbook weight, our side number is -3.1 against Wagerhouse's -2.5; win chance 55.6% against 52.4% needed. |
| Over 39.5 (-110) | Cleveland Browns at New York Giants | B | tracked, not sent | Over 39.5 | Sun 11:00 AM | our handicap Cleveland Browns 20.0, New York Giants 23.4 (market Cleveland Browns 18.5, New York Giants 21.0). Blended at the playbook weight, our total number is 40.8 against Wagerhouse's 39.5; win chance 55.5% against 52.4% needed. |
| Over 43 (-110) | Miami Dolphins at Green Bay Packers | B | tracked, not sent | Over 43 | Sun 11:00 AM | our handicap Miami Dolphins 19.5, Green Bay Packers 27.7 (market Miami Dolphins 15.0, Green Bay Packers 28.5). Blended at the playbook weight, our total number is 44.8 against Wagerhouse's 43; win chance 55.8% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| New England Patriots +11 (-110) | New England Patriots at Kansas City Chiefs | +10.2% | -7.0 / -10.3 / 3.0 | CHECK held: Nothing new since last night. Maye (fibula) stays out (Vrabel, Doug Kyed, ESPN feed Dec 14 07:23 MT); DeVito (rib) did not take part in Tuesday's bonus practice (Mark Daniels, MassLive, ESPN feed Dec 15 10:14 MT), and Behren Morton could start (Rapoport, ESPN feed). Mahomes (left hamstring) is tagged Questionable but said he expects to play Monday (Rapoport, ESPN feed Dec 14 06:47 MT) and Reid was upbeat Monday ("doing good there"); no practice report yet. The engine's sit chance comes from the tag while Pinnacle -10.5 assumes he plays; nothing published says he will not. Hold. | `401873139|side|away` |
| Over 39.5 (-110) | Baltimore Ravens at Pittsburgh Steelers | +4.9% | 41.4 / 39.9 / 44.1 | CHECK held: Unchanged from yesterday. The script's season play-by-play still carries Pittsburgh's Aaron Rodgers games; Mason Rudolph has started since the Week 12 benching (last start a 27-9 loss at Jacksonville, ESPN feed Dec 15 05:22 MT), and Baltimore is on Jacoby Brissett with Lamar Jackson on IR (Jackson not ruled out for the season, Jamison Hensley, ESPN feed Dec 15 18:44 MT, no return set). No Week 15 injury report yet. The market has both quarterback situations; hold. | `401873128|total|over` |
| Arizona Cardinals +4.5 (-110) | New York Jets at Arizona Cardinals | +4.0% | 3.1 / 4.9 / -2.0 | CHECK held: Nothing new since yesterday. Carson Beck (back) is still Questionable with no blurb (ESPN feed Dec 15 05:03 MT); LaFleur said Monday Beck should return after the bye but did not commit to him over Kedon Slovis, and he next speaks Wednesday. Beck's return was public before the line, so the number already assumes a real chance he plays. The gap is the script liking Arizona; hold. | `401873135|side|home` |
| Over 42.5 (-110) | Miami Dolphins at Green Bay Packers | +3.7% | 44.2 / 42.5 / 47.3 | CHECK held: New CHECK row. The script alone is well above the market mainly on Miami's points, and it cannot tell who starts for Miami. Malik Willis (groin, on IR) had his practice window opened last week and turned in three limited practices; Hafley said Monday he will be evaluated over the next few days before a decision on the Packers game (Marcel Louis-Jacques, ESPN feed Dec 14 10:49 MT; Rotowire "status remains TBD"). Kyle McCord started the last game. DraftKings opened 42.5 and Pinnacle is still 42.5 and Green Bay -13.5, so the number already carries the public chance Willis returns. Miami's offense is #32 in points a drive over the last four (sheet), and the forecast is 11 mph at 38 degrees. Nothing says the market is wrong; hold until Willis's status is decided. | `401873133|total|over` |
| Detroit Lions +4 (-110) | Detroit Lions at Minnesota Vikings | +3.3% | -3.1 / -4.0 / -0.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873138|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ladd McConkey under 4.5 Receptions (Pinnacle +116) | San Francisco 49ers at Los Angeles Chargers | +1.1% | typical outcome 3 against a line of 4.5; chance over: ours 53%, Pinnacle 57%; out: Tre Harris (Questionable, LP; 33% of such players sit), David Njoku (Questionable, LP; 33% of such players sit) (+1% on the projection) | under the minimum edge | `prop|00-0039915|receptions|under|4.5|401873124` |
| Kyle Monangai over 9.5 Rush Attempts (Pinnacle -120) | Chicago Bears at Buffalo Bills | +0.9% | typical outcome 14 against a line of 9.5; chance over: ours 55%, Pinnacle 51%; role up (56% share last two games vs 40%) (+9% on the projection) | under the minimum edge | `prop|00-0040236|carries|over|9.5|401873126` |
| Emanuel Wilson over 32.5 Rushing Yards (Pinnacle -114) | Seattle Seahawks at Philadelphia Eagles | +0.1% | typical outcome 51.9 against a line of 32.5; chance over: ours 53%, Pinnacle 50%; role down (34% share last two games vs 43%) (-6% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|32.5|401873125` |
| Keenan Allen over 29.5 Receiving Yards (Pinnacle -114) | San Francisco 49ers at Los Angeles Chargers | -0.1% | typical outcome 47 against a line of 29.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0030279|receiving_yards|over|29.5|401873124` |
| D'Andre Swift over 11.5 Rush Attempts (Pinnacle +100) | Chicago Bears at Buffalo Bills | -0.4% | typical outcome 14 against a line of 11.5; chance over: ours 50%, Pinnacle 47%; role down (41% share last two games vs 49%) (-4% on the projection) | under the minimum edge | `prop|00-0036275|carries|over|11.5|401873126` |
| David Njoku under 2.5 Receptions (Pinnacle +103) | San Francisco 49ers at Los Angeles Chargers | -0.4% | typical outcome 2 against a line of 2.5; chance over: ours 51%, Pinnacle 54%; out: Tre Harris (Questionable, LP; 33% of such players sit), David Njoku (Questionable, LP; 33% of such players sit); listed Questionable (-14% on the projection) | under the minimum edge | `prop|00-0033885|receptions|under|2.5|401873124` |
| Mike Evans under 3.5 Receptions (Pinnacle +116) | San Francisco 49ers at Los Angeles Chargers | -0.4% | typical outcome 3 against a line of 3.5; chance over: ours 54%, Pinnacle 57%; out: Deebo Samuel Sr. (Questionable, LP; 33% of such players sit), Mike Evans (Questionable, DNP; 58% of such players sit); listed Questionable (-13% on the projection) | under the minimum edge | `prop|00-0031408|receptions|under|3.5|401873124` |
| DeVonta Smith over 0.5 Touchdowns (Pinnacle +300) | Seattle Seahawks at Philadelphia Eagles | -0.5% | typical outcome 0 against a line of 0.5; chance over: ours 24%, Pinnacle 23% | under the minimum edge | `prop|00-0036912|tds|over|0.5|401873125` |
| Kalif Raymond under 31.5 Receiving Yards (Pinnacle -114) | Chicago Bears at Buffalo Bills | -0.6% | typical outcome 20.2 against a line of 31.5; chance over: ours 47%, Pinnacle 50% | under the minimum edge | `prop|00-0032464|receiving_yards|under|31.5|401873126` |
| Christian McCaffrey under 0.5 Touchdowns (Pinnacle +200) | San Francisco 49ers at Los Angeles Chargers | -0.6% | typical outcome 1 against a line of 0.5; chance over: ours 67%, Pinnacle 69% | under the minimum edge | `prop|00-0033280|tds|under|0.5|401873124` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Jacksonville Jaguars at Houston Texans | Jacksonville Jaguars -2.6: Engine quarterback value (decisions 0050, 0051): ESPN: "The Jaguars announced following Monday's 27-9 win over Pittsburgh that Lawrence is in concussion protoco | NO: priced: the news broke 2026-12-15 06:57 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Jacksonville Jaguars at Houston Texans | total -2: Engine quarterback value (decisions 0050, 0051): ESPN: "The Jaguars announced following Monday's 27-9 win over Pittsburgh that Lawrence is in concussion protoco | NO: not applied: the script counts Jacksonville Jaguars's backup quarterback, so its total has the absence already, decision 0056 |
| New England Patriots at Kansas City Chiefs | Kansas City Chiefs -2.8: Engine quarterback value (decisions 0050, 0051): ESPN: not listed to Questionable. Patrick Mahomes is worth 6.4 points over Chris Oladokun (EPA a dropback +0.10 | NO: priced: the news broke 2026-12-13 16:02 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| New England Patriots at Kansas City Chiefs | total -2.1: Engine quarterback value (decisions 0050, 0051): ESPN: not listed to Questionable. Patrick Mahomes is worth 6.4 points over Chris Oladokun (EPA a dropback +0.10 | NO: not applied: the script counts Kansas City Chiefs's backup quarterback, so its total has the absence already, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | San Francisco 49ers -11.5 (San Francisco 49ers at Los Angeles Chargers) | -110 | Wagerhouse +11.5, Pinnacle +13.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 49.5 (San Francisco 49ers at Los Angeles Chargers) | -110 | Wagerhouse 49.5, Pinnacle 50.5 |
| Wagerhouse trailing Pinnacle | Chicago Bears +3 (Chicago Bears at Buffalo Bills) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Tennessee Titans pick (Indianapolis Colts at Tennessee Titans) | -110 | Wagerhouse +0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Indianapolis Colts pick (Indianapolis Colts at Tennessee Titans) | -110 | Wagerhouse +0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Cleveland Browns +3 (Cleveland Browns at New York Giants) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 42.5 (Miami Dolphins at Green Bay Packers) | -110 | Wagerhouse 42.5, Pinnacle 43.5 |
| Early-week NFL against public ratings | Carolina Panthers +3.5 (Cincinnati Bengals at Carolina Panthers) | -110 | ratings home margin -2.0, Wagerhouse home spread +3.5 |
| Early-week NFL against public ratings | Miami Dolphins +13.5 (Miami Dolphins at Green Bay Packers) | -110 | ratings home margin +11.6, Wagerhouse home spread -13.5 |
| Early-week NFL against public ratings | Jacksonville Jaguars +3 (Jacksonville Jaguars at Houston Texans) | +100 | ratings home margin -3.1, Wagerhouse home spread -3 |
| Early-week NFL against public ratings | Pittsburgh Steelers -2.5 (Baltimore Ravens at Pittsburgh Steelers) | -110 | ratings home margin +5.3, Wagerhouse home spread -2.5 |
| Wagerhouse trailing Pinnacle | Houston Texans -3 (Jacksonville Jaguars at Houston Texans) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Wagerhouse trailing Pinnacle | New York Jets -3 (New York Jets at Arizona Cardinals) | -125 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43.5 (New York Jets at Arizona Cardinals) | -110 | Wagerhouse 43.5, Pinnacle 44.5 |
| Early-week NFL against public ratings | Arizona Cardinals +3 (New York Jets at Arizona Cardinals) | +105 | ratings home margin -1.0, Wagerhouse home spread +3 |
| Early-week NFL against public ratings | Los Angeles Rams -3.5 (Dallas Cowboys at Los Angeles Rams) | -110 | ratings home margin +7.7, Wagerhouse home spread -3.5 |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders +7 (Denver Broncos at Las Vegas Raiders) | -110 | Wagerhouse +7, Pinnacle +6.5 (home spread) |
| Early-week NFL against public ratings | Detroit Lions +3.5 (Detroit Lions at Minnesota Vikings) | -110 | ratings home margin +1.6, Wagerhouse home spread -3.5 |
| Wagerhouse trailing Pinnacle | Over 45 (Detroit Lions at Minnesota Vikings) | -110 | Wagerhouse 45, Pinnacle 46 |
| NFL derivatives (halves, team totals) | 1st Half New England Patriots +6.5 (New England Patriots at Kansas City Chiefs) | -103 | 1st Half spread: ours 4.5 against Pinnacle -6.5 (-103), +7.3% |
| Early-week NFL against public ratings | New England Patriots +11 (New England Patriots at Kansas City Chiefs) | -110 | ratings home margin +6.5, Wagerhouse home spread -11 |
