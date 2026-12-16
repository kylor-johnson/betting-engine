# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 23-17-0, +2.09 units at the grade's size (-2.50 staked), closing-line value -1.1% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Boston Celtics team total over 110 (-115) | Washington Wizards at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 113 | Wed 5:00 PM | our handicap Washington Wizards 101.5, Boston Celtics 119.4 (market Washington Wizards 102.4, Boston Celtics 114.5). Blended at the playbook weight, our team total number is 114.6 against Wagerhouse's 110; win chance 66.3% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 229 (-110) | Miami Heat at Memphis Grizzlies | +2.5% | 231.3 / 228.5 / 236.4 | under the minimum edge | `401910125|total|over` |
| Sacramento Kings +15 (-110) | Sacramento Kings at Oklahoma City Thunder | +2.3% | -13.7 / -14.5 / -11.5 | under the minimum edge | `401910127|side|away` |
| Over 236 (-110) | Utah Jazz at Chicago Bulls | +2.1% | 238.0 / 236.4 / 241.1 | under the minimum edge | `401910124|total|over` |
| Over 213 (-110) | Los Angeles Clippers at Charlotte Hornets | +1.9% | 215.0 / 213.0 / 218.7 | under the minimum edge | `401910118|total|over` |
| Over 225.5 (-110) | Dallas Mavericks at Brooklyn Nets | +0.6% | 226.7 / 225.5 / 229.0 | under the minimum edge | `401910122|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
