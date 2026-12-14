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
| Arizona Cardinals +3 (+105) | New York Jets at Arizona Cardinals | +8.3% | 2.0 / 3.3 / -2.0 | CHECK held: Checked Arizona's and the Jets' quarterbacks on the ESPN feed and searched for Week 15 injury news. Carson Beck is still listed Out (back, Dec 8) and Kedon Slovis is the starter the engine already uses (worth 0.9 points over his backup in qb-value); Geno Smith started for the Jets Sunday. Nothing published says +3 is wrong. The gap is the script liking Arizona, whose defense is #29 in EPA a play and whose turnover margin is -9: context, not a reason. Found nothing; hold. | `401873135|side|home` |
| Pittsburgh Steelers team total over 16.5 (+115) | Pittsburgh Steelers at Jacksonville Jaguars | +7.6% | 17.5 / 15.7 / 20.3 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873123|team_total|away_over` |
| New England Patriots +11 (-110) | New England Patriots at Kansas City Chiefs | +6.3% | -7.5 / -11.0 / 3.0 | CHECK held: The market knows what the script's number does not settle. Vrabel confirmed Maye (fibula) stays out and is "a ways away" (Doug Kyed, Boston Herald, ESPN feed Dec 14 14:23 UTC), and DeVito (ribs) is Questionable though Vrabel "would imagine he'll be out there" (14:17 UTC); Rapoport said Morton could start if DeVito cannot (Dec 13). On the other side, the engine prices Mahomes at a 44% chance to sit on a Questionable tag, but the words say he "vowed" to be ready after tweaking his left hamstring (Rapoport, ESPN feed Dec 14 13:47 UTC). Tag and words disagree; Kansas City -10.5 assumes Mahomes plays. No Pinnacle line yet. Hold. | `401873139|side|away` |
| Detroit Lions +3.5 (-110) | Detroit Lions at Minnesota Vikings | +6.0% | -2.7 / -3.5 / -0.4 | CHECK held: Checked both quarterbacks and searched for Lions and Vikings injury news. Goff played Sunday with no listing; Cousins started Minnesota's Thursday win and is the starter in qb-value. No Week 15 report exists yet and nothing published explains a gap between the script's pick'em and Minnesota -3.5, which opened there at DraftKings. Minnesota comes off a Thursday game with extra rest, which the script does not see. Found nothing that says the market is wrong; hold. | `401873138|side|away` |
| Over 39.5 (-110) | Cleveland Browns at New York Giants | +3.9% | 41.1 / 39.5 / 44.0 | CHECK held: Both quarterbacks are known and priced. Cleveland's Shedeur Sanders started Sunday's win over Atlanta; for the Giants, Jaxson Dart is on injured reserve and Harbaugh said a return for the playoffs would "be a stretch" (Dan Duggan, The Athletic, ESPN feed Dec 11), so J.J. McCarthy starts, as he did in Sunday's 38-10 loss at Seattle. Both are weak passers in qb-value (Sanders -0.090, McCarthy -0.049 EPA a dropback). Nothing published says 39.5 is wrong; hold. | `401873130|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Chris Rodriguez Jr. over 0.5 Touchdowns (Pinnacle +513) | Pittsburgh Steelers at Jacksonville Jaguars | +3.7% | typical outcome 0 against a line of 0.5; chance over: ours 20%, Pinnacle 16% | under the minimum edge | `prop|00-0038611|tds|over|0.5|401873123` |
| Max Hurleman over 8.5 Receiving Yards (Pinnacle +104) | Pittsburgh Steelers at Jacksonville Jaguars | +3.6% | typical outcome 31 against a line of 8.5; chance over: ours 53%, Pinnacle 47% | under the minimum edge | `prop|00-0040618|receiving_yards|over|8.5|401873123` |
| Michael Pittman Jr. over 1.5 Receptions (Pinnacle +116) | Pittsburgh Steelers at Jacksonville Jaguars | +1.9% | typical outcome 3 against a line of 1.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0036252|receptions|over|1.5|401873123` |
| Josh Cameron under 37.5 Receiving Yards (Pinnacle -129) | Pittsburgh Steelers at Jacksonville Jaguars | +0.5% | typical outcome 19.4 against a line of 37.5; chance over: ours 43%, Pinnacle 46% | under the minimum edge | `prop|00-0041100|receiving_yards|under|37.5|401873123` |
| Darnell Washington over 12.5 Receiving Yards (Pinnacle -107) | Pittsburgh Steelers at Jacksonville Jaguars | +0.3% | typical outcome 21.4 against a line of 12.5; chance over: ours 52%, Pinnacle 49% | under the minimum edge | `prop|00-0038558|receiving_yards|over|12.5|401873123` |
| Michael Pittman Jr. over 12.5 Receiving Yards (Pinnacle -110) | Pittsburgh Steelers at Jacksonville Jaguars | +0.3% | typical outcome 20.4 against a line of 12.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0036252|receiving_yards|over|12.5|401873123` |
| Rico Dowdle under 30.5 Rushing Yards (Pinnacle -115) | Pittsburgh Steelers at Jacksonville Jaguars | +0.2% | typical outcome 19.2 against a line of 30.5; chance over: ours 46%, Pinnacle 49%; out: Rico Dowdle (Questionable, DNP; 58% of such players sit); role down (21% share last two games vs 31%); listed Questionable (-18% on the projection) | under the minimum edge | `prop|00-0036139|rushing_yards|under|30.5|401873123` |
| Jakobi Meyers under 4.5 Receptions (Pinnacle +119) | Pittsburgh Steelers at Jacksonville Jaguars | +0.1% | typical outcome 4 against a line of 4.5; chance over: ours 54%, Pinnacle 56% | under the minimum edge | `prop|00-0034960|receptions|under|4.5|401873123` |
| Josh Cameron under 3.5 Receptions (Pinnacle -175) | Pittsburgh Steelers at Jacksonville Jaguars | +0.0% | typical outcome 2 against a line of 3.5; chance over: ours 36%, Pinnacle 39% | under the minimum edge | `prop|00-0041100|receptions|under|3.5|401873123` |
| Germie Bernard over 2.5 Receptions (Pinnacle +108) | Pittsburgh Steelers at Jacksonville Jaguars | -0.0% | typical outcome 3 against a line of 2.5; chance over: ours 48%, Pinnacle 46% | under the minimum edge | `prop|00-0041489|receptions|over|2.5|401873123` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| New England Patriots at Kansas City Chiefs | Kansas City Chiefs -2.8: Engine quarterback value (decisions 0050, 0051): ESPN: not listed to Questionable. Patrick Mahomes is worth 6.4 points over Chris Oladokun (EPA a dropback +0.10 | NO: priced: the news broke 2026-12-13 16:02 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| New England Patriots at Kansas City Chiefs | total -2.1: Engine quarterback value (decisions 0050, 0051): ESPN: not listed to Questionable. Patrick Mahomes is worth 6.4 points over Chris Oladokun (EPA a dropback +0.10 | NO: not applied: the script counts Kansas City Chiefs's backup quarterback, so its total has the absence already, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
| NFL derivatives (halves, team totals) | 1st Half Over 20.5 (Pittsburgh Steelers at Jacksonville Jaguars) | +133 | 1st Half total: ours 19.8 against Pinnacle 20.5 (+133), +4.0% |
| NFL derivatives (halves, team totals) | Pittsburgh Steelers team total over 16.5 (Pittsburgh Steelers at Jacksonville Jaguars) | +110 | Game away team total: ours 17.5 against Pinnacle 16.5 (+110), +6.7% |
| Wagerhouse trailing Pinnacle | San Francisco 49ers -11.5 (San Francisco 49ers at Los Angeles Chargers) | -110 | Wagerhouse +11.5, Pinnacle +13.5 (home spread) |
| Wagerhouse trailing Pinnacle | Tennessee Titans pick (Indianapolis Colts at Tennessee Titans) | -110 | Wagerhouse +0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Indianapolis Colts pick (Indianapolis Colts at Tennessee Titans) | -110 | Wagerhouse +0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Cleveland Browns +3 (Cleveland Browns at New York Giants) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | New York Jets -3 (New York Jets at Arizona Cardinals) | -125 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43.5 (New York Jets at Arizona Cardinals) | -110 | Wagerhouse 43.5, Pinnacle 44.5 |
