# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 23-17-0, +2.09 units at the grade's size (-2.50 staked), closing-line value -1.1% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| San Antonio Spurs -5.5 (-110) | San Antonio Spurs at Cleveland Cavaliers | +1.0% | 6.5 / 6.0 / 7.8 | under the minimum edge | `401910115|side|away` |
| Portland Trail Blazers +2 (-110) | Denver Nuggets at Portland Trail Blazers | +0.7% | 1.1 / 2.0 / -1.7 | under the minimum edge | `401910116|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Tobias Harris over 8.5 Points (Pinnacle +103) | San Antonio Spurs at Cleveland Cavaliers | +5.9% | typical outcome 14.1 against a line of 8.5; chance over: ours 55%, Pinnacle 46%; out: Keldon Johnson, De'Aaron Fox, Dylan Harper (+11% on the projection) | CHECK held: The market knows something the model does not: Tobias Harris only just came back from a long absence. He made his season debut Sunday against the Clippers after missing the preseason and the start of the season with a calf strain (ESPN headline, Dec 13), and played 15 minutes for 6 points. His ESPN page says he will likely need time to build his conditioning and that his minutes are worth monitoring. A line of 8.5 assumes about that limited role, even with Fox and Keldon Johnson out. The model's 13.1 looks to come from a full-minutes baseline that one 15-minute game cannot support, so I found nothing that says the market is wrong. | `prop|6440|pts|over|8.5|401910115` |
| Nikola Jokic under 45.5 Pts & Rebs & Asts (Pinnacle -114) | Denver Nuggets at Portland Trail Blazers | +1.6% | typical outcome 39.3 against a line of 45.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|3112335|pra|under|45.5|401910116` |
| Victor Wembanyama over 31.5 Points (Pinnacle -136) | San Antonio Spurs at Cleveland Cavaliers | +0.9% | typical outcome 37.2 against a line of 31.5; chance over: ours 59%, Pinnacle 54%; out: Keldon Johnson, De'Aaron Fox, Dylan Harper (+11% on the projection) | under the minimum edge | `prop|5104157|pts|over|31.5|401910115` |
| Nikola Jokic under 24.5 Points (Pinnacle +114) | Denver Nuggets at Portland Trail Blazers | +0.9% | typical outcome 22.2 against a line of 24.5; chance over: ours 52%, Pinnacle 56% | under the minimum edge | `prop|3112335|pts|under|24.5|401910116` |
| Stephon Castle over 17.5 Points (Pinnacle -123) | San Antonio Spurs at Cleveland Cavaliers | +0.8% | typical outcome 20.9 against a line of 17.5; chance over: ours 56%, Pinnacle 52%; out: Keldon Johnson, De'Aaron Fox, Dylan Harper (+11% on the projection) | under the minimum edge | `prop|4845367|pts|over|17.5|401910115` |
| Julian Strawther over 8.5 Points (Pinnacle -102) | Denver Nuggets at Portland Trail Blazers | +0.6% | typical outcome 10 against a line of 8.5; chance over: ours 51%, Pinnacle 47% | under the minimum edge | `prop|4432181|pts|over|8.5|401910116` |
| Scoot Henderson under 15.5 Points (Pinnacle -103) | Denver Nuggets at Portland Trail Blazers | +0.4% | typical outcome 13 against a line of 15.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4683678|pts|under|15.5|401910116` |
| Donovan Clingan under 12.5 Points (Pinnacle +111) | Denver Nuggets at Portland Trail Blazers | +0.1% | typical outcome 11 against a line of 12.5; chance over: ours 53%, Pinnacle 56% | under the minimum edge | `prop|5105565|pts|under|12.5|401910116` |
| Nikola Jokic under 1.5 Threes Made (Pinnacle +104) | Denver Nuggets at Portland Trail Blazers | -0.1% | typical outcome 1 against a line of 1.5; chance over: ours 51%, Pinnacle 54% | under the minimum edge | `prop|3112335|fg3m|under|1.5|401910116` |
| Christian Braun over 1.5 Threes Made (Pinnacle +131) | Denver Nuggets at Portland Trail Blazers | -0.2% | typical outcome 1 against a line of 1.5; chance over: ours 43%, Pinnacle 40% | under the minimum edge | `prop|4431767|fg3m|over|1.5|401910116` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| San Antonio Spurs at Cleveland Cavaliers | San Antonio Spurs -1.5: De'Aaron Fox (right hamstring strain, 29.6 minutes a game per ESPN) is expected to miss several weeks (Shams Charania, ESPN; ESPN feed Dec 14 10:28 MT), so he i | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| San Antonio Spurs at Cleveland Cavaliers | total +1: De'Aaron Fox out (Shams Charania, ESPN; feed Dec 14 10:28 MT). A non-star regular out raises the total about 1 (research 35, decision 0053). Separate entry from | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Denver Nuggets at Portland Trail Blazers | Portland Trail Blazers -3: Jrue Holiday (shoulder, 28.0 minutes a game per ESPN) is ruled out Tuesday against Denver and Damian Lillard (calf, 29.9 minutes) is listed doubtful (ESPN Blaze | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Denver Nuggets at Portland Trail Blazers | total +2: Jrue Holiday out and Damian Lillard doubtful for Portland (ESPN Blazers injury page; feed Dec 14 18:06 MT). Two non-star regulars out, about +1 each on the tota | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 222.5 (San Antonio Spurs at Cleveland Cavaliers) | -110 | Wagerhouse 222.5, Pinnacle 223.5 |
| Wagerhouse trailing Pinnacle | Under 234 (Denver Nuggets at Portland Trail Blazers) | -110 | Wagerhouse 234, Pinnacle 233 |
