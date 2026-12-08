# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-12-0, +0.10 units at the grade's size (-2.50 staked), closing-line value -2.7% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Memphis Grizzlies team total over 105.5 (-115) | San Antonio Spurs at Memphis Grizzlies | +1.7% | 107.0 / 105.2 / 109.7 | under the minimum edge | `401937080|team_total|home_over` |
| Boston Celtics team total under 111.5 (-115) | Boston Celtics at Atlanta Hawks | -0.9% | 110.8 / 111.2 / 110.1 | under the minimum edge | `401937079|team_total|away_under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Zach Edey under 6.5 Rebounds (Pinnacle +116) | San Antonio Spurs at Memphis Grizzlies | -0.0% | typical outcome 6 against a line of 6.5; chance over: ours 54%, Pinnacle 57% | under the minimum edge | `prop|4600663|reb|under|6.5|401937080` |
| Julian Champagnie over 8.5 Points (Pinnacle -127) | San Antonio Spurs at Memphis Grizzlies | -0.0% | typical outcome 11 against a line of 8.5; chance over: ours 56%, Pinnacle 52%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|4592479|pts|over|8.5|401937080` |
| Taylor Hendricks over 1.5 Threes Made (Pinnacle +190) | San Antonio Spurs at Memphis Grizzlies | -0.5% | typical outcome 1 against a line of 1.5; chance over: ours 34%, Pinnacle 32% | under the minimum edge | `prop|4684806|fg3m|over|1.5|401937080` |
| Taylor Hendricks over 7.5 Points (Pinnacle -112) | San Antonio Spurs at Memphis Grizzlies | -0.5% | typical outcome 9 against a line of 7.5; chance over: ours 52%, Pinnacle 49% | under the minimum edge | `prop|4684806|pts|over|7.5|401937080` |
| Stephon Castle over 6.5 Assists (Pinnacle -105) | San Antonio Spurs at Memphis Grizzlies | -0.7% | typical outcome 7 against a line of 6.5; chance over: ours 51%, Pinnacle 48%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|4845367|ast|over|6.5|401937080` |
| Nickeil Alexander-Walker under 3.5 Threes Made (Pinnacle -144) | Boston Celtics at Atlanta Hawks | -1.0% | typical outcome 3 against a line of 3.5; chance over: ours 42%, Pinnacle 45% | under the minimum edge | `prop|4278039|fg3m|under|3.5|401937079` |
| Julian Champagnie over 2.5 Threes Made (Pinnacle +118) | San Antonio Spurs at Memphis Grizzlies | -1.0% | typical outcome 2 against a line of 2.5; chance over: ours 45%, Pinnacle 43%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|4592479|fg3m|over|2.5|401937080` |
| De'Aaron Fox under 13.5 Points (Pinnacle -107) | San Antonio Spurs at Memphis Grizzlies | -1.1% | typical outcome 12 against a line of 13.5; chance over: ours 49%, Pinnacle 52%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|4066259|pts|under|13.5|401937080` |
| Stephon Castle over 16.5 Points (Pinnacle -128) | San Antonio Spurs at Memphis Grizzlies | -1.1% | typical outcome 18.1 against a line of 16.5; chance over: ours 55%, Pinnacle 52%; blowout risk (spread 8.5) | under the minimum edge | `prop|4845367|pts|over|16.5|401937080` |
| Kingston Flemings over 4.5 Assists (Pinnacle -100) | Boston Celtics at Atlanta Hawks | -1.2% | typical outcome 5 against a line of 4.5; chance over: ours 49%, Pinnacle 47%; out: Luguentz Dort (+3% on the projection) | under the minimum edge | `prop|5149077|ast|over|4.5|401937079` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 215.5 (Boston Celtics at Atlanta Hawks) | -110 | Wagerhouse 215.5, Pinnacle 214.5 |
