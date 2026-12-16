# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 32-21-0, +4.26 units at the grade's size (+1.61 staked), closing-line value after the price -1.1% on 46 (luck ±0.9); 10 open.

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
| Over 44 (-110) | Liberty at New Mexico | B | tracked, not sent | Over 44.5 | Wed 7:00 PM | our handicap Liberty 25.4, New Mexico 24.7 (market Liberty 23.7, New Mexico 20.7). Blended at the playbook weight, our total number is 46.4 against Wagerhouse's 44; win chance 55.9% against 52.4% needed. |
| Over 49.5 (-110) | Louisville at Auburn | B | tracked, not sent | Over 50.5 | Wed 9:30 AM | our handicap Louisville 27.3, Auburn 27.2 (market Louisville 21.3, Auburn 28.7). Blended at the playbook weight, our total number is 51.6 against Wagerhouse's 49.5; win chance 56.1% against 52.4% needed. |
| Louisiana Tech +3.5 (-110) | Memphis at Louisiana Tech | B | tracked, not sent | Louisiana Tech +3 | Sat 1:30 PM | our handicap Memphis 28.8, Louisiana Tech 29.9 (market Memphis 30.2, Louisiana Tech 26.8). Blended at the playbook weight, our side number is 2.3 against Wagerhouse's 3.5; win chance 58.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Wisconsin +4 (-110) | Oklahoma at Wisconsin | +9.5% | 1.7 / 3.7 / -4.4 | CHECK held: Neither team has a quarterback change. Wisconsin's OT Kevin Heywood and S Matt Jung are out for the season. The SportsBettingDime tracker (updated Dec 16 6:45 AM ET) still lists no Oklahoma players out. All of this has been public for days. Nothing shows the market has Wisconsin wrong. Hold. | `401874432|side|home` |
| Oregon St -2.5 (-110) | Stanford at Oregon St | +9.1% | -5.1 / -2.4 / -13.2 | CHECK held: Oregon State quarterback Braden Atkinson (hand, missed the last three games) is not confirmed for Dec 23. The SportsBettingDime tracker (updated Dec 16) now lists him as expected to play, citing Dec 15 comments, but names no starter. It says the offensive coordinator plans to play both quarterbacks, and Covers still lists him as injured. If Atkinson plays, it is only part of the game, and that is not a clear sign the market has this wrong. Our efficiency numbers come mostly from his starts, and the spread has not moved from its opener. Hold. | `401915245|side|home` |
| UNLV -2.5 (-110) | San Diego St at UNLV | +8.1% | -4.1 / -2.4 / -9.3 | CHECK held: Neither team has quarterback news. San Diego State is missing WR/KR Jaylon Hawkins (portal) and S Josh Hunter (injured), and UNLV is missing LB Elias Rudolph (opt-out) (SportsBettingDime, updated Dec 16 6:45 AM ET). These are depth losses on both sides, public for days, and the spread has not moved from its opener. Finding nothing is a hold. | `401874416|side|home` |
| Miami Ohio +3 (-110) | Delaware at Miami Ohio | +6.3% | 0.8 / 2.6 / -4.9 | CHECK held: I looked for quarterback, opt-out and portal news for Delaware and Miami (OH). Freshman Drew Bellisari has started Miami's last three games after injuries to the quarterbacks ahead of him (Miami bowl release, Dec 2), so the line already assumes him. The SportsBettingDime tracker (updated Dec 16 6:45 AM ET) lists no player news for either team. Both books have the same spread and it has not moved since it opened. Finding nothing is a hold. | `401874409|side|home` |
| South Alabama +3 (-110) | Fresno St at South Alabama | +5.5% | 1.5 / 3.3 / -3.8 | CHECK held: The game is tonight. I checked again at 10 AM MT. The SportsBettingDime tracker (updated Dec 16 11:50 AM ET) still says "As of Dec. 16, we haven't confirmed a player will sit out" for South Alabama. Fresno State is missing only OL Edward Fonua and RB Brandon Ramirez, both out since fall camp, plus its departed coordinator. The Fresno Bee preview lists Jayden Mandal at quarterback. None of that is new. Finding nothing is a hold. | `401932016|side|home` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Appalachian St at Middle Tennessee St | Middle Tennessee St -4: Starting QB Roman Gagliano (2,595 yards, Conference USA-leading 24 TD passes) is entering the portal and will not play the Myrtle Beach Bowl (MTSU Athletics rel | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Toledo at Georgia Southern | Toledo -4: Starting QB John Alan Richter (MAC-leading 22 TD passes, 3,153 yards, 11-2 MAC champions) plans to enter the portal and will not play the Cure Bowl against Geor | yes: partly priced: Pinnacle moved -3 of the -4 expected, -1 points still applied |
| UL Lafayette at Jacksonville St | Jacksonville St -4: Starting QB Caden Creel (Conference USA Player of the Year; 241 of 355 for 2,852 yards and 19 TD, plus 1,003 rushing yards) will not play the New Orleans Bowl a | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 56 (Fresno St at South Alabama) | -110 | Wagerhouse 56, Pinnacle 54.5 |
| Wagerhouse trailing Pinnacle | Under 67.5 (Connecticut at Florida Atlantic) | -110 | Wagerhouse 67.5, Pinnacle 66.5 |
| Wagerhouse trailing Pinnacle | Cincinnati +16 (Cincinnati at Alabama) | -110 | Wagerhouse -16, Pinnacle -15 (home spread) |
| Wagerhouse trailing Pinnacle | Indiana +2 (Indiana at BYU) | -110 | Wagerhouse -2, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | BYU pick (Indiana at BYU) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Under 62.5 (Texas Tech at Miami Florida) | -110 | Wagerhouse 62.5, Pinnacle 61.5 |
| Wagerhouse trailing Pinnacle | Over 52 (Appalachian St at Middle Tennessee St) | -110 | Wagerhouse 52, Pinnacle 53 |
| Wagerhouse trailing Pinnacle | Over 50.5 (UL Lafayette at Jacksonville St) | -110 | Wagerhouse 50.5, Pinnacle 51.5 |
| Wagerhouse trailing Pinnacle | Over 48 (Marshall at Central Michigan) | -110 | Wagerhouse 48, Pinnacle 49 |
| Wagerhouse trailing Pinnacle | Arizona -4 (Duke at Arizona) | -110 | Wagerhouse -4, Pinnacle -5.5 (home spread) |
| Wagerhouse trailing Pinnacle | USC +1 (USC at Mississippi) | -110 | Wagerhouse -1, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 60.5 (USC at Mississippi) | -110 | Wagerhouse 60.5, Pinnacle 61.5 |
