# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-10-0, -1.57 units at the grade's size (-2.00 staked), closing-line value -3.3% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Utah Jazz at Golden St Warriors | +7.5% | 220.0 / 215.9 / 227.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910075|total|over` |
| Over 221 (-110) | New York Knicks at Chicago Bulls | +3.5% | 223.7 / 221.2 / 228.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910071|total|over` |
| Over 221.5 (-110) | Los Angeles Clippers at Phoenix Suns | +2.7% | 223.9 / 222.1 / 227.2 | under the minimum edge | `401910073|total|over` |
| Under 237.5 (-110) | Indiana Pacers at Cleveland Cavaliers | +2.5% | 235.2 / 237.0 / 231.8 | under the minimum edge | `401910068|total|under` |
| Over 227.5 (-110) | Memphis Grizzlies at Philadelphia 76ers | +0.4% | 228.6 / 227.8 / 230.2 | under the minimum edge | `401910069|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 237.5 (Indiana Pacers at Cleveland Cavaliers) | -110 | Wagerhouse 237.5, Pinnacle 236.5 |
