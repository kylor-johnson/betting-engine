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
| Over 37 (-110) | Navy at Army | +17.1% | 44.2 / 37.1 / 57.3 | CHECK held: Searched again for Army and Navy quarterback news for the Dec 12 game. Previews name Jackson Gutierrez (Navy) and Cale Hellums (Army) as the starters, and no injury report I found lists either as out. Pinnacle's total is 37 against DraftKings' 38.5 opener. Finding nothing is a hold; the model's high total most likely misses how two option offenses shorten this game. | `401862844|total|over` |
| Buffalo +11.5 (-110) | North Texas at Buffalo | +11.2% | 6.5 / 12.0 / -9.8 | CHECK held: Denton Record-Chronicle (Brett Vito, Dec 6, updated Dec 8) says North Texas starter Tayven Jackson has not played since breaking his collarbone Nov 14, was "close" but not ready, and the team hopes he progresses; converted receiver James Tyre starts if he cannot. His status is unresolved and public since Dec 6, and Pinnacle has eased from 11.5 to 11, so the market is pricing that doubt. No portal or opt-out news found. This is a hold. | `401874404|side|home` |
| South Alabama +4.5 (-110) | Fresno St at South Alabama | +8.8% | 2.1 / 4.0 / -3.8 | CHECK held: Today's searches found no new South Alabama or Fresno State quarterback, opt-out or portal news since yesterday's hold. South Alabama quarterback Bishop Davenport's return was already reported (Pro Football Network, Dec 8), so the market has it. I found nothing the market has wrong, so this is a hold. | `401932016|side|home` |
| Boise St +20.5 (-110) | Boise St at Texas | +7.9% | -15.5 / -20.4 / -0.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401874297|side|away` |
| Over 37 (-110) | Iowa at Tennessee | +6.6% | 39.5 / 36.7 / 44.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401874296|total|over` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Army pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Navy pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Indiana +2 (Indiana at BYU) | -110 | Wagerhouse -2, Pinnacle -1 (home spread) |
