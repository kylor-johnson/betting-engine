# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 19-14-0, +1.79 units at the grade's size (-2.50 staked), closing-line value -1.6% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 226 (-110) | Houston Rockets at Chicago Bulls | +1.7% | 227.9 / 226.3 / 230.8 | under the minimum edge | `401910101|total|over` |
| Over 218 (-110) | Detroit Pistons at Indiana Pacers | +1.6% | 219.9 / 218.1 / 223.1 | under the minimum edge | `401910100|total|over` |
| Toronto Raptors +4.5 (-110) | Toronto Raptors at Oklahoma City Thunder | +1.2% | -3.5 / -4.1 / -1.7 | under the minimum edge | `401910099|side|away` |
| Over 212 (-110) | Boston Celtics at Brooklyn Nets | +0.5% | 213.2 / 212.2 / 215.2 | under the minimum edge | `401910098|total|over` |
| Over 230.5 (-110) | New Orleans Pelicans at Sacramento Kings | -0.0% | 231.7 / 230.5 / 233.8 | under the minimum edge | `401910103|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
