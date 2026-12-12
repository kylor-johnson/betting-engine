# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 31-21-0, +3.86 units at the grade's size (+1.61 staked), closing-line value +0.4% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Florida Atlantic +3 (-110) | Connecticut at Florida Atlantic | B | tracked, not sent | Florida Atlantic +3 | Fri 9:00 AM | our handicap Connecticut 30.2, Florida Atlantic 33.3 (market Connecticut 34.1, Florida Atlantic 31.5). Blended at the playbook weight, our side number is 1.2 against Wagerhouse's 3; win chance 57.8% against 52.4% needed. |
| Over 43.5 (-110) | Indiana at BYU | B | tracked, not sent | Over 44 | Fri 6:00 PM | our handicap Indiana 24.8, BYU 24.8 (market Indiana 21.2, BYU 22.7). Blended at the playbook weight, our total number is 45.9 against Wagerhouse's 43.5; win chance 56.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 38 (-110) | Navy at Army | +15.5% | 45.2 / 38.6 / 57.3 | CHECK held: Searched again for Army and Navy quarterback or availability news for the Dec 12 game; neither opt-out tracker (SportsBettingDime, updated Dec 11 9:54 AM ET; Top Tier, updated Dec 10 5 PM CT) lists anything for either team. Finding nothing is a hold; the model's high total most likely misses how two option offenses shorten this game. | `401862844|total|over` |
| Buffalo +12 (-110) | North Texas at Buffalo | +12.3% | 6.5 / 12.0 / -9.8 | CHECK held: North Texas starter Tayven Jackson (broken collarbone Nov 14) is still described as injured with no bowl status in The Game Haus preview (Dec 8); the Denton Record-Chronicle (Dec 6, updated Dec 8) said he was close but not ready. The doubt has been public since Dec 6 and Pinnacle eased from 11.5 to 11, so the market is pricing it. No new update found today. Hold. | `401874404|side|home` |
| South Alabama +4.5 (-110) | Fresno St at South Alabama | +8.8% | 2.1 / 4.0 / -3.8 | CHECK held: No new South Alabama or Fresno State quarterback, opt-out or portal news on either opt-out tracker as of Dec 11. South Alabama quarterback Bishop Davenport's return was reported Dec 8, so the market has it. Nothing found that the market has wrong. | `401932016|side|home` |
| Boise St +20 (-110) | Boise St at Texas | +7.3% | -15.5 / -20.4 / -0.9 | CHECK held: Checked Texas and Boise State availability for the Dec 19 playoff game. Arch Manning was seen in a sling, but 247Sports' Eric Henry called it precautionary for a minor collarbone issue and coverage expects him to play. Texas's listed absences (LT Trevor Goosby, RB Hollywood Smothers, DT Hero Kanu, S Kobe Black, TE Nick Townsend) are season injuries the market has had for weeks. No Boise State opt-outs or quarterback news. Nothing the market has wrong, so hold. | `401874297|side|away` |
| Over 37 (-110) | Iowa at Tennessee | +6.6% | 39.5 / 36.7 / 44.8 | CHECK held: Tennessee quarterback Faizon Brandon hurt his knee at Vanderbilt on Nov 28 and will miss the playoff game; George MacIntyre starts. That has been public for nearly two weeks and the total has sat at 36.5 to 37 since it opened, so the market has priced it. No Iowa quarterback news and no playoff opt-outs reported. The model's higher total likely misses two top-ten defenses. Hold. | `401874296|total|over` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Army pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Navy pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 38 (Navy at Army) | -110 | Wagerhouse 38, Pinnacle 39 |
| College team totals, level corrected | Navy team total over 18.5 (Navy at Army) | -155 | ours 22.9 (script 26.5 -0.4 level) against the market 20.7, +4.7% |
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Indiana +2 (Indiana at BYU) | -110 | Wagerhouse -2, Pinnacle -1 (home spread) |
