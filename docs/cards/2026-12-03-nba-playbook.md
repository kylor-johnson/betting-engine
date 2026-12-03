# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 11-12-0, -0.79 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Miami Heat team total over 121 (-115) | Washington Wizards at Miami Heat | B | tracked, not sent | Miami Heat team total over 121 | Thu 5:30 PM | our handicap Washington Wizards 112.9, Miami Heat 125.3 (market Washington Wizards 110.5, Miami Heat 121.0). Blended at the playbook weight, our team total number is 122.9 against Wagerhouse's 121; win chance 56.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 231 (-110) | Washington Wizards at Miami Heat | +2.5% | 233.3 / 230.6 / 238.2 | under the minimum edge | `401910086|total|over` |
| Atlanta Hawks +2 (-110) | Philadelphia 76ers at Atlanta Hawks | +1.8% | 0.8 / 2.0 / -3.0 | under the minimum edge | `401909450|side|home` |
| Over 222.5 (-110) | San Antonio Spurs at Dallas Mavericks | +1.7% | 224.3 / 222.5 / 227.6 | under the minimum edge | `401909451|total|over` |
| Cleveland Cavaliers team total under 120.5 (-115) | Cleveland Cavaliers at Chicago Bulls | +1.1% | 119.2 / 120.1 / 117.9 | under the minimum edge | `401910087|team_total|away_under` |
| Over 207.5 (-110) | Boston Celtics at Detroit Pistons | +0.8% | 208.9 / 207.5 / 211.6 | under the minimum edge | `401909452|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Jrue Holiday over 4.5 Assists (Pinnacle +120) | Utah Jazz at Portland Trail Blazers | +2.1% | typical outcome 5 against a line of 4.5; chance over: ours 48%, Pinnacle 42%; blowout risk (spread 10.5) (-2% on the projection) | under the minimum edge | `prop|3995|ast|over|4.5|401910089` |
| Keyonte George over 5.5 Assists (Pinnacle +115) | Utah Jazz at Portland Trail Blazers | +1.6% | typical outcome 6 against a line of 5.5; chance over: ours 48%, Pinnacle 43%; out: Josh Green, Svi Mykhailiuk; blowout risk (spread 10.5) (+1% on the projection) | under the minimum edge | `prop|4433627|ast|over|5.5|401910089` |
| Davion Mitchell over 25.5 Pts & Rebs & Asts (Pinnacle +100) | Washington Wizards at Miami Heat | +1.5% | typical outcome 27.9 against a line of 25.5; chance over: ours 51%, Pinnacle 47%; blowout risk (spread 10.5) (-3% on the projection) | under the minimum edge | `prop|4278053|pra|over|25.5|401910086` |
| Josh Giddey under 13.5 Points (Pinnacle -115) | Cleveland Cavaliers at Chicago Bulls | +1.2% | typical outcome 10 against a line of 13.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|4871145|pts|under|13.5|401910087` |
| Jusuf Nurkic over 8.5 Rebounds (Pinnacle +122) | Utah Jazz at Portland Trail Blazers | +0.6% | typical outcome 9 against a line of 8.5; chance over: ours 46%, Pinnacle 42% | under the minimum edge | `prop|3102530|reb|over|8.5|401910089` |
| Klay Thompson over 13.5 Points (Pinnacle -110) | Washington Wizards at Miami Heat | +0.5% | typical outcome 15.1 against a line of 13.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|6475|pts|over|13.5|401910086` |
| Ja Morant over 6.5 Assists (Pinnacle +111) | Utah Jazz at Portland Trail Blazers | +0.4% | typical outcome 7 against a line of 6.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|4279888|ast|over|6.5|401910089` |
| Davion Mitchell over 13.5 Points (Pinnacle -124) | Washington Wizards at Miami Heat | +0.3% | typical outcome 15.9 against a line of 13.5; chance over: ours 56%, Pinnacle 52%; blowout risk (spread 10.5) (-3% on the projection) | under the minimum edge | `prop|4278053|pts|over|13.5|401910086` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -110) | Utah Jazz at Portland Trail Blazers | +0.3% | typical outcome 32.8 against a line of 30.5; chance over: ours 53%, Pinnacle 49%; out: Josh Green, Svi Mykhailiuk; blowout risk (spread 10.5) (+2% on the projection) | under the minimum edge | `prop|4433627|pra|over|30.5|401910089` |
| Meleek Thomas over 1.5 Threes Made (Pinnacle -125) | Cleveland Cavaliers at Chicago Bulls | +0.1% | typical outcome 2 against a line of 1.5; chance over: ours 56%, Pinnacle 52% | under the minimum edge | `prop|5041951|fg3m|over|1.5|401910087` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 224.5 (Utah Jazz at Portland Trail Blazers) | -110 | Wagerhouse 224.5, Pinnacle 225.5 |
