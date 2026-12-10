# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-12-0, +0.10 units at the grade's size (-2.50 staked), closing-line value -2.7% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Brooklyn Nets -0 (-110) | New Orleans Pelicans at Brooklyn Nets | +1.3% | -1.1 / -1.1 / -1.1 | under the minimum edge | `401937110|side|home` |
| Phoenix Suns +3.5 (-110) | Oklahoma City Thunder at Phoenix Suns | +0.2% | 2.6 / 3.5 / 0.1 | under the minimum edge | `401937113|side|home` |
| Los Angeles Clippers +9.5 (-110) | Houston Rockets at Los Angeles Clippers | -0.1% | 8.8 / 9.5 / 6.8 | under the minimum edge | `401937117|side|home` |
| Milwaukee Bucks +7 (-110) | Toronto Raptors at Milwaukee Bucks | -0.3% | 6.3 / 6.7 / 5.2 | under the minimum edge | `401937112|side|home` |
| Charlotte Hornets +4.5 (-110) | New York Knicks at Charlotte Hornets | -1.1% | 4.1 / 4.8 / 2.3 | under the minimum edge | `401937107|side|home` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Brooklyn Nets pick (New Orleans Pelicans at Brooklyn Nets) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
