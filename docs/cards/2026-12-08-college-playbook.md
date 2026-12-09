# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 31-21-0, +3.86 units at the grade's size (+1.61 staked), closing-line value +0.4% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 37 (-110) | Navy at Army | +17.4% | 44.4 / 37.4 / 57.3 | CHECK held: Pinnacle still has the total at DraftKings' current number, which is below DraftKings' opener. I searched again for Army and Navy quarterback and availability news before the Dec 12 game and found no December 2026 report that either starter is out or returning; the latest Navy quarterback item is still Braxton Woodson's ankle sprain from early October, which the market has long priced. Finding nothing is a hold. The model's high total comes from the college script not knowing that two option offenses run the clock in this rivalry game, which usually stays low. | `401862844|total|over` |
| South Alabama +4.5 (-110) | Fresno St at South Alabama | +4.2% | 2.9 / 5.1 / -3.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401932016|side|home` |
| Buffalo +12 (-110) | North Texas at Buffalo | +3.1% | 9.7 / 11.8 / 3.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401874404|side|home` |
| Tulsa -7 (-110) | Kennesaw St at Tulsa | +1.6% | -7.6 / -7.3 / -8.5 | under the minimum edge | `401874403|side|home` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Army pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Navy pick (Navy at Army) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
