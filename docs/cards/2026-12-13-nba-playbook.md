# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-16-0, +1.22 units at the grade's size (-2.50 staked), closing-line value -1.4% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Sacramento Kings team total over 112.5 (-115) | New Orleans Pelicans at Sacramento Kings | B | tracked, not sent | Sacramento Kings team total over 113.5 | Sun 7:00 PM | our handicap New Orleans Pelicans 117.5, Sacramento Kings 116.4 (market New Orleans Pelicans 117.8, Sacramento Kings 113.0). Blended at the playbook weight, our team total number is 115.0 against Wagerhouse's 112.5; win chance 58.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Sacramento Kings team total over 113 (-115) | New Orleans Pelicans at Sacramento Kings | +1.9% | 114.5 / 113.2 / 116.4 | under the minimum edge | `401910103|team_total|home_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Yves Missi over 5.5 Rebounds (Pinnacle -118) | New Orleans Pelicans at Sacramento Kings | +1.0% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|5061589|reb|over|5.5|401910103` |
| Derik Queen over 5.5 Rebounds (Pinnacle -146) | New Orleans Pelicans at Sacramento Kings | -0.7% | typical outcome 7 against a line of 5.5; chance over: ours 59%, Pinnacle 55% | under the minimum edge | `prop|4869780|reb|over|5.5|401910103` |
| Saddiq Bey over 3.5 Rebounds (Pinnacle -157) | New Orleans Pelicans at Sacramento Kings | -0.8% | typical outcome 5 against a line of 3.5; chance over: ours 60%, Pinnacle 57% | under the minimum edge | `prop|4397136|reb|over|3.5|401910103` |
| Saddiq Bey over 12.5 Points (Pinnacle -100) | New Orleans Pelicans at Sacramento Kings | -1.2% | typical outcome 13 against a line of 12.5; chance over: ours 49%, Pinnacle 47% | under the minimum edge | `prop|4397136|pts|over|12.5|401910103` |
| Darius Acuff over 3.5 Rebounds (Pinnacle -102) | New Orleans Pelicans at Sacramento Kings | -1.5% | typical outcome 4 against a line of 3.5; chance over: ours 49%, Pinnacle 47% | under the minimum edge | `prop|5142620|reb|over|3.5|401910103` |
| Jeremiah Fears over 4.5 Assists (Pinnacle -157) | New Orleans Pelicans at Sacramento Kings | -1.6% | typical outcome 5 against a line of 4.5; chance over: ours 59%, Pinnacle 57% | under the minimum edge | `prop|5144091|ast|over|4.5|401910103` |
| Darius Acuff under 7.5 Assists (Pinnacle -112) | New Orleans Pelicans at Sacramento Kings | -1.7% | typical outcome 7 against a line of 7.5; chance over: ours 49%, Pinnacle 51%; out: Keegan Murray (+3% on the projection) | under the minimum edge | `prop|5142620|ast|under|7.5|401910103` |
| Zion Williamson under 3.5 Assists (Pinnacle -105) | New Orleans Pelicans at Sacramento Kings | -1.9% | typical outcome 3 against a line of 3.5; chance over: ours 51%, Pinnacle 52% | under the minimum edge | `prop|4395628|ast|under|3.5|401910103` |
| Yves Missi under 4.5 Points (Pinnacle -102) | New Orleans Pelicans at Sacramento Kings | -1.9% | typical outcome 4 against a line of 4.5; chance over: ours 51%, Pinnacle 53% | under the minimum edge | `prop|5061589|pts|under|4.5|401910103` |
| Darius Acuff under 2.5 Threes Made (Pinnacle +122) | New Orleans Pelicans at Sacramento Kings | -2.0% | typical outcome 3 against a line of 2.5; chance over: ours 57%, Pinnacle 58% | under the minimum edge | `prop|5142620|fg3m|under|2.5|401910103` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
