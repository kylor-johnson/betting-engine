# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-12-0, +0.10 units at the grade's size (-2.50 staked), closing-line value -2.7% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 207.5 (-110) | New York Knicks at Charlotte Hornets | B | tracked, not sent | Over 208 | Thu 5:00 PM | our handicap New York Knicks 107.9, Charlotte Hornets 105.6 (market New York Knicks 106.6, Charlotte Hornets 101.8). Blended at the playbook weight, our total number is 210.2 against Wagerhouse's 207.5; win chance 55.8% against 52.4% needed. |
| Utah Jazz team total over 106 (-115) | Utah Jazz at Los Angeles Lakers | B | tracked, not sent | Utah Jazz team total over 108.5 | Thu 8:00 PM | our handicap Utah Jazz 112.1, Los Angeles Lakers 118.9 (market Utah Jazz 108.4, Los Angeles Lakers 114.7). Blended at the playbook weight, our team total number is 110.1 against Wagerhouse's 106; win chance 64.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Detroit Pistons +5.5 (-110) | Detroit Pistons at Philadelphia 76ers | +4.5% | -3.5 / -5.4 / 1.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401938680|side|away` |
| Over 218.5 (-110) | Minnesota Timberwolves at Sacramento Kings | +2.5% | 220.8 / 218.0 / 226.1 | under the minimum edge | `401937116|total|over` |
| Over 208 (-110) | New York Knicks at Charlotte Hornets | +2.5% | 210.2 / 208.4 / 213.6 | under the minimum edge | `401937107|total|over` |
| Boston Celtics team total over 105 (-115) | San Antonio Spurs at Boston Celtics | +2.1% | 106.5 / 105.0 / 108.8 | under the minimum edge | `401909456|team_total|home_over` |
| Over 221 (-110) | Chicago Bulls at Orlando Magic | +1.3% | 222.5 / 220.7 / 225.9 | under the minimum edge | `401937108|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Tyrese Haliburton over 15.5 Points (Pinnacle -115) | Indiana Pacers at Washington Wizards | +3.8% | typical outcome 20.9 against a line of 15.5; chance over: ours 57%, Pinnacle 50%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|pts|over|15.5|401937109` |
| Tyrese Haliburton over 26.5 Pts & Rebs & Asts (Pinnacle -118) | Indiana Pacers at Washington Wizards | +3.0% | typical outcome 31.9 against a line of 26.5; chance over: ours 57%, Pinnacle 51%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|pra|over|26.5|401937109` |
| Joel Embiid under 23.5 Points (Pinnacle -108) | Detroit Pistons at Philadelphia 76ers | +2.3% | typical outcome 19 against a line of 23.5; chance over: ours 46%, Pinnacle 51% | under the minimum edge | `prop|3059318|pts|under|23.5|401938680` |
| Brook Lopez over 10.5 Points (Pinnacle +104) | Houston Rockets at Los Angeles Clippers | +1.9% | typical outcome 12 against a line of 10.5; chance over: ours 51%, Pinnacle 46% | under the minimum edge | `prop|3448|pts|over|10.5|401937117` |
| John Collins under 5.5 Rebounds (Pinnacle +114) | Detroit Pistons at Philadelphia 76ers | +1.7% | typical outcome 4 against a line of 5.5; chance over: ours 52%, Pinnacle 56% | under the minimum edge | `prop|3908845|reb|under|5.5|401938680` |
| Naz Reid over 15.5 Points (Pinnacle -114) | New York Knicks at Charlotte Hornets | +1.3% | typical outcome 18 against a line of 15.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|4396971|pts|over|15.5|401937107` |
| Joel Embiid under 38.5 Pts & Rebs & Asts (Pinnacle -112) | Detroit Pistons at Philadelphia 76ers | +1.3% | typical outcome 33.2 against a line of 38.5; chance over: ours 46%, Pinnacle 51% | under the minimum edge | `prop|3059318|pra|under|38.5|401938680` |
| Kelly Oubre Jr. over 12.5 Points (Pinnacle -102) | Indiana Pacers at Washington Wizards | +1.1% | typical outcome 15 against a line of 12.5; chance over: ours 52%, Pinnacle 47%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|3133603|pts|over|12.5|401937109` |
| Kyshawn George over 15.5 Points (Pinnacle -122) | Indiana Pacers at Washington Wizards | +0.9% | typical outcome 18 against a line of 15.5; chance over: ours 56%, Pinnacle 52% | under the minimum edge | `prop|5174563|pts|over|15.5|401937109` |
| Andrew Nembhard over 5.5 Assists (Pinnacle -143) | Indiana Pacers at Washington Wizards | +0.8% | typical outcome 7 against a line of 5.5; chance over: ours 60%, Pinnacle 55%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4395712|ast|over|5.5|401937109` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Brooklyn Nets pick (New Orleans Pelicans at Brooklyn Nets) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
