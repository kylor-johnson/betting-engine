# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Detroit Pistons team total over 100.5 (-115) | Boston Celtics at Detroit Pistons | +4.2% | 102.7 / 100.5 / 106.0 | CHECK held: The market knows what the model may be underweighting: Detroit is without Cade Cunningham (knee), ruled out for Saturday against Boston (ESPN feed, Dec 4 15:19 MT; he was also out Wednesday, ESPN feed Dec 2 11:05 MT), and Jalen Duren (ankle, out at least another week, ESPN feed Dec 2 13:03 MT). DraftKings opened Detroit +2.5 and the spread is now +5.5, a move that fits the star being out. Nothing found that the low Detroit team total has wrong. | `401909452|team_total|home_over` |
| Over 223 (-110) | Memphis Grizzlies at Portland Trail Blazers | +0.8% | 224.3 / 223.4 / 226.1 | under the minimum edge | `401909453|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Kevin Huerter over 8.5 Points (Pinnacle +104) | Boston Celtics at Detroit Pistons | +0.7% | typical outcome 10 against a line of 8.5; chance over: ours 50%, Pinnacle 46% | under the minimum edge | `prop|4066372|pts|over|8.5|401909452` |
| Cam Spencer over 4.5 Assists (Pinnacle -159) | Memphis Grizzlies at Portland Trail Blazers | -0.2% | typical outcome 6 against a line of 4.5; chance over: ours 61%, Pinnacle 57% | under the minimum edge | `prop|4433083|ast|over|4.5|401909453` |
| Ty Jerome over 4.5 Assists (Pinnacle +109) | Memphis Grizzlies at Portland Trail Blazers | -0.2% | typical outcome 5 against a line of 4.5; chance over: ours 48%, Pinnacle 45% | under the minimum edge | `prop|4065733|ast|over|4.5|401909453` |
| Ja Morant under 30.5 Pts & Rebs & Asts (Pinnacle -115) | Memphis Grizzlies at Portland Trail Blazers | -0.4% | typical outcome 27 against a line of 30.5; chance over: ours 47%, Pinnacle 50%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4279888|pra|under|30.5|401909453` |
| Neemias Queta over 9.5 Points (Pinnacle +101) | Boston Celtics at Detroit Pistons | -0.6% | typical outcome 10 against a line of 9.5; chance over: ours 49%, Pinnacle 47% | under the minimum edge | `prop|4397424|pts|over|9.5|401909452` |
| Scoot Henderson under 15.5 Points (Pinnacle -112) | Memphis Grizzlies at Portland Trail Blazers | -0.6% | typical outcome 13 against a line of 15.5; chance over: ours 48%, Pinnacle 51%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4683678|pts|under|15.5|401909453` |
| Sam Hauser over 6.5 Points (Pinnacle +103) | Boston Celtics at Detroit Pistons | -0.6% | typical outcome 7 against a line of 6.5; chance over: ours 49%, Pinnacle 46% | under the minimum edge | `prop|4065804|pts|over|6.5|401909452` |
| Deni Avdija under 26.5 Points (Pinnacle -117) | Memphis Grizzlies at Portland Trail Blazers | -0.7% | typical outcome 24.1 against a line of 26.5; chance over: ours 47%, Pinnacle 50%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4683021|pts|under|26.5|401909453` |
| Jaylen Wells over 9.5 Points (Pinnacle +105) | Memphis Grizzlies at Portland Trail Blazers | -0.8% | typical outcome 10 against a line of 9.5; chance over: ours 48%, Pinnacle 46% | under the minimum edge | `prop|5112087|pts|over|9.5|401909453` |
| Ja Morant under 19.5 Points (Pinnacle -111) | Memphis Grizzlies at Portland Trail Blazers | -0.8% | typical outcome 17 against a line of 19.5; chance over: ours 48%, Pinnacle 51%; out: Jrue Holiday (+4% on the projection) | under the minimum edge | `prop|4279888|pts|under|19.5|401909453` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Memphis Grizzlies at Portland Trail Blazers | Portland Trail Blazers -1.5: Jrue Holiday (shoulder) has been ruled out for Saturday's game against the Grizzlies (ESPN NBA injury feed, Dec 5 14:00 MT). He played Thursday against Utah (he | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Memphis Grizzlies at Portland Trail Blazers | total +1: Jrue Holiday (shoulder) ruled out for Saturday against Memphis (ESPN NBA injury feed, Dec 5 14:00 MT). A non-star regular out moves the total up about 1 point ( | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 206 (Boston Celtics at Detroit Pistons) | -110 | Wagerhouse 206, Pinnacle 207 |
