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
| Over 37 (-110) | Navy at Army | +17.1% | 44.2 / 37.1 / 57.3 | CHECK held: Searched again for Army and Navy quarterback and availability news for the Dec 12 game and found no 2026 report that either starter is out or returning; search results were all from 2025 or earlier. Pinnacle's total still sits below DraftKings' opener. Finding nothing is a hold; the model's high total likely misses how two option offenses shorten this rivalry game. | `401862844|total|over` |
| Buffalo +12 (-110) | North Texas at Buffalo | +12.6% | 6.4 / 11.8 / -9.8 | CHECK held: Pro Football Network (Dec 8, 8:00 AM ET) says North Texas has lost three of four since quarterback Tayven Jackson broke his collarbone, which explains why the model, built on games already played, rates North Texas lower than the market. The market may be pricing Jackson's return or the season-long team; one preview says he is back and another says the starter left for the portal, and I could not confirm either from a page I opened. The SportsBettingDime opt-out tracker (updated Dec 8, 9:50 PM ET) has no confirmed Buffalo or North Texas updates. With no confirmed status, this is a hold. | `401874404|side|home` |
| South Alabama +4.5 (-110) | Fresno St at South Alabama | +8.8% | 2.1 / 4.0 / -3.8 | CHECK held: Pro Football Network (Dec 8, 8:00 AM ET) says the return of South Alabama quarterback Bishop Davenport has been important for the Jaguars, so the market already knows he is back. OG.com (Dec 8) names no Fresno State starter, says the play caller is not confirmed after the reported offensive coordinator exit, and lists only a receiver and a running back as questionable. The SportsBettingDime opt-out tracker (updated Dec 8, 9:50 PM ET) has no confirmed updates for either team. I found no news the market has wrong, so this is a hold. | `401932016|side|home` |
| Tulsa -7 (-110) | Kennesaw St at Tulsa | +1.6% | -7.6 / -7.3 / -8.5 | under the minimum edge | `401874403|side|home` |
| Alabama -13.5 (-110) | Cincinnati at Alabama | -0.2% | -14.0 / -13.6 / -15.3 | under the minimum edge | `401874406|side|home` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Army pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Navy pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
