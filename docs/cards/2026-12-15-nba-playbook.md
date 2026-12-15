# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 23-17-0, +2.09 units at the grade's size (-2.50 staked), closing-line value -1.1% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Under 234 (-110) | Denver Nuggets at Portland Trail Blazers | +1.1% | 232.3 / 233.5 / 230.2 | under the minimum edge | `401910116|total|under` |
| San Antonio Spurs -4.5 (-110) | San Antonio Spurs at Cleveland Cavaliers | +0.5% | 5.4 / 4.7 / 7.8 | under the minimum edge | `401910115|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Tobias Harris over 8.5 Points (Pinnacle +101) | San Antonio Spurs at Cleveland Cavaliers | +4.7% | typical outcome 13.1 against a line of 8.5; chance over: ours 54%, Pinnacle 46%; out: De'Aaron Fox, Keldon Johnson (+6% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|6440|pts|over|8.5|401910115` |
| Victor Wembanyama over 48.5 Pts & Rebs & Asts (Pinnacle -110) | San Antonio Spurs at Cleveland Cavaliers | +2.5% | typical outcome 53.9 against a line of 48.5; chance over: ours 55%, Pinnacle 49%; out: De'Aaron Fox, Keldon Johnson (+6% on the projection) | under the minimum edge | `prop|5104157|pra|over|48.5|401910115` |
| Meleek Thomas over 1.5 Threes Made (Pinnacle +115) | San Antonio Spurs at Cleveland Cavaliers | +1.1% | typical outcome 2 against a line of 1.5; chance over: ours 48%, Pinnacle 43% | under the minimum edge | `prop|5041951|fg3m|over|1.5|401910115` |
| Victor Wembanyama over 31.5 Points (Pinnacle -118) | San Antonio Spurs at Cleveland Cavaliers | +0.9% | typical outcome 35.5 against a line of 31.5; chance over: ours 55%, Pinnacle 51%; out: De'Aaron Fox, Keldon Johnson (+6% on the projection) | under the minimum edge | `prop|5104157|pts|over|31.5|401910115` |
| Nikola Jokic under 45.5 Pts & Rebs & Asts (Pinnacle -122) | Denver Nuggets at Portland Trail Blazers | +0.8% | typical outcome 39.3 against a line of 45.5; chance over: ours 44%, Pinnacle 49% | under the minimum edge | `prop|3112335|pra|under|45.5|401910116` |
| Nikola Jokic under 1.5 Threes Made (Pinnacle -112) | Denver Nuggets at Portland Trail Blazers | -0.1% | typical outcome 1 against a line of 1.5; chance over: ours 47%, Pinnacle 51% | under the minimum edge | `prop|3112335|fg3m|under|1.5|401910116` |
| Devin Vassell over 3.5 Assists (Pinnacle +144) | San Antonio Spurs at Cleveland Cavaliers | -0.2% | typical outcome 3 against a line of 3.5; chance over: ours 41%, Pinnacle 38%; out: De'Aaron Fox, Keldon Johnson (+5% on the projection) | under the minimum edge | `prop|4395630|ast|over|3.5|401910115` |
| Nikola Jokic under 24.5 Points (Pinnacle -110) | Denver Nuggets at Portland Trail Blazers | -0.2% | typical outcome 21.9 against a line of 24.5; chance over: ours 48%, Pinnacle 51% | under the minimum edge | `prop|3112335|pts|under|24.5|401910116` |
| Julian Strawther over 8.5 Points (Pinnacle -111) | Denver Nuggets at Portland Trail Blazers | -0.3% | typical outcome 10 against a line of 8.5; chance over: ours 52%, Pinnacle 49% | under the minimum edge | `prop|4432181|pts|over|8.5|401910116` |
| Stephon Castle over 31.5 Pts & Rebs & Asts (Pinnacle -106) | San Antonio Spurs at Cleveland Cavaliers | -0.4% | typical outcome 33 against a line of 31.5; chance over: ours 51%, Pinnacle 48%; out: De'Aaron Fox, Keldon Johnson (+6% on the projection) | under the minimum edge | `prop|4845367|pra|over|31.5|401910115` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 234 (Denver Nuggets at Portland Trail Blazers) | -110 | Wagerhouse 234, Pinnacle 233 |
