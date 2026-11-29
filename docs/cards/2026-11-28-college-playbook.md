# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: staked. Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 19-17-0, +0.38 units at the grade's size (+0.38 staked), closing-line value +0.7% win chance; 3 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Utah -2.5 (-110) | Texas Tech at Utah | B | $12.5 | Utah -3 | Fri 6:00 PM | our handicap Texas Tech 26.4, Utah 32.6 (market Texas Tech 29.0, Utah 31.5). Blended at the playbook weight, our side number is -3.4 against Wagerhouse's -2.5; win chance 57.8% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Wake Forest +3 (-110) | Wake Forest at Miami Florida | +5.0% | -0.6 / -3.0 / 6.5 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401858318|side|away` |
| Buffalo +7 (-110) | Toledo at Buffalo | +1.8% | 6.3 / 7.0 / 4.2 | under the minimum edge | `401869536|side|home` |
| San Diego St +16 (-110) | San Diego St at Boise St | -1.0% | -14.6 / -16.0 / -10.5 | under the minimum edge | `401869542|side|away` |
| Under 52 (-110) | Jacksonville St at Liberty | -1.9% | 51.7 / 52.0 / 51.2 | under the minimum edge | `401869535|total|under` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
