# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 209.5 (-110) | Charlotte Hornets at Toronto Raptors | B | tracked, not sent | Over 210 | Mon 5:30 PM | our handicap Charlotte Hornets 106.0, Toronto Raptors 109.8 (market Charlotte Hornets 102.1, Toronto Raptors 108.1). Blended at the playbook weight, our total number is 212.2 against Wagerhouse's 209.5; win chance 55.7% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 230 (-110) | Brooklyn Nets at Chicago Bulls | +2.0% | 232.0 / 230.7 / 234.5 | under the minimum edge | `401937105|total|over` |
| New Orleans Pelicans +3.5 (-110) | Golden St Warriors at New Orleans Pelicans | +0.8% | 2.5 / 3.5 / -0.6 | under the minimum edge | `401937106|side|home` |
| Miami Heat +1 (-110) | Miami Heat at Indiana Pacers | +0.6% | -0.1 / -1.0 / 2.5 | under the minimum edge | `401937103|side|away` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 237.5 (Miami Heat at Indiana Pacers) | -110 | Wagerhouse 237.5, Pinnacle 236.5 |
| Wagerhouse trailing Pinnacle | Under 230 (Golden St Warriors at New Orleans Pelicans) | -110 | Wagerhouse 230, Pinnacle 229 |
