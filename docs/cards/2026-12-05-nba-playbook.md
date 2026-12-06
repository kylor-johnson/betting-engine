# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 217.5 (-110) | Washington Wizards at New York Knicks | +4.7% | 220.5 / 218.1 / 225.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937099|total|over` |
| Over 219 (-110) | Los Angeles Clippers at Minnesota Timberwolves | +4.0% | 221.9 / 218.7 / 227.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937100|total|over` |
| Oklahoma City Thunder +2.5 (-110) | Los Angeles Lakers at Oklahoma City Thunder | +1.6% | 1.4 / 2.4 / -1.6 | under the minimum edge | `401937101|side|home` |
| Sacramento Kings +14 (-110) | Sacramento Kings at Denver Nuggets | +1.0% | -13.0 / -14.1 / -9.7 | under the minimum edge | `401937102|side|away` |
| Milwaukee Bucks +3.5 (-110) | Milwaukee Bucks at Utah Jazz | +0.6% | -2.5 / -2.9 / -1.2 | under the minimum edge | `401937097|side|away` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
