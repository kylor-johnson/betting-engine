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
| Over 208.5 (-110) | Charlotte Hornets at Toronto Raptors | +3.2% | 211.1 / 208.6 / 215.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937104|total|over` |
| Miami Heat team total over 117 (-115) | Miami Heat at Indiana Pacers | +2.4% | 118.6 / 117.4 / 120.5 | under the minimum edge | `401937103|team_total|away_over` |
| Over 220.5 (-110) | San Antonio Spurs at Memphis Grizzlies | +1.8% | 222.4 / 220.5 / 225.8 | under the minimum edge | `401937080|total|over` |
| Over 229 (-110) | Brooklyn Nets at Chicago Bulls | +1.7% | 230.7 / 228.7 / 234.5 | under the minimum edge | `401937105|total|over` |
| Golden St Warriors team total under 118 (-115) | Golden St Warriors at New Orleans Pelicans | +1.0% | 116.8 / 118.0 / 114.9 | under the minimum edge | `401937106|team_total|away_under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Andrew Nembhard over 6.5 Assists (Pinnacle +116) | Miami Heat at Indiana Pacers | +3.7% | typical outcome 7 against a line of 6.5; chance over: ours 50%, Pinnacle 43%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4395712|ast|over|6.5|401937103` |
| RJ Barrett over 16.5 Points (Pinnacle -102) | Charlotte Hornets at Toronto Raptors | +3.6% | typical outcome 20.1 against a line of 16.5; chance over: ours 54%, Pinnacle 47%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395625|pts|over|16.5|401937104` |
| RJ Barrett over 4.5 Rebounds (Pinnacle -112) | Charlotte Hornets at Toronto Raptors | +3.2% | typical outcome 6 against a line of 4.5; chance over: ours 56%, Pinnacle 49%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395625|reb|over|4.5|401937104` |
| Tyrese Haliburton over 13.5 Points (Pinnacle -124) | Miami Heat at Indiana Pacers | +2.9% | typical outcome 18 against a line of 13.5; chance over: ours 58%, Pinnacle 52%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|pts|over|13.5|401937103` |
| Tyrese Haliburton over 24.5 Pts & Rebs & Asts (Pinnacle -131) | Miami Heat at Indiana Pacers | +2.5% | typical outcome 30 against a line of 24.5; chance over: ours 59%, Pinnacle 53%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|pra|over|24.5|401937103` |
| Aaron Nesmith under 1.5 Threes Made (Pinnacle +136) | Miami Heat at Indiana Pacers | +0.9% | typical outcome 1 against a line of 1.5; chance over: ours 57%, Pinnacle 60% | under the minimum edge | `prop|4396909|fg3m|under|1.5|401937103` |
| Tyrese Haliburton over 7.5 Assists (Pinnacle +112) | Miami Heat at Indiana Pacers | +0.8% | typical outcome 8 against a line of 7.5; chance over: ours 48%, Pinnacle 44%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|ast|over|7.5|401937103` |
| Coby White over 25.5 Pts & Rebs & Asts (Pinnacle -108) | Charlotte Hornets at Toronto Raptors | +0.3% | typical outcome 27 against a line of 25.5; chance over: ours 52%, Pinnacle 49%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395651|pra|over|25.5|401937104` |
| Davion Mitchell over 14.5 Points (Pinnacle -104) | Miami Heat at Indiana Pacers | +0.1% | typical outcome 15.9 against a line of 14.5; chance over: ours 51%, Pinnacle 48% | under the minimum edge | `prop|4278053|pts|over|14.5|401937103` |
| Kelly Oubre Jr. over 12.5 Points (Pinnacle +103) | Miami Heat at Indiana Pacers | +0.1% | typical outcome 14 against a line of 12.5; chance over: ours 49%, Pinnacle 46%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|3133603|pts|over|12.5|401937103` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 237.5 (Miami Heat at Indiana Pacers) | -110 | Wagerhouse 237.5, Pinnacle 236.5 |
| Wagerhouse trailing Pinnacle | Under 230 (Golden St Warriors at New Orleans Pelicans) | -110 | Wagerhouse 230, Pinnacle 229 |
