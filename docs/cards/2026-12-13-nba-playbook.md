# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-15-0, +1.72 units at the grade's size (-2.50 staked), closing-line value -1.3% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Detroit Pistons team total over 108.5 (-115) | Detroit Pistons at Indiana Pacers | B | tracked, not sent | Detroit Pistons team total over 108.5 | Sun 3:00 PM | our handicap Detroit Pistons 112.6, Indiana Pacers 110.5 (market Detroit Pistons 108.3, Indiana Pacers 109.8). Blended at the playbook weight, our team total number is 110.4 against Wagerhouse's 108.5; win chance 56.6% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Detroit Pistons team total over 108.5 (-115) | Detroit Pistons at Indiana Pacers | +2.6% | 110.2 / 108.6 / 112.6 | under the minimum edge | `401910100|team_total|away_over` |
| Toronto Raptors team total over 108 (-115) | Toronto Raptors at Oklahoma City Thunder | +2.2% | 109.7 / 108.3 / 111.9 | under the minimum edge | `401910099|team_total|away_over` |
| Over 226.5 (-110) | Houston Rockets at Chicago Bulls | +1.4% | 228.2 / 226.9 / 230.8 | under the minimum edge | `401910101|total|over` |
| Sacramento Kings team total over 113.5 (-115) | New Orleans Pelicans at Sacramento Kings | +1.4% | 114.9 / 113.9 / 116.4 | under the minimum edge | `401910103|team_total|home_over` |
| San Antonio Spurs -7.5 (-110) | Los Angeles Clippers at San Antonio Spurs | +0.6% | -8.3 / -7.9 / -9.7 | under the minimum edge | `401910102|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Luke Kornet under 6.5 Rebounds (Pinnacle -103) | Los Angeles Clippers at San Antonio Spurs | +6.2% | typical outcome 3 against a line of 6.5; chance over: ours 43%, Pinnacle 53% | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|3064560|reb|under|6.5|401910102` |
| Luke Kornet under 7.5 Points (Pinnacle -107) | Los Angeles Clippers at San Antonio Spurs | +5.7% | typical outcome 3 against a line of 7.5; chance over: ours 43%, Pinnacle 52%; out: Keldon Johnson, De'Aaron Fox (+7% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|3064560|pts|under|7.5|401910102` |
| Tyrese Haliburton over 14.5 Points (Pinnacle -124) | Detroit Pistons at Indiana Pacers | +2.3% | typical outcome 18.9 against a line of 14.5; chance over: ours 58%, Pinnacle 52%; out: Quenton Jackson; listed Questionable (official report); not adjusted (+2% on the projection) | under the minimum edge | `prop|4396993|pts|over|14.5|401910100` |
| Kenrich Williams over 1.5 Threes Made (Pinnacle +140) | Toronto Raptors at Oklahoma City Thunder | +2.3% | typical outcome 2 against a line of 1.5; chance over: ours 44%, Pinnacle 39% | under the minimum edge | `prop|3133626|fg3m|over|1.5|401910099` |
| Scottie Barnes over 25.5 Points (Pinnacle -101) | Toronto Raptors at Oklahoma City Thunder | +2.0% | typical outcome 28.6 against a line of 25.5; chance over: ours 52%, Pinnacle 47% | under the minimum edge | `prop|4433134|pts|over|25.5|401910099` |
| Zach LaVine over 14.5 Points (Pinnacle -130) | New Orleans Pelicans at Sacramento Kings | +2.0% | typical outcome 19 against a line of 14.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|3064440|pts|over|14.5|401910103` |
| Alex Caruso over 1.5 Threes Made (Pinnacle +130) | Toronto Raptors at Oklahoma City Thunder | +1.9% | typical outcome 2 against a line of 1.5; chance over: ours 45%, Pinnacle 41% | under the minimum edge | `prop|2991350|fg3m|over|1.5|401910099` |
| Isaiah Hartenstein over 10.5 Rebounds (Pinnacle +105) | Toronto Raptors at Oklahoma City Thunder | +1.5% | typical outcome 11.7 against a line of 10.5; chance over: ours 50%, Pinnacle 46% | under the minimum edge | `prop|4222252|reb|over|10.5|401910099` |
| Yves Missi over 5.5 Rebounds (Pinnacle -114) | New Orleans Pelicans at Sacramento Kings | +1.3% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|5061589|reb|over|5.5|401910103` |
| Scottie Barnes over 37.5 Pts & Rebs & Asts (Pinnacle -118) | Toronto Raptors at Oklahoma City Thunder | +1.2% | typical outcome 41.6 against a line of 37.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|4433134|pra|over|37.5|401910099` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
