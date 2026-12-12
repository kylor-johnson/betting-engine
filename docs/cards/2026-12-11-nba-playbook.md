# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-13-0, +1.38 units at the grade's size (-2.50 staked), closing-line value -2.2% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Utah Jazz team total over 111.5 (-115) | Denver Nuggets at Utah Jazz | B | tracked, not sent | Utah Jazz team total over 114 | Sat 7:30 PM | our handicap Denver Nuggets 119.3, Utah Jazz 118.5 (market Denver Nuggets 119.6, Utah Jazz 113.8). Blended at the playbook weight, our team total number is 115.8 against Wagerhouse's 111.5; win chance 64.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Under 234 (-110) | Golden St Warriors at Cleveland Cavaliers | +3.9% | 231.3 / 233.6 / 227.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910093|total|under` |
| Charlotte Hornets +1 (-110) | Charlotte Hornets at Washington Wizards | +2.9% | 0.4 / -0.8 / 4.1 | under the minimum edge | `401910091|side|away` |
| Orlando Magic +3.5 (-110) | Orlando Magic at Philadelphia 76ers | +2.6% | -1.9 / -3.0 / 1.2 | under the minimum edge | `401910092|side|away` |
| Over 218.5 (-110) | Minnesota Timberwolves at Phoenix Suns | +2.4% | 220.6 / 218.1 / 225.3 | under the minimum edge | `401910095|total|over` |
| Under 225.5 (-110) | Atlanta Hawks at Portland Trail Blazers | +1.8% | 223.6 / 224.9 / 221.3 | under the minimum edge | `401910097|total|under` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
