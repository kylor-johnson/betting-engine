# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 23-17-0, +2.09 units at the grade's size (-2.50 staked), closing-line value -1.1% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Denver Nuggets team total under 117.5 (-115) | Denver Nuggets at Portland Trail Blazers | +3.0% | 115.7 / 115.7 / 114.2 | under the minimum edge | `401910116|team_total|away_under` |
| San Antonio Spurs -4.5 (-110) | San Antonio Spurs at Cleveland Cavaliers | +0.5% | 5.5 / 4.7 / 7.8 | under the minimum edge | `401910115|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Victor Wembanyama over 32.5 Points (Pinnacle -101) | San Antonio Spurs at Cleveland Cavaliers | +1.4% | typical outcome 35.6 against a line of 32.5; chance over: ours 52%, Pinnacle 47%; out: De'Aaron Fox, Keldon Johnson (+6% on the projection) | under the minimum edge | `prop|5104157|pts|over|32.5|401910115` |
| Meleek Thomas over 1.5 Threes Made (Pinnacle +115) | San Antonio Spurs at Cleveland Cavaliers | +1.1% | typical outcome 2 against a line of 1.5; chance over: ours 48%, Pinnacle 43% | under the minimum edge | `prop|5041951|fg3m|over|1.5|401910115` |
| Dylan Harper under 4.5 Assists (Pinnacle -104) | San Antonio Spurs at Cleveland Cavaliers | -0.5% | typical outcome 4 against a line of 4.5; chance over: ours 49%, Pinnacle 52%; out: De'Aaron Fox, Keldon Johnson; listed Questionable (official report); not adjusted (+5% on the projection) | under the minimum edge | `prop|5037871|ast|under|4.5|401910115` |
| Stephon Castle over 17.5 Points (Pinnacle -118) | San Antonio Spurs at Cleveland Cavaliers | -0.6% | typical outcome 19.1 against a line of 17.5; chance over: ours 53%, Pinnacle 51%; out: De'Aaron Fox, Keldon Johnson (+6% on the projection) | under the minimum edge | `prop|4845367|pts|over|17.5|401910115` |
| Victor Wembanyama over 2.5 Threes Made (Pinnacle +124) | San Antonio Spurs at Cleveland Cavaliers | -1.0% | typical outcome 2 against a line of 2.5; chance over: ours 44%, Pinnacle 42% | under the minimum edge | `prop|5104157|fg3m|over|2.5|401910115` |
| James Harden over 2.5 Threes Made (Pinnacle +111) | San Antonio Spurs at Cleveland Cavaliers | -1.4% | typical outcome 2 against a line of 2.5; chance over: ours 46%, Pinnacle 44% | under the minimum edge | `prop|3992|fg3m|over|2.5|401910115` |
| Donovan Mitchell over 4.5 Assists (Pinnacle +112) | San Antonio Spurs at Cleveland Cavaliers | -1.5% | typical outcome 4 against a line of 4.5; chance over: ours 46%, Pinnacle 44% | under the minimum edge | `prop|3908809|ast|over|4.5|401910115` |
| Stephon Castle over 1.5 Threes Made (Pinnacle -178) | San Antonio Spurs at Cleveland Cavaliers | -1.6% | typical outcome 2 against a line of 1.5; chance over: ours 62%, Pinnacle 60% | under the minimum edge | `prop|4845367|fg3m|over|1.5|401910115` |
| Evan Mobley under 15.5 Points (Pinnacle -112) | San Antonio Spurs at Cleveland Cavaliers | -2.0% | typical outcome 14.9 against a line of 15.5; chance over: ours 49%, Pinnacle 51% | under the minimum edge | `prop|4432158|pts|under|15.5|401910115` |
| Jarrett Allen over 10.5 Points (Pinnacle -118) | San Antonio Spurs at Cleveland Cavaliers | -2.1% | typical outcome 11 against a line of 10.5; chance over: ours 52%, Pinnacle 51% | under the minimum edge | `prop|4066328|pts|over|10.5|401910115` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
