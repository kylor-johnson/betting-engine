# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Sacramento Kings team total over 113 (-115) | New Orleans Pelicans at Sacramento Kings | B | $12.5 | Sacramento Kings team total over 113.5 | Mon 8:00 PM | our handicap New Orleans Pelicans 117.0, Sacramento Kings 116.0 (market New Orleans Pelicans 115.6, Sacramento Kings 112.7). Blended at the playbook weight, our team total number is 115.1 against Wagerhouse's 113; win chance 57.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Milwaukee Bucks team total under 111 (-115) | San Antonio Spurs at Milwaukee Bucks | +2.3% | 109.4 / 110.8 / 107.4 | under the minimum edge | `401910066|team_total|home_under` |
| Over 230.5 (-110) | New Orleans Pelicans at Sacramento Kings | +0.7% | 231.9 / 231.4 / 233.0 | under the minimum edge | `401910067|total|over` |
| Over 220 (-110) | Boston Celtics at Dallas Mavericks | -1.4% | 220.4 / 219.8 / 221.4 | under the minimum edge | `401910065|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| De'Aaron Fox under 15.5 Points (Pinnacle +112) | San Antonio Spurs at Milwaukee Bucks | +5.0% | typical outcome 10 against a line of 15.5; chance over: ours 48%, Pinnacle 56%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back (+7% on the projection) | CHECK held: Victor Wembanyama (back) and Dylan Harper (hip management) were ruled out at 12:27 MT and Pinnacle's spread has moved 4.5 points since. Without them, Fox's usage goes up, which is why Pinnacle puts his over at 55%. Keldon Johnson is also questionable. The model's typical outcome of 10 is the outlier, not the market. Nothing sourced points to a minutes limit or a reduced role for Fox. | `prop|4066259|pts|under|15.5|401910066` |
| De'Aaron Fox under 1.5 Threes Made (Pinnacle -134) | San Antonio Spurs at Milwaukee Bucks | +2.8% | typical outcome 0 against a line of 1.5; chance over: ours 40%, Pinnacle 46%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4066259|fg3m|under|1.5|401910066` |
| Devin Vassell under 16.5 Points (Pinnacle -118) | San Antonio Spurs at Milwaukee Bucks | +2.3% | typical outcome 11 against a line of 16.5; chance over: ours 44%, Pinnacle 49%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back (+7% on the projection) | under the minimum edge | `prop|4395630|pts|under|16.5|401910066` |
| Derrick White under 14.5 Points (Pinnacle -106) | Boston Celtics at Dallas Mavericks | +1.8% | typical outcome 11 against a line of 14.5; chance over: ours 47%, Pinnacle 52%; out: Paul George; second night of a back-to-back (+2% on the projection) | under the minimum edge | `prop|3078576|pts|under|14.5|401910065` |
| Kel'el Ware under 8.5 Rebounds (Pinnacle +121) | San Antonio Spurs at Milwaukee Bucks | +1.7% | typical outcome 7.1 against a line of 8.5; chance over: ours 53%, Pinnacle 58% | under the minimum edge | `prop|5105623|reb|under|8.5|401910066` |
| Tyler Herro over 20.5 Points (Pinnacle -119) | San Antonio Spurs at Milwaukee Bucks | +1.6% | typical outcome 24.9 against a line of 20.5; chance over: ours 56%, Pinnacle 51%; out: Kasparas Jakucionis, Jaime Jaquez Jr., Myles Turner (+9% on the projection) | under the minimum edge | `prop|4395725|pts|over|20.5|401910066` |
| Julian Champagnie under 6.5 Rebounds (Pinnacle -144) | San Antonio Spurs at Milwaukee Bucks | +1.5% | typical outcome 5 against a line of 6.5; chance over: ours 40%, Pinnacle 45% | under the minimum edge | `prop|4592479|reb|under|6.5|401910066` |
| Devin Vassell under 2.5 Threes Made (Pinnacle -136) | San Antonio Spurs at Milwaukee Bucks | +1.0% | typical outcome 1 against a line of 2.5; chance over: ours 41%, Pinnacle 46%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4395630|fg3m|under|2.5|401910066` |
| Stephon Castle under 22.5 Points (Pinnacle -115) | San Antonio Spurs at Milwaukee Bucks | +1.0% | typical outcome 19.1 against a line of 22.5; chance over: ours 46%, Pinnacle 50%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back (+7% on the projection) | under the minimum edge | `prop|4845367|pts|under|22.5|401910066` |
| Cooper Flagg over 35.5 Pts & Rebs & Asts (Pinnacle -115) | Boston Celtics at Dallas Mavericks | +0.9% | typical outcome 38.5 against a line of 35.5; chance over: ours 54%, Pinnacle 50%; out: Caleb Martin (+2% on the projection) | under the minimum edge | `prop|5041939|pra|over|35.5|401910065` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Boston Celtics at Dallas Mavericks | Boston Celtics -1.5: Paul George (rest) ruled out for Monday at Dallas, Justin Turpin of WEEI.com (ESPN feed Nov 30 12:22 MT). Starter out; size not measured, starter range 1 to 2.  | NO: not applied: the research agent marked this game Pass, decision 0044 |
| San Antonio Spurs at Milwaukee Bucks | San Antonio Spurs -4: Victor Wembanyama (back) and Dylan Harper (hip management) ruled out for Monday at Milwaukee (ESPN feed Nov 30 12:27 MT, official report). Star plus rotation gu | NO: priced: Pinnacle moved -5 since the news |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 219.5 (Boston Celtics at Dallas Mavericks) | -110 | Wagerhouse 219.5, Pinnacle 218.5 |
| Wagerhouse trailing Pinnacle | Under 228 (San Antonio Spurs at Milwaukee Bucks) | -110 | Wagerhouse 228, Pinnacle 227 |
