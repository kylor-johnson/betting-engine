# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-5-0, -0.83 units at the grade's size (-1.26 staked), closing-line value -3.9% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 229.5 (-110) | Denver Nuggets at Utah Jazz | +3.3% | 232.2 / 229.5 / 237.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401909334|total|over` |
| Over 219 (-110) | Milwaukee Bucks at Detroit Pistons | +1.6% | 220.8 / 219.0 / 224.2 | under the minimum edge | `401909327|total|over` |
| New York Knicks -3.5 (-110) | Miami Heat at New York Knicks | +1.4% | -4.6 / -3.5 / -7.8 | under the minimum edge | `401909326|side|home` |
| Over 219.5 (-110) | Brooklyn Nets at Toronto Raptors | +1.2% | 221.1 / 219.5 / 224.1 | under the minimum edge | `401909329|total|over` |
| Over 227.5 (-110) | Dallas Mavericks at Phoenix Suns | +1.1% | 229.3 / 227.5 / 232.5 | under the minimum edge | `401909332|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
