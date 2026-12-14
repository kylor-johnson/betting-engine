# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-17-0, +0.72 units at the grade's size (-2.50 staked), closing-line value -1.4% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 225 (-110) | Minnesota Timberwolves at Utah Jazz | +5.7% | 228.4 / 225.0 / 234.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910113|total|over` |
| Orlando Magic +2 (-110) | Philadelphia 76ers at Orlando Magic | +5.2% | -0.2 / 2.0 / -7.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910106|side|home` |
| Over 212.5 (-110) | Brooklyn Nets at Detroit Pistons | +2.4% | 214.8 / 212.5 / 219.0 | under the minimum edge | `401910105|total|over` |
| Over 211 (-110) | Toronto Raptors at Charlotte Hornets | +2.3% | 213.1 / 211.0 / 217.1 | under the minimum edge | `401910104|total|over` |
| Over 234.5 (-110) | Miami Heat at Chicago Bulls | +2.1% | 236.5 / 234.5 / 240.1 | under the minimum edge | `401910108|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 210.5 (Philadelphia 76ers at Orlando Magic) | -110 | Wagerhouse 210.5, Pinnacle 209.5 |
