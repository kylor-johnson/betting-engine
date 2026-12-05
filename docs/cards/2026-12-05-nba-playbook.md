# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Detroit Pistons team total over 100.5 (-115) | Boston Celtics at Detroit Pistons | +4.2% | 102.7 / 100.5 / 106.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401909452|team_total|home_over` |
| Portland Trail Blazers -4 (-110) | Memphis Grizzlies at Portland Trail Blazers | +0.7% | -4.9 / -4.1 / -7.4 | under the minimum edge | `401909453|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Sam Hauser over 6.5 Points (Pinnacle +111) | Boston Celtics at Detroit Pistons | -0.1% | typical outcome 7 against a line of 6.5; chance over: ours 47%, Pinnacle 44% | under the minimum edge | `prop|4065804|pts|over|6.5|401909452` |
| Neemias Queta over 9.5 Points (Pinnacle +102) | Boston Celtics at Detroit Pistons | -0.4% | typical outcome 10 against a line of 9.5; chance over: ours 49%, Pinnacle 46% | under the minimum edge | `prop|4397424|pts|over|9.5|401909452` |
| Mitchell Robinson under 5.5 Rebounds (Pinnacle +105) | Boston Celtics at Detroit Pistons | -0.7% | typical outcome 5 against a line of 5.5; chance over: ours 52%, Pinnacle 54% | under the minimum edge | `prop|4351852|reb|under|5.5|401909452` |
| Paul George over 3.5 Assists (Pinnacle -102) | Boston Celtics at Detroit Pistons | -0.7% | typical outcome 4 against a line of 3.5; chance over: ours 50%, Pinnacle 47% | under the minimum edge | `prop|4251|ast|over|3.5|401909452` |
| Daniss Jenkins over 2.5 Threes Made (Pinnacle +251) | Boston Celtics at Detroit Pistons | -0.8% | typical outcome 2 against a line of 2.5; chance over: ours 28%, Pinnacle 27% | under the minimum edge | `prop|5107199|fg3m|over|2.5|401909452` |
| Kevin Huerter over 8.5 Points (Pinnacle -115) | Boston Celtics at Detroit Pistons | -0.8% | typical outcome 10 against a line of 8.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|4066372|pts|over|8.5|401909452` |
| Jayson Tatum under 2.5 Threes Made (Pinnacle +104) | Boston Celtics at Detroit Pistons | -1.0% | typical outcome 2 against a line of 2.5; chance over: ours 52%, Pinnacle 54% | under the minimum edge | `prop|4065648|fg3m|under|2.5|401909452` |
| John Collins under 5.5 Rebounds (Pinnacle -129) | Boston Celtics at Detroit Pistons | -1.1% | typical outcome 4 against a line of 5.5; chance over: ours 45%, Pinnacle 47% | under the minimum edge | `prop|3908845|reb|under|5.5|401909452` |
| Isaiah Joe over 14.5 Points (Pinnacle -120) | Boston Celtics at Detroit Pistons | -1.1% | typical outcome 15.9 against a line of 14.5; chance over: ours 53%, Pinnacle 51% | under the minimum edge | `prop|4395702|pts|over|14.5|401909452` |
| Payton Pritchard over 3.5 Assists (Pinnacle -136) | Boston Celtics at Detroit Pistons | -1.4% | typical outcome 4 against a line of 3.5; chance over: ours 56%, Pinnacle 54% | under the minimum edge | `prop|4066354|ast|over|3.5|401909452` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
