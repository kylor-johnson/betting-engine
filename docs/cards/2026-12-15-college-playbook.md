# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 32-21-0, +4.26 units at the grade's size (+1.61 staked), closing-line value +0.4% win chance; 9 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Florida Atlantic +3 (-110) | Connecticut at Florida Atlantic | B | tracked, not sent | Florida Atlantic +3 | Fri 9:00 AM | our handicap Connecticut 30.2, Florida Atlantic 33.3 (market Connecticut 34.1, Florida Atlantic 31.5). Blended at the playbook weight, our side number is 1.2 against Wagerhouse's 3; win chance 57.8% against 52.4% needed. |
| Over 43.5 (-110) | Indiana at BYU | B | tracked, not sent | Over 44 | Fri 6:00 PM | our handicap Indiana 24.8, BYU 24.8 (market Indiana 21.2, BYU 22.7). Blended at the playbook weight, our total number is 45.9 against Wagerhouse's 43.5; win chance 56.2% against 52.4% needed. |
| Iowa +4 (-110) | Iowa at Tennessee | B | tracked, not sent | Iowa +3.5 | Sat 10:00 AM | our handicap Iowa 22.2, Tennessee 22.5 (market Iowa 16.5, Tennessee 20.1). Blended at the playbook weight, our side number is -2.8 against Wagerhouse's -4; win chance 56.8% against 52.4% needed. |
| Under 64.5 (-110) | Texas Tech at Miami Florida | B | tracked, not sent | Under 64 | Sat 5:30 PM | our handicap Texas Tech 25.9, Miami Florida 32.1 (market Texas Tech 28.8, Miami Florida 35.8). Blended at the playbook weight, our total number is 62.2 against Wagerhouse's 64.5; win chance 55.6% against 52.4% needed. |
| Washington -6 (-110) | Arizona St at Washington | B | tracked, not sent | Washington -6.5 | Tue 6:30 PM | our handicap Arizona St 20.0, Washington 30.7 (market Arizona St 21.9, Washington 28.1). Blended at the playbook weight, our side number is -7.3 against Wagerhouse's -6; win chance 56.4% against 52.4% needed. |
| Over 50 (-110) | UL Lafayette at Jacksonville St | B | tracked, not sent | Over 50.5 | Wed 12:00 PM | our handicap UL Lafayette 24.7, Jacksonville St 28.7 (market UL Lafayette 26.8, Jacksonville St 24.2). Blended at the playbook weight, our total number is 51.9 against Wagerhouse's 50; win chance 55.9% against 52.4% needed. |
| Under 66 (-110) | Stanford at Oregon St | B | tracked, not sent | Under 65.5 | Wed 5:30 PM | our handicap Stanford 23.1, Oregon St 36.3 (market Stanford 31.6, Oregon St 34.0). Blended at the playbook weight, our total number is 63.4 against Wagerhouse's 66; win chance 55.4% against 52.4% needed. |
| Over 49.5 (-110) | Louisville at Auburn | B | tracked, not sent | Over 50.5 | Wed 9:30 AM | our handicap Louisville 27.3, Auburn 27.2 (market Louisville 21.3, Auburn 28.7). Blended at the playbook weight, our total number is 51.6 against Wagerhouse's 49.5; win chance 56.1% against 52.4% needed. |
| Louisiana Tech +3.5 (-110) | Memphis at Louisiana Tech | B | tracked, not sent | Louisiana Tech +3 | Sat 1:30 PM | our handicap Memphis 28.8, Louisiana Tech 29.9 (market Memphis 30.2, Louisiana Tech 26.8). Blended at the playbook weight, our side number is 2.3 against Wagerhouse's 3.5; win chance 58.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Buffalo team total over 21.5 (+100) | North Texas at Buffalo | +15.0% | 25.7 / 21.0 / 32.9 | CHECK held: I looked for anything about Buffalo's offense or North Texas's defense that the market lacks. Buffalo has no quarterback news; its listed absences are RB Messiah Burch (ankle, questionable as of Friday Dec 11 practice) and C Nino Francavilla (knee, out), both on the SportsBettingDime tracker (updated Dec 15 2:12 PM ET) for days. The only quarterback news in this game is North Texas's Tayven Jackson, a game-time decision since Neal Brown's Monday Dec 14 update, which the market already has. Finding nothing is a hold. | `401874404|team_total|home_over` |
| Wisconsin +4 (-110) | Oklahoma at Wisconsin | +9.5% | 1.7 / 3.7 / -4.4 | CHECK held: Neither team has a quarterback change. Wisconsin's OT Kevin Heywood and S Matt Jung are out for the season, and the SportsBettingDime tracker (updated Dec 15 8:54 AM ET) lists no Oklahoma players. Venables said there was never any doubt the Sooners would play the bowl (News9). All of this has been public for days. Nothing shows the market has Wisconsin wrong. Hold. | `401874432|side|home` |
| UNLV -2.5 (-110) | San Diego St at UNLV | +8.1% | -4.1 / -2.4 / -9.3 | CHECK held: Neither team has quarterback news. San Diego State is missing WR/KR Jaylon Hawkins (portal) and S Josh Hunter (injured), and UNLV is missing LB Elias Rudolph (opt-out) (SportsBettingDime, updated Dec 15 8:54 AM ET). These are depth losses on both sides and have been public for days. None of it shows the market has UNLV wrong. Finding nothing is a hold. | `401874416|side|home` |
| South Alabama +4 (-110) | Fresno St at South Alabama | +7.9% | 2.1 / 4.0 / -3.8 | CHECK held: Neither South Alabama nor Fresno State has quarterback news. Jayden Mandal has been Fresno State's starter all season (TheGameHaus preview, Dec 9), and the SportsBettingDime tracker (updated Dec 15 8:54 AM ET) lists no players out for either team. Fresno State's coordinator firing and both teams' portal losses are days old. Finding nothing is a hold. | `401932016|side|home` |
| Over 37 (-110) | Iowa at Tennessee | +6.4% | 39.5 / 36.6 / 44.8 | CHECK held: I checked both quarterbacks and the injury lists for the Iowa at Tennessee playoff game (Neyland Stadium, Sat Dec 19). Tennessee starts George MacIntyre, who said the week off let his knee heal and Heupel said Dec 14 he is "feeling his best" (SI, Dec 14); Faizon Brandon has been out after knee surgery since late November. Iowa starts Hank Brown, and the Dec 13 depth chart says the two-deep is healthy (SI). The SportsBettingDime tracker (updated Dec 15 3:27 PM ET) lists only Iowa RB Kamari Moulton (out) and DB Tyler Brown (uncertain), and Tennessee S Edrees Farooq (out). The total of 37 already prices these lineups and two of the best defenses on the sheet (Tennessee first and Iowa eighth in per-play efficiency allowed, Iowa 112th in plays run; context only). I found nothing the market has wrong. Hold. | `401874296|total|over` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Appalachian St at Middle Tennessee St | Middle Tennessee St -4: Starting QB Roman Gagliano (2,595 yards, Conference USA-leading 24 TD passes) is entering the portal and will not play the Myrtle Beach Bowl (MTSU Athletics rel | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Over 57 (North Texas at Buffalo) | -110 | Wagerhouse 57, Pinnacle 58 |
| Wagerhouse trailing Pinnacle | North Texas -11.5 (North Texas at Buffalo) | -110 | Wagerhouse +11.5, Pinnacle +12.5 (home spread) |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 67.5 (Connecticut at Florida Atlantic) | -110 | Wagerhouse 67.5, Pinnacle 66.5 |
| Wagerhouse trailing Pinnacle | Indiana +2 (Indiana at BYU) | -110 | Wagerhouse -2, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | BYU pick (Indiana at BYU) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 52 (Appalachian St at Middle Tennessee St) | -110 | Wagerhouse 52, Pinnacle 53 |
| Wagerhouse trailing Pinnacle | Over 50.5 (UL Lafayette at Jacksonville St) | -110 | Wagerhouse 50.5, Pinnacle 51.5 |
| Wagerhouse trailing Pinnacle | Over 48 (Marshall at Central Michigan) | -110 | Wagerhouse 48, Pinnacle 49 |
| Wagerhouse trailing Pinnacle | Arizona -4 (Duke at Arizona) | -110 | Wagerhouse -4, Pinnacle -5.5 (home spread) |
| Wagerhouse trailing Pinnacle | USC +1 (USC at Mississippi) | -110 | Wagerhouse -1, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 60.5 (USC at Mississippi) | -110 | Wagerhouse 60.5, Pinnacle 61.5 |
