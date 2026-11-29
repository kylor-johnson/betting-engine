# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-9-0, -2.39 units at the grade's size (-2.82 staked), closing-line value -3.9% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 216 (-110) | Los Angeles Clippers at Golden St Warriors | +5.3% | 219.5 / 216.0 / 226.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910059|total|over` |
| Over 223.5 (-110) | Phoenix Suns at Utah Jazz | +4.2% | 226.3 / 223.3 / 231.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910053|total|over` |
| Memphis Grizzlies +4 (-110) | Los Angeles Lakers at Memphis Grizzlies | +1.5% | 2.9 / 3.8 / 0.1 | under the minimum edge | `401910051|side|home` |
| Over 223.5 (-110) | Denver Nuggets at Toronto Raptors | +1.4% | 225.4 / 223.6 / 228.9 | under the minimum edge | `401910057|total|over` |
| Miami Heat +1.5 (-110) | Miami Heat at Cleveland Cavaliers | +0.7% | -0.5 / -1.2 / 1.7 | under the minimum edge | `401910054|side|away` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
