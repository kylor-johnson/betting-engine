# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Detroit Pistons team total over 110.5 (-115) | Denver Nuggets at Detroit Pistons | B | $12.5 | Detroit Pistons team total over 111 | Mon 5:00 PM | our handicap Denver Nuggets 111.4, Detroit Pistons 115.1 (market Denver Nuggets 108.4, Detroit Pistons 110.9). Blended at the playbook weight, our team total number is 112.4 against Wagerhouse's 110.5; win chance 56.6% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Charlotte Hornets team total over 109 (-115) | Washington Wizards at Charlotte Hornets | +5.2% | 111.5 / 108.3 / 116.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910061|team_total|home_over` |
| Over 228 (-110) | New Orleans Pelicans at Sacramento Kings | +1.8% | 229.9 / 228.3 / 233.0 | under the minimum edge | `401910067|total|over` |
| Houston Rockets -6 (-110) | Los Angeles Lakers at Houston Rockets | +1.8% | -7.3 / -6.2 / -10.4 | under the minimum edge | `401910064|side|home` |
| Under 227.5 (-110) | San Antonio Spurs at Milwaukee Bucks | +1.3% | 225.8 / 226.9 / 223.8 | under the minimum edge | `401910066|total|under` |
| Over 218.5 (-110) | Boston Celtics at Dallas Mavericks | -0.3% | 219.5 / 218.5 / 221.4 | under the minimum edge | `401910065|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Devin Vassell under 16.5 Points (Pinnacle -102) | San Antonio Spurs at Milwaukee Bucks | +5.5% | typical outcome 11 against a line of 16.5; chance over: ours 44%, Pinnacle 53%; out: Victor Wembanyama, Dylan Harper; second night of a back-to-back; blowout risk (spread 13) (+2% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4395630|pts|under|16.5|401910066` |
| De'Aaron Fox under 15.5 Points (Pinnacle -100) | San Antonio Spurs at Milwaukee Bucks | +4.3% | typical outcome 10 against a line of 15.5; chance over: ours 46%, Pinnacle 53%; out: Victor Wembanyama, Dylan Harper; second night of a back-to-back; blowout risk (spread 13) (+2% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4066259|pts|under|15.5|401910066` |
| Walker Kessler over 10.5 Rebounds (Pinnacle +135) | Los Angeles Lakers at Houston Rockets | +2.3% | typical outcome 11.1 against a line of 10.5; chance over: ours 45%, Pinnacle 40% | under the minimum edge | `prop|4433136|reb|over|10.5|401910064` |
| Julian Champagnie under 15.5 Points (Pinnacle -122) | San Antonio Spurs at Milwaukee Bucks | +2.1% | typical outcome 11 against a line of 15.5; chance over: ours 43%, Pinnacle 49%; out: Victor Wembanyama, Dylan Harper; second night of a back-to-back; blowout risk (spread 13) (+2% on the projection) | under the minimum edge | `prop|4592479|pts|under|15.5|401910066` |
| Nikola Jokic under 47.5 Pts & Rebs & Asts (Pinnacle -128) | Denver Nuggets at Detroit Pistons | +1.9% | typical outcome 40.5 against a line of 47.5; chance over: ours 42%, Pinnacle 48%; out: Spencer Jones; second night of a back-to-back (-1% on the projection) | under the minimum edge | `prop|3112335|pra|under|47.5|401910062` |
| Stephon Castle under 22.5 Points (Pinnacle -115) | San Antonio Spurs at Milwaukee Bucks | +1.8% | typical outcome 18 against a line of 22.5; chance over: ours 45%, Pinnacle 50%; out: Victor Wembanyama, Dylan Harper; second night of a back-to-back; blowout risk (spread 13) (+2% on the projection) | under the minimum edge | `prop|4845367|pts|under|22.5|401910066` |
| De'Aaron Fox under 1.5 Threes Made (Pinnacle -172) | San Antonio Spurs at Milwaukee Bucks | +1.7% | typical outcome 0 against a line of 1.5; chance over: ours 35%, Pinnacle 41%; second night of a back-to-back; blowout risk (spread 13) (-8% on the projection) | under the minimum edge | `prop|4066259|fg3m|under|1.5|401910066` |
| Devin Vassell under 2.5 Threes Made (Pinnacle -130) | San Antonio Spurs at Milwaukee Bucks | +1.1% | typical outcome 1 against a line of 2.5; chance over: ours 42%, Pinnacle 47%; second night of a back-to-back; blowout risk (spread 13) (-8% on the projection) | under the minimum edge | `prop|4395630|fg3m|under|2.5|401910066` |
| Alex Sarr over 8.5 Points (Pinnacle -107) | Washington Wizards at Charlotte Hornets | +0.8% | typical outcome 10 against a line of 8.5; chance over: ours 53%, Pinnacle 48% | under the minimum edge | `prop|5160992|pts|over|8.5|401910061` |
| Derrick White under 14.5 Points (Pinnacle -120) | Boston Celtics at Dallas Mavericks | +0.6% | typical outcome 11 against a line of 14.5; chance over: ours 45%, Pinnacle 49%; out: Paul George; second night of a back-to-back (+2% on the projection) | under the minimum edge | `prop|3078576|pts|under|14.5|401910065` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 225.5 (Oklahoma City Thunder at Brooklyn Nets) | -110 | Wagerhouse 225.5, Pinnacle 224.5 |
