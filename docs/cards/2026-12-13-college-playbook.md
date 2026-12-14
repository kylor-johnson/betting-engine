# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 32-21-0, +4.26 units at the grade's size (+1.61 staked), closing-line value +0.4% win chance; 6 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Florida Atlantic +3 (-110) | Connecticut at Florida Atlantic | B | tracked, not sent | Florida Atlantic +3 | Fri 9:00 AM | our handicap Connecticut 30.2, Florida Atlantic 33.3 (market Connecticut 34.1, Florida Atlantic 31.5). Blended at the playbook weight, our side number is 1.2 against Wagerhouse's 3; win chance 57.8% against 52.4% needed. |
| Over 43.5 (-110) | Indiana at BYU | B | tracked, not sent | Over 44 | Fri 6:00 PM | our handicap Indiana 24.8, BYU 24.8 (market Indiana 21.2, BYU 22.7). Blended at the playbook weight, our total number is 45.9 against Wagerhouse's 43.5; win chance 56.2% against 52.4% needed. |
| Washington -6 (-110) | Arizona St at Washington | B | tracked, not sent | Washington -6.5 | Tue 6:30 PM | our handicap Arizona St 20.0, Washington 30.7 (market Arizona St 21.9, Washington 28.1). Blended at the playbook weight, our side number is -7.3 against Wagerhouse's -6; win chance 56.4% against 52.4% needed. |
| Over 50 (-110) | UL Lafayette at Jacksonville St | B | tracked, not sent | Over 50.5 | Wed 12:00 PM | our handicap UL Lafayette 24.7, Jacksonville St 28.7 (market UL Lafayette 26.8, Jacksonville St 24.2). Blended at the playbook weight, our total number is 51.9 against Wagerhouse's 50; win chance 55.9% against 52.4% needed. |
| Over 49.5 (-110) | Louisville at Auburn | B | tracked, not sent | Over 50.5 | Wed 9:30 AM | our handicap Louisville 27.3, Auburn 27.2 (market Louisville 21.3, Auburn 28.7). Blended at the playbook weight, our total number is 51.6 against Wagerhouse's 49.5; win chance 56.1% against 52.4% needed. |
| Louisiana Tech +3.5 (-110) | Memphis at Louisiana Tech | B | tracked, not sent | Louisiana Tech +3 | Sat 1:30 PM | our handicap Memphis 28.8, Louisiana Tech 29.9 (market Memphis 30.2, Louisiana Tech 26.8). Blended at the playbook weight, our side number is 2.3 against Wagerhouse's 3.5; win chance 58.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Buffalo +11.5 (-110) | North Texas at Buffalo | +12.1% | 6.3 / 11.7 / -9.9 | CHECK held: North Texas quarterback Tayven Jackson is still listed as injured on the Covers tracker (updated Dec 9 11:32 PM ET), with no bowl status announced. SportsBettingDime (updated Dec 13 4:58 AM ET) lists nothing for North Texas or Buffalo. The doubt about Jackson has been public since Dec 6, so the market is pricing it. No new update. Hold. | `401874404|side|home` |
| Oregon St -2 (-110) | Stanford at Oregon St | +9.8% | -5.0 / -2.3 / -13.2 | CHECK held: The market knows something the model does not. Oregon State quarterback Braden Atkinson hurt his hand in November and was ruled out against Boise State. He was still "status uncertain" after the Monday press conference (Dec 7, per SportsBettingDime, updated Dec 13 4:58 AM ET), and Covers lists him as injured. Our efficiency numbers include games he started, so the short price on Oregon State reflects his doubt. Stanford shows only coaching and depth injuries. Evening re-check: the newest item (Yahoo, on Shephard's Dec 6 practice) says Atkinson threw routes but took no team reps, Maalik Murphy took all first-team reps, and his bowl status is still open. Nothing says he is cleared. Hold. | `401915245|side|home` |
| Wisconsin +4 (-110) | Oklahoma at Wisconsin | +9.5% | 1.7 / 3.7 / -4.4 | CHECK held: No change at quarterback for either team. Oklahoma fired offensive coordinator Ben Arbuckle and has portal exits, including quarterback Jett Niu (not named as the starter). Wisconsin has left tackle Kevin Heywood and safety Matt Jung out (Covers, Dec 9; SportsBettingDime, Dec 13 4:58 AM ET). All of it has been public for days. I found nothing showing the market has Wisconsin wrong. Hold. | `401874432|side|home` |
| Middle Tennessee St +4.5 (-110) | Appalachian St at Middle Tennessee St | +8.3% | 2.2 / 4.6 / -5.1 | CHECK held: The market knows something the model does not. Middle Tennessee quarterback Roman Gagliano has announced he will enter the transfer portal (Daily News Journal via Yahoo, published Dec 11 8:15 AM MT). The school has not said whether he plays the Myrtle Beach Bowl, and the only other MTSU passer this season, Peter Costelli, is 0 for 1. Some trackers already list Gagliano as not playing. Our efficiency numbers are built on his starts, so a wider price on Middle Tennessee is the market pricing his likely absence. Hold. | `401874407|side|home` |
| UNLV -2.5 (-110) | San Diego St at UNLV | +8.1% | -4.1 / -2.4 / -9.3 | CHECK held: No quarterback news for either team. San Diego State has several receivers and a tight end in the portal, and UNLV has edge Elias Rudolph opting out and two edge rushers in the portal (Covers, Dec 9 11:32 PM ET; SportsBettingDime, Dec 13 4:58 AM ET). These are depth losses on both sides, and none shows the market has UNLV wrong. Finding nothing is a hold. | `401874416|side|home` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Over 57 (North Texas at Buffalo) | -110 | Wagerhouse 57, Pinnacle 58 |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Indiana +2 (Indiana at BYU) | -110 | Wagerhouse -2, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 50.5 (UL Lafayette at Jacksonville St) | -110 | Wagerhouse 50.5, Pinnacle 51.5 |
| Wagerhouse trailing Pinnacle | Over 48 (Marshall at Central Michigan) | -110 | Wagerhouse 48, Pinnacle 49 |
| Wagerhouse trailing Pinnacle | Arizona -4 (Duke at Arizona) | -110 | Wagerhouse -4, Pinnacle -5.5 (home spread) |
| Wagerhouse trailing Pinnacle | USC +1 (USC at Mississippi) | -110 | Wagerhouse -1, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 60.5 (USC at Mississippi) | -110 | Wagerhouse 60.5, Pinnacle 61.5 |
