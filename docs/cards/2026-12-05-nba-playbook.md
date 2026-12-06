# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Portland Trail Blazers -4 (-110) | Memphis Grizzlies at Portland Trail Blazers | +0.1% | -4.7 / -3.8 / -7.4 | under the minimum edge | `401909453|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ty Jerome over 4.5 Assists (Pinnacle +109) | Memphis Grizzlies at Portland Trail Blazers | -0.1% | typical outcome 5 against a line of 4.5; chance over: ours 48%, Pinnacle 45% | under the minimum edge | `prop|4065733|ast|over|4.5|401909453` |
| Cam Spencer over 4.5 Assists (Pinnacle -159) | Memphis Grizzlies at Portland Trail Blazers | -0.3% | typical outcome 6 against a line of 4.5; chance over: ours 61%, Pinnacle 57% | under the minimum edge | `prop|4433083|ast|over|4.5|401909453` |
| Deni Avdija under 26.5 Points (Pinnacle -117) | Memphis Grizzlies at Portland Trail Blazers | -0.4% | typical outcome 24 against a line of 26.5; chance over: ours 47%, Pinnacle 50%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4683021|pts|under|26.5|401909453` |
| Scoot Henderson under 15.5 Points (Pinnacle -112) | Memphis Grizzlies at Portland Trail Blazers | -0.6% | typical outcome 13 against a line of 15.5; chance over: ours 48%, Pinnacle 51%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4683678|pts|under|15.5|401909453` |
| Deni Avdija under 40.5 Pts & Rebs & Asts (Pinnacle -115) | Memphis Grizzlies at Portland Trail Blazers | -0.8% | typical outcome 36 against a line of 40.5; chance over: ours 47%, Pinnacle 50%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4683021|pra|under|40.5|401909453` |
| Scoot Henderson under 1.5 Threes Made (Pinnacle +113) | Memphis Grizzlies at Portland Trail Blazers | -0.8% | typical outcome 1 against a line of 1.5; chance over: ours 54%, Pinnacle 56% | under the minimum edge | `prop|4683678|fg3m|under|1.5|401909453` |
| Kris Murray under 6.5 Points (Pinnacle -104) | Memphis Grizzlies at Portland Trail Blazers | -1.0% | typical outcome 6 against a line of 6.5; chance over: ours 50%, Pinnacle 52% | under the minimum edge | `prop|4594326|pts|under|6.5|401909453` |
| Kris Murray under 4.5 Rebounds (Pinnacle -163) | Memphis Grizzlies at Portland Trail Blazers | -1.1% | typical outcome 3 against a line of 4.5; chance over: ours 39%, Pinnacle 42% | under the minimum edge | `prop|4594326|reb|under|4.5|401909453` |
| Ja Morant under 3.5 Rebounds (Pinnacle -139) | Memphis Grizzlies at Portland Trail Blazers | -1.1% | typical outcome 3 against a line of 3.5; chance over: ours 43%, Pinnacle 46% | under the minimum edge | `prop|4279888|reb|under|3.5|401909453` |
| Cedric Coward under 16.5 Points (Pinnacle +106) | Memphis Grizzlies at Portland Trail Blazers | -1.1% | typical outcome 15.1 against a line of 16.5; chance over: ours 53%, Pinnacle 55% | under the minimum edge | `prop|4903027|pts|under|16.5|401909453` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Memphis Grizzlies at Portland Trail Blazers | Portland Trail Blazers -1.5: Jrue Holiday (shoulder) has been ruled out for Saturday's game against the Grizzlies (ESPN NBA injury feed, Dec 5 14:00 MT). He played Thursday against Utah (he | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Memphis Grizzlies at Portland Trail Blazers | total +1: Jrue Holiday (shoulder) ruled out for Saturday against Memphis (ESPN NBA injury feed, Dec 5 14:00 MT). A non-star regular out moves the total up about 1 point ( | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
