# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-12-0, +1.88 units at the grade's size (-2.50 staked), closing-line value -2.2% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Boston Celtics team total over 105 (-115) | San Antonio Spurs at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 105.5 | Fri 6:00 PM | our handicap San Antonio Spurs 107.4, Boston Celtics 108.8 (market San Antonio Spurs 106.7, Boston Celtics 105.2). Blended at the playbook weight, our team total number is 106.9 against Wagerhouse's 105; win chance 57.1% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Boston Celtics +2 (-110) | San Antonio Spurs at Boston Celtics | +0.2% | 1.3 / 2.1 / -1.4 | under the minimum edge | `401909456|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Victor Wembanyama over 44.5 Pts & Rebs & Asts (Pinnacle -125) | San Antonio Spurs at Boston Celtics | +1.2% | typical outcome 48.7 against a line of 44.5; chance over: ours 57%, Pinnacle 52%; out: Keldon Johnson, Luke Kornet; listed Questionable (official report); not adjusted (+5% on the projection) | under the minimum edge | `prop|5104157|pra|over|44.5|401909456` |
| Dylan Harper under 1.5 Threes Made (Pinnacle -126) | San Antonio Spurs at Boston Celtics | +0.6% | typical outcome 1 against a line of 1.5; chance over: ours 44%, Pinnacle 48%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|5037871|fg3m|under|1.5|401909456` |
| Dylan Harper under 28.5 Pts & Rebs & Asts (Pinnacle -125) | San Antonio Spurs at Boston Celtics | -0.1% | typical outcome 23.9 against a line of 28.5; chance over: ours 45%, Pinnacle 48%; out: Keldon Johnson, Luke Kornet; listed Questionable (official report); not adjusted (+5% on the projection) | under the minimum edge | `prop|5037871|pra|under|28.5|401909456` |
| Victor Wembanyama over 29.5 Points (Pinnacle -125) | San Antonio Spurs at Boston Celtics | -0.5% | typical outcome 31.9 against a line of 29.5; chance over: ours 55%, Pinnacle 52%; out: Keldon Johnson, Luke Kornet; listed Questionable (official report); not adjusted (+5% on the projection) | under the minimum edge | `prop|5104157|pts|over|29.5|401909456` |
| Paul George over 3.5 Assists (Pinnacle -100) | San Antonio Spurs at Boston Celtics | -0.7% | typical outcome 4 against a line of 3.5; chance over: ours 49%, Pinnacle 47% | under the minimum edge | `prop|4251|ast|over|3.5|401909456` |
| Stephon Castle over 30.5 Pts & Rebs & Asts (Pinnacle -101) | San Antonio Spurs at Boston Celtics | -0.8% | typical outcome 31.8 against a line of 30.5; chance over: ours 49%, Pinnacle 47%; out: Keldon Johnson, Luke Kornet (+5% on the projection) | under the minimum edge | `prop|4845367|pra|over|30.5|401909456` |
| Dylan Harper under 4.5 Rebounds (Pinnacle -104) | San Antonio Spurs at Boston Celtics | -0.9% | typical outcome 4 against a line of 4.5; chance over: ours 50%, Pinnacle 52%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|5037871|reb|under|4.5|401909456` |
| Dylan Harper under 18.5 Points (Pinnacle -125) | San Antonio Spurs at Boston Celtics | -1.1% | typical outcome 16 against a line of 18.5; chance over: ours 46%, Pinnacle 48%; out: Keldon Johnson, Luke Kornet; listed Questionable (official report); not adjusted (+5% on the projection) | under the minimum edge | `prop|5037871|pts|under|18.5|401909456` |
| Paul George under 4.5 Rebounds (Pinnacle +118) | San Antonio Spurs at Boston Celtics | -1.2% | typical outcome 4 against a line of 4.5; chance over: ours 55%, Pinnacle 57% | under the minimum edge | `prop|4251|reb|under|4.5|401909456` |
| Devin Vassell under 3.5 Rebounds (Pinnacle +118) | San Antonio Spurs at Boston Celtics | -1.3% | typical outcome 3 against a line of 3.5; chance over: ours 55%, Pinnacle 57% | under the minimum edge | `prop|4395630|reb|under|3.5|401909456` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| San Antonio Spurs at Boston Celtics | San Antonio Spurs -1.5: Tobias Harris (calf) ruled out for Friday's NBA Cup final against Boston (ESPN NBA injury feed, Dec 10 10:28 MT). Sized at the measured regular-out 1.5 (researc | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| San Antonio Spurs at Boston Celtics | total +1: Tobias Harris (calf) ruled out Friday (ESPN NBA injury feed, Dec 10 10:28 MT). A regular, not a star, out: about +1 on the total (research 35). Wembanyama (ques | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
