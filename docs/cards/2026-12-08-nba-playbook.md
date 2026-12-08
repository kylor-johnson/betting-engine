# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-12-0, +0.10 units at the grade's size (-2.50 staked), closing-line value -2.7% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 217 (-110) | San Antonio Spurs at Memphis Grizzlies | +4.8% | 220.2 / 217.2 / 225.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937080|total|over` |
| Boston Celtics team total under 111.5 (-115) | Boston Celtics at Atlanta Hawks | -0.5% | 110.5 / 110.8 / 110.1 | under the minimum edge | `401937079|team_total|away_under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Julian Champagnie over 8.5 Points (Pinnacle +108) | San Antonio Spurs at Memphis Grizzlies | +2.0% | typical outcome 10 against a line of 8.5; chance over: ours 50%, Pinnacle 45%; out: Luke Kornet; blowout risk (spread 9.5) | under the minimum edge | `prop|4592479|pts|over|8.5|401937080` |
| Stephon Castle over 28.5 Pts & Rebs & Asts (Pinnacle -100) | San Antonio Spurs at Memphis Grizzlies | +1.1% | typical outcome 31 against a line of 28.5; chance over: ours 51%, Pinnacle 47%; out: Luke Kornet; blowout risk (spread 9.5) | under the minimum edge | `prop|4845367|pra|over|28.5|401937080` |
| Taylor Hendricks over 7.5 Points (Pinnacle -108) | San Antonio Spurs at Memphis Grizzlies | +0.8% | typical outcome 9 against a line of 7.5; chance over: ours 53%, Pinnacle 49%; out: Ty Jerome (+4% on the projection) | under the minimum edge | `prop|4684806|pts|over|7.5|401937080` |
| Stephon Castle over 16.5 Points (Pinnacle -104) | San Antonio Spurs at Memphis Grizzlies | +0.2% | typical outcome 18 against a line of 16.5; chance over: ours 51%, Pinnacle 48%; out: Luke Kornet; blowout risk (spread 9.5) | under the minimum edge | `prop|4845367|pts|over|16.5|401937080` |
| Stephon Castle over 2.5 Threes Made (Pinnacle +152) | San Antonio Spurs at Memphis Grizzlies | +0.1% | typical outcome 2 against a line of 2.5; chance over: ours 40%, Pinnacle 37%; blowout risk (spread 9.5) (-1% on the projection) | under the minimum edge | `prop|4845367|fg3m|over|2.5|401937080` |
| Onyeka Okongwu under 1.5 Threes Made (Pinnacle +112) | Boston Celtics at Atlanta Hawks | +0.0% | typical outcome 1 against a line of 1.5; chance over: ours 53%, Pinnacle 56% | under the minimum edge | `prop|4431680|fg3m|under|1.5|401937079` |
| Julian Champagnie over 2.5 Threes Made (Pinnacle +139) | San Antonio Spurs at Memphis Grizzlies | -0.4% | typical outcome 2 against a line of 2.5; chance over: ours 41%, Pinnacle 39%; blowout risk (spread 9.5) (-2% on the projection) | under the minimum edge | `prop|4592479|fg3m|over|2.5|401937080` |
| Jalen Johnson under 1.5 Threes Made (Pinnacle -174) | Boston Celtics at Atlanta Hawks | -0.5% | typical outcome 1 against a line of 1.5; chance over: ours 37%, Pinnacle 41% | under the minimum edge | `prop|4701230|fg3m|under|1.5|401937079` |
| Zach Edey under 7.5 Rebounds (Pinnacle -142) | San Antonio Spurs at Memphis Grizzlies | -0.6% | typical outcome 6 against a line of 7.5; chance over: ours 42%, Pinnacle 45% | under the minimum edge | `prop|4600663|reb|under|7.5|401937080` |
| De'Aaron Fox under 13.5 Points (Pinnacle -107) | San Antonio Spurs at Memphis Grizzlies | -0.8% | typical outcome 11.9 against a line of 13.5; chance over: ours 49%, Pinnacle 52%; out: Luke Kornet; blowout risk (spread 9.5) | under the minimum edge | `prop|4066259|pts|under|13.5|401937080` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 215.5 (Boston Celtics at Atlanta Hawks) | -110 | Wagerhouse 215.5, Pinnacle 214.5 |
