# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Detroit Pistons team total over 110.5 (-115) | Denver Nuggets at Detroit Pistons | B | $12.5 | Detroit Pistons team total over 111 | Mon 5:00 PM | our handicap Denver Nuggets 111.4, Detroit Pistons 115.1 (market Denver Nuggets 108.4, Detroit Pistons 110.9). Blended at the playbook weight, our team total number is 112.4 against Wagerhouse's 110.5; win chance 56.6% against 53.5% needed. |
| Sacramento Kings team total over 113 (-115) | New Orleans Pelicans at Sacramento Kings | B | $12.5 | Sacramento Kings team total over 113.5 | Mon 8:00 PM | our handicap New Orleans Pelicans 117.0, Sacramento Kings 116.0 (market New Orleans Pelicans 115.6, Sacramento Kings 112.7). Blended at the playbook weight, our team total number is 115.1 against Wagerhouse's 113; win chance 57.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Charlotte Hornets team total over 109 (-115) | Washington Wizards at Charlotte Hornets | +5.2% | 111.5 / 108.3 / 116.4 | CHECK held: Checked the 15:00 MT feed for both teams: Charlotte is still without Kon Knueppel (hamstring, out since Nov 8) and Dennis Schroder (hamstring, out since Nov 24), and Washington's absences (Watkins, Champagnie, Vukcevic) are long-term. Nothing new was published today for either team, so the market's Charlotte number already carries all of it. Finding nothing is a hold. | `401910061|team_total|home_over` |
| Over 218.5 (-110) | Denver Nuggets at Detroit Pistons | +3.3% | 221.2 / 218.3 / 226.5 | CHECK held: The market knows more than the model here. Cade Cunningham (knee) was ruled out on the feed at 11:20 MT and Jalen Duren (hamstring, out since the Oct 23 strain) at 11:25 MT. Duncan Robinson, Kevin Huerter and Paul Reed are questionable for Detroit. Denver lists Jamal Murray, Aaron Gordon, Christian Braun and DeMar DeRozan as questionable (11:29 to 11:32 MT), and Spencer Jones is out. Pinnacle's total moved only half a point after the Cunningham news, so it was already expected. With this many creators out or in doubt on a back-to-back, nothing supports an over above the market. | `401910062|total|over` |
| Los Angeles Lakers team total under 108 (-115) | Los Angeles Lakers at Houston Rockets | +1.5% | 106.5 / 107.4 / 105.2 | under the minimum edge | `401910064|team_total|away_under` |
| Brooklyn Nets team total over 108 (-115) | Oklahoma City Thunder at Brooklyn Nets | +1.2% | 109.4 / 108.6 / 110.7 | under the minimum edge | `401910063|team_total|home_over` |
| Milwaukee Bucks team total under 110 (-115) | San Antonio Spurs at Milwaukee Bucks | +1.0% | 108.8 / 109.7 / 107.4 | under the minimum edge | `401910066|team_total|home_under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| De'Aaron Fox under 15.5 Points (Pinnacle +112) | San Antonio Spurs at Milwaukee Bucks | +5.3% | typical outcome 10 against a line of 15.5; chance over: ours 48%, Pinnacle 56%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back (+7% on the projection) | CHECK held: Victor Wembanyama (back) and Dylan Harper (hip management) were ruled out at 12:27 MT and Pinnacle's spread has moved 4.5 points since. Without them, Fox's usage goes up, which is why Pinnacle puts his over at 55%. Keldon Johnson is also questionable. The model's typical outcome of 10 is the outlier, not the market. Nothing sourced points to a minutes limit or a reduced role for Fox. | `prop|4066259|pts|under|15.5|401910066` |
| Devin Vassell under 16.5 Points (Pinnacle -118) | San Antonio Spurs at Milwaukee Bucks | +2.5% | typical outcome 11 against a line of 16.5; chance over: ours 43%, Pinnacle 49%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back (+7% on the projection) | under the minimum edge | `prop|4395630|pts|under|16.5|401910066` |
| Derrick White under 14.5 Points (Pinnacle -106) | Boston Celtics at Dallas Mavericks | +2.2% | typical outcome 11 against a line of 14.5; chance over: ours 46%, Pinnacle 52%; out: Paul George; second night of a back-to-back (+2% on the projection) | under the minimum edge | `prop|3078576|pts|under|14.5|401910065` |
| Walker Kessler over 10.5 Rebounds (Pinnacle +129) | Los Angeles Lakers at Houston Rockets | +1.9% | typical outcome 11.1 against a line of 10.5; chance over: ours 46%, Pinnacle 41% | under the minimum edge | `prop|4433136|reb|over|10.5|401910064` |
| Julian Champagnie under 6.5 Rebounds (Pinnacle -138) | San Antonio Spurs at Milwaukee Bucks | +1.6% | typical outcome 4 against a line of 6.5; chance over: ours 40%, Pinnacle 46% | under the minimum edge | `prop|4592479|reb|under|6.5|401910066` |
| Tyler Herro over 30.5 Pts & Rebs & Asts (Pinnacle -106) | San Antonio Spurs at Milwaukee Bucks | +1.2% | typical outcome 33.2 against a line of 30.5; chance over: ours 53%, Pinnacle 48%; out: Kasparas Jakucionis, Myles Turner (+5% on the projection) | under the minimum edge | `prop|4395725|pra|over|30.5|401910066` |
| Tyler Herro over 20.5 Points (Pinnacle -114) | San Antonio Spurs at Milwaukee Bucks | +1.1% | typical outcome 23.2 against a line of 20.5; chance over: ours 54%, Pinnacle 50%; out: Kasparas Jakucionis, Myles Turner (+5% on the projection) | under the minimum edge | `prop|4395725|pts|over|20.5|401910066` |
| Stephon Castle under 22.5 Points (Pinnacle -115) | San Antonio Spurs at Milwaukee Bucks | +1.0% | typical outcome 18.9 against a line of 22.5; chance over: ours 45%, Pinnacle 50%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back (+7% on the projection) | under the minimum edge | `prop|4845367|pts|under|22.5|401910066` |
| Cooper Flagg over 35.5 Pts & Rebs & Asts (Pinnacle -115) | Boston Celtics at Dallas Mavericks | +0.9% | typical outcome 38.1 against a line of 35.5; chance over: ours 54%, Pinnacle 50%; out: Caleb Martin (+2% on the projection) | under the minimum edge | `prop|5041939|pra|over|35.5|401910065` |
| Alex Sarr over 8.5 Points (Pinnacle -107) | Washington Wizards at Charlotte Hornets | +0.8% | typical outcome 10 against a line of 8.5; chance over: ours 53%, Pinnacle 48% | under the minimum edge | `prop|5160992|pts|over|8.5|401910061` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Boston Celtics at Dallas Mavericks | Boston Celtics -1.5: Paul George (rest) ruled out for Monday at Dallas, Justin Turpin of WEEI.com (ESPN feed Nov 30 12:22 MT). Starter out; size not measured, starter range 1 to 2.  | NO: not applied: the research agent marked this game Pass, decision 0044 |
| San Antonio Spurs at Milwaukee Bucks | San Antonio Spurs -4: Victor Wembanyama (back) and Dylan Harper (hip management) ruled out for Monday at Milwaukee (ESPN feed Nov 30 12:27 MT, official report). Star plus rotation gu | NO: priced: Pinnacle moved -5 since the news |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 225.5 (Oklahoma City Thunder at Brooklyn Nets) | -110 | Wagerhouse 225.5, Pinnacle 224.5 |
| Wagerhouse trailing Pinnacle | Under 219.5 (Boston Celtics at Dallas Mavericks) | -110 | Wagerhouse 219.5, Pinnacle 218.5 |
