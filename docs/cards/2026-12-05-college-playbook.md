# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 27-21-0, +2.04 units at the grade's size (+0.70 staked), closing-line value +0.3% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 39.5 (-110) | UCLA at Indiana | B | $12.5 | Over 40 | Sat 6:00 PM | our handicap UCLA 27.8, Indiana 17.5 (market UCLA 13.0, Indiana 26.5). Blended at the playbook weight, our total number is 41.5 against Wagerhouse's 39.5; win chance 56.7% against 52.4% needed. |
| Over 57 (-110) | North Texas at UTSA | B | tracked, not sent | Over 57.5 | Sat 6:00 PM | our handicap North Texas 31.4, UTSA 30.8 (market North Texas 26.0, UTSA 31.1). Blended at the playbook weight, our total number is 58.9 against Wagerhouse's 57; win chance 56.3% against 52.4% needed. |
| Over 40 (-110) | UCLA at Indiana | B | tracked, not sent | Over 40.5 | Sat 6:00 PM | our handicap UCLA 14.2, Indiana 31.1 (market UCLA 12.7, Indiana 27.2). Blended at the playbook weight, our total number is 41.8 against Wagerhouse's 40; win chance 55.8% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Indiana team total over 27 (-125) | UCLA at Indiana | +2.2% | 29.1 / 27.8 / 31.2 | under the minimum edge | `401869534|team_total|home_over` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
