# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Detroit Pistons team total over 110.5 (-115) | Denver Nuggets at Detroit Pistons | B | $12.5 | Detroit Pistons team total over 111 | Mon 5:00 PM | our handicap Denver Nuggets 111.4, Detroit Pistons 115.1 (market Denver Nuggets 108.4, Detroit Pistons 110.9). Blended at the playbook weight, our team total number is 112.4 against Wagerhouse's 110.5; win chance 56.6% against 53.5% needed. |
| Sacramento Kings team total over 113 (-115) | New Orleans Pelicans at Sacramento Kings | B | $12.5 | Sacramento Kings team total over 113.5 | Mon 8:00 PM | our handicap New Orleans Pelicans 117.0, Sacramento Kings 116.0 (market New Orleans Pelicans 115.6, Sacramento Kings 112.7). Blended at the playbook weight, our team total number is 115.1 against Wagerhouse's 113; win chance 57.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Charlotte Hornets team total over 109 (-115) | Washington Wizards at Charlotte Hornets | +5.1% | 111.5 / 108.2 / 116.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910061|team_total|home_over` |
| Over 219 (-110) | Denver Nuggets at Detroit Pistons | +3.6% | 221.7 / 219.2 / 226.5 | CHECK held: Both teams are on the second night of a back-to-back, which Pinnacle prices. The engine read Duncan Robinson as dropping off the official report this morning, but Detroit, San Antonio and New Orleans all play the second night of a back-to-back, and those teams file game-day reports late. Off the report may only mean Detroit had not submitted yet. I could not open the official PDF (timed out) to confirm. Robinson is a role shooter and Cunningham's status for tonight is still unpublished in the feed. Nothing sourced says the market is wrong. | `401910062|total|over` |
| Dallas Mavericks +2.5 (-110) | Boston Celtics at Dallas Mavericks | +2.5% | 1.0 / 2.4 / 0.6 | under the minimum edge | `401910065|side|home` |
| Los Angeles Lakers team total under 107.5 (-115) | Los Angeles Lakers at Houston Rockets | +0.2% | 106.3 / 107.1 / 105.2 | under the minimum edge | `401910064|team_total|away_under` |
| Under 227.5 (-110) | San Antonio Spurs at Milwaukee Bucks | -0.4% | 226.5 / 228.0 / 223.8 | under the minimum edge | `401910066|total|under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| De'Aaron Fox under 15.5 Points (Pinnacle +108) | San Antonio Spurs at Milwaukee Bucks | +4.6% | typical outcome 10 against a line of 15.5; chance over: ours 47%, Pinnacle 55%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back; blowout risk (spread 8.5) (+7% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4066259|pts|under|15.5|401910066` |
| Devin Vassell under 16.5 Points (Pinnacle -118) | San Antonio Spurs at Milwaukee Bucks | +3.1% | typical outcome 11 against a line of 16.5; chance over: ours 43%, Pinnacle 49%; out: Dylan Harper, Victor Wembanyama; second night of a back-to-back; blowout risk (spread 8.5) (+7% on the projection) | under the minimum edge | `prop|4395630|pts|under|16.5|401910066` |
| Walker Kessler over 10.5 Rebounds (Pinnacle +140) | Los Angeles Lakers at Houston Rockets | +2.6% | typical outcome 11.1 against a line of 10.5; chance over: ours 44%, Pinnacle 39% | under the minimum edge | `prop|4433136|reb|over|10.5|401910064` |
| Derrick White under 14.5 Points (Pinnacle -110) | Boston Celtics at Dallas Mavericks | +2.0% | typical outcome 11 against a line of 14.5; chance over: ours 46%, Pinnacle 51%; out: Paul George; second night of a back-to-back (+2% on the projection) | under the minimum edge | `prop|3078576|pts|under|14.5|401910065` |
| Julian Champagnie under 6.5 Rebounds (Pinnacle -138) | San Antonio Spurs at Milwaukee Bucks | +1.9% | typical outcome 4 against a line of 6.5; chance over: ours 40%, Pinnacle 46%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|4592479|reb|under|6.5|401910066` |
| Nikola Jokic under 47.5 Pts & Rebs & Asts (Pinnacle -130) | Denver Nuggets at Detroit Pistons | +1.7% | typical outcome 40.5 against a line of 47.5; chance over: ours 42%, Pinnacle 47%; out: Spencer Jones; second night of a back-to-back (-1% on the projection) | under the minimum edge | `prop|3112335|pra|under|47.5|401910062` |
| Tyler Herro over 20.5 Points (Pinnacle -112) | San Antonio Spurs at Milwaukee Bucks | +1.0% | typical outcome 23.8 against a line of 20.5; chance over: ours 54%, Pinnacle 49%; out: Kasparas Jakucionis, Myles Turner; blowout risk (spread 8.5) (+4% on the projection) | under the minimum edge | `prop|4395725|pts|over|20.5|401910066` |
| De'Aaron Fox under 1.5 Threes Made (Pinnacle -168) | San Antonio Spurs at Milwaukee Bucks | +0.9% | typical outcome 0 against a line of 1.5; chance over: ours 36%, Pinnacle 41%; second night of a back-to-back; blowout risk (spread 8.5) (-3% on the projection) | under the minimum edge | `prop|4066259|fg3m|under|1.5|401910066` |
| Alex Sarr over 8.5 Points (Pinnacle -107) | Washington Wizards at Charlotte Hornets | +0.7% | typical outcome 10 against a line of 8.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|5160992|pts|over|8.5|401910061` |
| Tyler Herro over 30.5 Pts & Rebs & Asts (Pinnacle -106) | San Antonio Spurs at Milwaukee Bucks | +0.7% | typical outcome 33.1 against a line of 30.5; chance over: ours 52%, Pinnacle 48%; out: Kasparas Jakucionis, Myles Turner; blowout risk (spread 8.5) (+4% on the projection) | under the minimum edge | `prop|4395725|pra|over|30.5|401910066` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Boston Celtics at Dallas Mavericks | Boston Celtics -1.5: Paul George (rest) ruled out for Monday at Dallas, Justin Turpin of WEEI.com (ESPN feed Nov 30 12:22 MT). Starter out; size not measured, starter range 1 to 2.  | yes: partly priced: Pinnacle moved -0.5 of the -1.5 expected, -1 points still applied |
| San Antonio Spurs at Milwaukee Bucks | San Antonio Spurs -4: Victor Wembanyama (back) and Dylan Harper (hip management) ruled out for Monday at Milwaukee (ESPN feed Nov 30 12:27 MT, official report). Star plus rotation gu | NO: priced: Pinnacle moved -4.5 since the news |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 225.5 (Oklahoma City Thunder at Brooklyn Nets) | -110 | Wagerhouse 225.5, Pinnacle 224.5 |
