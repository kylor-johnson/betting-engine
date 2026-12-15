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
| New England Patriots +11 (-110) | New England Patriots at Kansas City Chiefs | +9.7% | -7.1 / -10.4 / 3.0 | CHECK held: The market knows what the script's number does not settle. Vrabel confirmed Maye (fibula) stays out and is "a ways away" (Doug Kyed, Boston Herald, ESPN feed Dec 14 14:23 UTC), and DeVito (ribs) is Questionable though Vrabel "would imagine he'll be out there" (14:17 UTC); Rapoport said Morton could start if DeVito cannot (Dec 13). On the other side, the engine prices Mahomes at a 44% chance to sit on a Questionable tag, but the words say he "vowed" to be ready after tweaking his left hamstring (Rapoport, ESPN feed Dec 14 13:47 UTC). Tag and words disagree; Kansas City -10.5 assumes Mahomes plays. No Pinnacle line yet. Hold. | `401873139|side|away` |
| Arizona Cardinals +3 (+105) | New York Jets at Arizona Cardinals | +8.5% | 1.9 / 3.2 / -2.0 | CHECK held: Checked Arizona's and the Jets' quarterbacks on the ESPN feed and searched for Week 15 injury news. Carson Beck is still listed Out (back, Dec 8) and Kedon Slovis is the starter the engine already uses (worth 0.9 points over his backup in qb-value); Geno Smith started for the Jets Sunday. Nothing published says +3 is wrong. The gap is the script liking Arizona, whose defense is #29 in EPA a play and whose turnover margin is -9: context, not a reason. Found nothing; hold. | `401873135|side|home` |
| Over 39.5 (-110) | Cleveland Browns at New York Giants | +3.9% | 41.1 / 39.5 / 44.0 | CHECK held: Both quarterbacks are known and priced. Cleveland's Shedeur Sanders started Sunday's win over Atlanta; for the Giants, Jaxson Dart is on injured reserve and Harbaugh said a return for the playoffs would "be a stretch" (Dan Duggan, The Athletic, ESPN feed Dec 11), so J.J. McCarthy starts, as he did in Sunday's 38-10 loss at Seattle. Both are weak passers in qb-value (Sanders -0.090, McCarthy -0.049 EPA a dropback). Nothing published says 39.5 is wrong; hold. | `401873130|total|over` |
| Buffalo Bills -2.5 (-115) | Chicago Bears at Buffalo Bills | +2.5% | -3.2 / -2.8 / -4.2 | under the minimum edge | `401873126|side|home` |
| Los Angeles Chargers +11 (-110) | San Francisco 49ers at Los Angeles Chargers | +2.5% | 9.7 / 10.8 / 6.2 | under the minimum edge | `401873124|side|home` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| New England Patriots at Kansas City Chiefs | Kansas City Chiefs -2.8: Engine quarterback value (decisions 0050, 0051): ESPN: not listed to Questionable. Patrick Mahomes is worth 6.4 points over Chris Oladokun (EPA a dropback +0.10 | NO: priced: the news broke 2026-12-13 16:02 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| New England Patriots at Kansas City Chiefs | total -2.1: Engine quarterback value (decisions 0050, 0051): ESPN: not listed to Questionable. Patrick Mahomes is worth 6.4 points over Chris Oladokun (EPA a dropback +0.10 | NO: not applied: the script counts Kansas City Chiefs's backup quarterback, so its total has the absence already, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | San Francisco 49ers -11.5 (San Francisco 49ers at Los Angeles Chargers) | -110 | Wagerhouse +11.5, Pinnacle +13.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 49.5 (San Francisco 49ers at Los Angeles Chargers) | -110 | Wagerhouse 49.5, Pinnacle 50.5 |
| Wagerhouse trailing Pinnacle | Tennessee Titans pick (Indianapolis Colts at Tennessee Titans) | -110 | Wagerhouse +0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Indianapolis Colts pick (Indianapolis Colts at Tennessee Titans) | -110 | Wagerhouse +0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Cleveland Browns +3 (Cleveland Browns at New York Giants) | -120 | Wagerhouse -3, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | New York Jets -3 (New York Jets at Arizona Cardinals) | -125 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 43.5 (New York Jets at Arizona Cardinals) | -110 | Wagerhouse 43.5, Pinnacle 44.5 |
| NFL derivatives (halves, team totals) | 1st Half New England Patriots +6.5 (New England Patriots at Kansas City Chiefs) | -103 | 1st Half spread: ours 4.5 against Pinnacle -6.5 (-103), +7.3% |
