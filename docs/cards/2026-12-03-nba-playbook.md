# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 11-12-0, -0.79 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 222.5 (-110) | San Antonio Spurs at Dallas Mavericks | +2.4% | 224.6 / 223.0 / 227.6 | under the minimum edge | `401909451|total|over` |
| Atlanta Hawks +1.5 (-110) | Philadelphia 76ers at Atlanta Hawks | +1.8% | 0.2 / 1.2 / -3.0 | under the minimum edge | `401909450|side|home` |
| Over 207.5 (-110) | Boston Celtics at Detroit Pistons | +0.8% | 208.9 / 207.5 / 211.6 | under the minimum edge | `401909452|total|over` |
| Over 226 (-110) | Utah Jazz at Portland Trail Blazers | +0.4% | 227.4 / 226.6 / 228.9 | under the minimum edge | `401910089|total|over` |
| Portland Trail Blazers -4.5 (-110) | Memphis Grizzlies at Portland Trail Blazers | -0.2% | -5.1 / -4.5 / -7.1 | under the minimum edge | `401909453|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Keyonte George over 5.5 Assists (Pinnacle +119) | Utah Jazz at Portland Trail Blazers | +1.8% | typical outcome 6 against a line of 5.5; chance over: ours 47%, Pinnacle 43%; out: Svi Mykhailiuk, Josh Green; blowout risk (spread 10.5) (+1% on the projection) | under the minimum edge | `prop|4433627|ast|over|5.5|401910089` |
| Jrue Holiday over 4.5 Assists (Pinnacle +115) | Utah Jazz at Portland Trail Blazers | +1.1% | typical outcome 5 against a line of 4.5; chance over: ours 48%, Pinnacle 44%; out: Robert Williams III; blowout risk (spread 10.5) (-1% on the projection) | under the minimum edge | `prop|3995|ast|over|4.5|401910089` |
| Ja Morant over 6.5 Assists (Pinnacle +119) | Utah Jazz at Portland Trail Blazers | +0.9% | typical outcome 7 against a line of 6.5; chance over: ours 47%, Pinnacle 43%; out: Robert Williams III (+1% on the projection) | under the minimum edge | `prop|4279888|ast|over|6.5|401910089` |
| Keyonte George over 29.5 Pts & Rebs & Asts (Pinnacle -120) | Utah Jazz at Portland Trail Blazers | +0.8% | typical outcome 32.8 against a line of 29.5; chance over: ours 55%, Pinnacle 51%; out: Svi Mykhailiuk, Josh Green; blowout risk (spread 10.5) (+2% on the projection) | under the minimum edge | `prop|4433627|pra|over|29.5|401910089` |
| Jusuf Nurkic over 8.5 Points (Pinnacle -125) | Utah Jazz at Portland Trail Blazers | -0.9% | typical outcome 10 against a line of 8.5; chance over: ours 55%, Pinnacle 52%; out: Svi Mykhailiuk, Josh Green (+5% on the projection) | under the minimum edge | `prop|3102530|pts|over|8.5|401910089` |
| Keyonte George over 20.5 Points (Pinnacle -118) | Utah Jazz at Portland Trail Blazers | -0.9% | typical outcome 22 against a line of 20.5; chance over: ours 53%, Pinnacle 51%; out: Svi Mykhailiuk, Josh Green; blowout risk (spread 10.5) (+2% on the projection) | under the minimum edge | `prop|4433627|pts|over|20.5|401910089` |
| Keyonte George over 3.5 Rebounds (Pinnacle -105) | Utah Jazz at Portland Trail Blazers | -1.1% | typical outcome 4 against a line of 3.5; chance over: ours 50%, Pinnacle 48%; blowout risk (spread 10.5) (-3% on the projection) | under the minimum edge | `prop|4433627|reb|over|3.5|401910089` |
| Brice Sensabaugh under 15.5 Points (Pinnacle -122) | Utah Jazz at Portland Trail Blazers | -1.2% | typical outcome 13 against a line of 15.5; chance over: ours 46%, Pinnacle 49%; out: Svi Mykhailiuk, Josh Green (+5% on the projection) | under the minimum edge | `prop|5105839|pts|under|15.5|401910089` |
| Ja Morant under 3.5 Rebounds (Pinnacle -146) | Utah Jazz at Portland Trail Blazers | -1.5% | typical outcome 3 against a line of 3.5; chance over: ours 42%, Pinnacle 45% | under the minimum edge | `prop|4279888|reb|under|3.5|401910089` |
| Toumani Camara under 4.5 Rebounds (Pinnacle -103) | Utah Jazz at Portland Trail Blazers | -1.6% | typical outcome 4 against a line of 4.5; chance over: ours 51%, Pinnacle 53%; blowout risk (spread 10.5) (-3% on the projection) | under the minimum edge | `prop|4431736|reb|under|4.5|401910089` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 224.5 (Utah Jazz at Portland Trail Blazers) | -110 | Wagerhouse 224.5, Pinnacle 225.5 |
