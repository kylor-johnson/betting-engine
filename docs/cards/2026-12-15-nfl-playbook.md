# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-14-1, +1.08 units at the grade's size (+0.36 staked), closing-line value +0.5% win chance; 3 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Buffalo Bills -2.5 (-110) | Chicago Bears at Buffalo Bills | B | tracked, not sent | Buffalo Bills -2.5 | Sat 6:20 PM | our handicap Chicago Bears 24.5, Buffalo Bills 28.7 (market Chicago Bears 25.8, Buffalo Bills 28.6). Blended at the playbook weight, our side number is -3.1 against Wagerhouse's -2.5; win chance 55.6% against 52.4% needed. |
| Over 39.5 (-110) | Cleveland Browns at New York Giants | B | tracked, not sent | Over 39.5 | Sun 11:00 AM | our handicap Cleveland Browns 20.0, New York Giants 23.4 (market Cleveland Browns 18.5, New York Giants 21.0). Blended at the playbook weight, our total number is 40.8 against Wagerhouse's 39.5; win chance 55.5% against 52.4% needed. |
| Over 43 (-110) | Miami Dolphins at Green Bay Packers | B | tracked, not sent | Over 43 | Sun 11:00 AM | our handicap Miami Dolphins 19.5, Green Bay Packers 27.7 (market Miami Dolphins 15.0, Green Bay Packers 28.5). Blended at the playbook weight, our total number is 44.8 against Wagerhouse's 43; win chance 55.8% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| New England Patriots +11 (-110) | New England Patriots at Kansas City Chiefs | +9.7% | -7.0 / -10.4 / 3.0 | CHECK held: Nothing new since yesterday's hold. Maye (fibula) stays out (Vrabel, Doug Kyed, Boston Herald, ESPN feed Dec 14 07:23 MT); DeVito (ribs) is Questionable with Vrabel saying "I would imagine he'll be out there". Mahomes (left hamstring) is tagged Questionable, but he said after Sunday's loss he expects to play Monday (Rapoport, ESPN feed Dec 14 06:47 MT; RotoBaller, Dec 13), and no Reid update or practice report exists yet. Tag and words disagree: the engine's 44% chance he sits comes from the tag, while Pinnacle -10.5 (posted since yesterday) assumes he plays. Nothing published says the market is wrong; hold. | `401873139|side|away` |
| Over 42.5 (-110) | Miami Dolphins at Green Bay Packers | +4.1% | 44.3 / 42.5 / 47.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873133|total|over` |
| Over 39 (-110) | Baltimore Ravens at Pittsburgh Steelers | +3.5% | 40.6 / 38.8 / 43.8 | CHECK held: 08:15 MT run, new CHECK row. The script alone is far above the market because its season play-by-play still carries Pittsburgh's Aaron Rodgers games; the Steelers benched Rodgers for Mason Rudolph before the Week 12 Denver game and released him (announced Nov 25, Steelers.com and wire reports), and Rudolph has started the three games since, the last a 27-9 loss at Jacksonville on Monday (ESPN feed, Dec 15 05:22 MT). Baltimore is on Jacoby Brissett with Lamar Jackson on injured reserve (ESPN feed, Dec 12). Pittsburgh's last-four offense is #29 in EPA a play and #32 in touchdowns a drive, which the market has. DraftKings opened 38.5 and Pinnacle is 39 with an 8.7 mph forecast; no Week 15 injury report or new quarterback news exists yet. Nothing says the market is wrong; hold. | `401873128|total|over` |
| Over 43.5 (-110) | New York Jets at Arizona Cardinals | +3.1% | 45.4 / 43.5 / 49.0 | CHECK held: 19:03 MT run, new CHECK row. The script alone is well above the market on this total; it cannot tell who starts for Arizona. Carson Beck (back) is Questionable with no blurb or practice report (ESPN Cardinals injury page, Dec 15), the Week 15 depth chart lists him over Kedon Slovis (SI.com, undated) and LaFleur next speaks Wednesday; the Jets list no quarterback injury (ESPN Jets page). DraftKings opened 44.5 and Pinnacle is 43.5, while Pinnacle's spread went from Arizona +3.5 this morning to +4.5 with no story I could find behind it. Nothing found says the market is wrong; hold. | `401873135|total|over` |
| Los Angeles Chargers +11 (-110) | San Francisco 49ers at Los Angeles Chargers | +3.0% | 8.9 / 9.8 / 6.2 | CHECK held: 19:03 MT run, new CHECK row (Chargers +11, Thursday night). Justin Herbert and Brock Purdy are not on either injury page. Chargers: Kimani Vidal (knee) doubtful and not practicing Tuesday (Alex Insdorf, BoltBeat), Njoku and Tre Harris limited, Derwin James designated to return from IR Monday. 49ers: Mac Jones (backup, ankle), Deebo Samuel and Mike Evans limited Tuesday (Barrows, The Athletic), Lenoir MCL sprain (Shanahan, Tuesday). The line has already come toward the Chargers (DraftKings opened +12.5, Pinnacle +11.5 now). Chargers' offense is 1.71 points a drive against San Francisco's 3.07 on the sheet, which the market prices; nothing says it is wrong. Hold. | `401873124|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ladd McConkey under 4.5 Receptions (Pinnacle +116) | San Francisco 49ers at Los Angeles Chargers | +0.9% | typical outcome 3 against a line of 4.5; chance over: ours 53%, Pinnacle 57%; out: Tre Harris (Questionable, DNP; 58% of such players sit), David Njoku (Questionable, LP; 33% of such players sit) (+2% on the projection) | under the minimum edge | `prop|00-0039915|receptions|under|4.5|401873124` |
| Emanuel Wilson over 30.5 Rushing Yards (Pinnacle -114) | Seattle Seahawks at Philadelphia Eagles | +0.5% | typical outcome 51.9 against a line of 30.5; chance over: ours 54%, Pinnacle 50%; role down (34% share last two games vs 43%) (-6% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|30.5|401873125` |
| Zach Charbonnet under 17.5 Rush Attempts (Pinnacle +127) | Seattle Seahawks at Philadelphia Eagles | -0.0% | typical outcome 16 against a line of 17.5; chance over: ours 56%, Pinnacle 59%; role up (58% share last two games vs 47%) (+5% on the projection) | under the minimum edge | `prop|00-0039165|carries|under|17.5|401873125` |
| David Njoku under 2.5 Receptions (Pinnacle +103) | San Francisco 49ers at Los Angeles Chargers | -0.3% | typical outcome 2 against a line of 2.5; chance over: ours 51%, Pinnacle 54%; out: Tre Harris (Questionable, DNP; 58% of such players sit), David Njoku (Questionable, LP; 33% of such players sit); listed Questionable (-13% on the projection) | under the minimum edge | `prop|00-0033885|receptions|under|2.5|401873124` |
| Keenan Allen over 27.5 Receiving Yards (Pinnacle -123) | San Francisco 49ers at Los Angeles Chargers | -0.3% | typical outcome 47 against a line of 27.5; chance over: ours 55%, Pinnacle 52% | under the minimum edge | `prop|00-0030279|receiving_yards|over|27.5|401873124` |
| Saquon Barkley under 13.5 Rush Attempts (Pinnacle -106) | Seattle Seahawks at Philadelphia Eagles | -0.4% | typical outcome 11 against a line of 13.5; chance over: ours 49%, Pinnacle 52%; role up (60% share last two games vs 49%) (+5% on the projection) | under the minimum edge | `prop|00-0034844|carries|under|13.5|401873125` |
| Mike Evans under 3.5 Receptions (Pinnacle +116) | San Francisco 49ers at Los Angeles Chargers | -0.5% | typical outcome 3 against a line of 3.5; chance over: ours 54%, Pinnacle 57%; out: Deebo Samuel Sr. (Questionable, LP; 33% of such players sit), Mike Evans (Questionable, LP; 33% of such players sit); listed Questionable (-14% on the projection) | under the minimum edge | `prop|00-0031408|receptions|under|3.5|401873124` |
| Keenan Allen over 2.5 Receptions (Pinnacle -158) | San Francisco 49ers at Los Angeles Chargers | -0.9% | typical outcome 4 against a line of 2.5; chance over: ours 60%, Pinnacle 57%; out: Deebo Samuel Sr. (Questionable, LP; 33% of such players sit), Mike Evans (Questionable, LP; 33% of such players sit) (+2% on the projection) | under the minimum edge | `prop|00-0030279|receptions|over|2.5|401873124` |
| Kaelon Black under 7.5 Rush Attempts (Pinnacle -114) | San Francisco 49ers at Los Angeles Chargers | -1.2% | typical outcome 6 against a line of 7.5; chance over: ours 48%, Pinnacle 50%; role down (20% share last two games vs 26%) (-5% on the projection) | under the minimum edge | `prop|00-0041052|carries|under|7.5|401873124` |
| DJ Moore under 61.5 Receiving Yards (Pinnacle -114) | Chicago Bears at Buffalo Bills | -1.2% | typical outcome 48.1 against a line of 61.5; chance over: ours 48%, Pinnacle 50% | under the minimum edge | `prop|00-0034827|receiving_yards|under|61.5|401873126` |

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
| Early-week NFL against public ratings | Detroit Lions +3.5 (Detroit Lions at Minnesota Vikings) | -110 | ratings home margin +1.6, Wagerhouse home spread -3.5 |
| Wagerhouse trailing Pinnacle | Over 45 (Detroit Lions at Minnesota Vikings) | -110 | Wagerhouse 45, Pinnacle 46 |
| NFL derivatives (halves, team totals) | 1st Half New England Patriots +6.5 (New England Patriots at Kansas City Chiefs) | -103 | 1st Half spread: ours 4.5 against Pinnacle -6.5 (-103), +7.3% |
| Early-week NFL against public ratings | New England Patriots +11 (New England Patriots at Kansas City Chiefs) | -110 | ratings home margin +6.5, Wagerhouse home spread -11 |
