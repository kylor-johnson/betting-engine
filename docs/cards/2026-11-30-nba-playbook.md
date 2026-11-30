# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Charlotte Hornets team total over 109 (-115) | Washington Wizards at Charlotte Hornets | +5.7% | 111.7 / 108.6 / 116.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910061|team_total|home_over` |
| San Antonio Spurs team total under 121 (-115) | San Antonio Spurs at Milwaukee Bucks | +3.8% | 119.0 / 120.7 / 116.4 | Not issued: Pinnacle's team total moved 2 against this side (118.5 to 120.5). | `401910066|team_total|away_under` |
| Over 219.5 (-110) | Denver Nuggets at Detroit Pistons | +3.3% | 222.2 / 219.8 / 226.5 | CHECK held: Both teams are on the second night of a back-to-back, which Pinnacle prices. Detroit had Cade Cunningham (knee) and Duncan Robinson ruled out Sunday (feed Nov 28 17:27 and Nov 29 11:02 MT), with Duren, Okorie and Prince also out; Denver's Spencer Jones left Sunday's game with a thumb injury (Bennett Durando, Denver Post, feed Nov 29 20:39 MT). I could not find Cunningham's status for tonight; the total sits at DraftKings' opener, so the market is pricing uncertainty about who plays, and I found nothing saying it has that wrong. | `401910062|total|over` |
| Over 228 (-110) | New Orleans Pelicans at Sacramento Kings | +1.2% | 229.7 / 228.0 / 233.0 | under the minimum edge | `401910067|total|over` |
| Over 225.5 (-110) | Oklahoma City Thunder at Brooklyn Nets | +0.1% | 226.5 / 225.4 / 228.4 | under the minimum edge | `401910063|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| De'Aaron Fox under 12.5 Points (Pinnacle -114) | San Antonio Spurs at Milwaukee Bucks | +1.3% | typical outcome 9 against a line of 12.5; chance over: ours 45%, Pinnacle 50%; second night of a back-to-back; blowout risk (spread 13) (-8% on the projection) | under the minimum edge | `prop|4066259|pts|under|12.5|401910066` |
| Julian Champagnie under 5.5 Rebounds (Pinnacle -121) | San Antonio Spurs at Milwaukee Bucks | +1.2% | typical outcome 4 against a line of 5.5; chance over: ours 44%, Pinnacle 49%; blowout risk (spread 13) (-5% on the projection) | under the minimum edge | `prop|4592479|reb|under|5.5|401910066` |
| Derrick White under 13.5 Points (Pinnacle +100) | Boston Celtics at Dallas Mavericks | +1.2% | typical outcome 11 against a line of 13.5; chance over: ours 49%, Pinnacle 53%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|3078576|pts|under|13.5|401910065` |
| Walker Kessler over 10.5 Rebounds (Pinnacle +113) | Los Angeles Lakers at Houston Rockets | +1.0% | typical outcome 11.1 against a line of 10.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|4433136|reb|over|10.5|401910064` |
| Kevin Huerter under 1.5 Threes Made (Pinnacle +110) | Denver Nuggets at Detroit Pistons | +0.5% | typical outcome 1 against a line of 1.5; chance over: ours 52%, Pinnacle 55%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4066372|fg3m|under|1.5|401910062` |
| Alex Sarr over 8.5 Points (Pinnacle -108) | Washington Wizards at Charlotte Hornets | +0.5% | typical outcome 10 against a line of 8.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|5160992|pts|over|8.5|401910061` |
| Tyler Herro over 20.5 Points (Pinnacle +100) | San Antonio Spurs at Milwaukee Bucks | +0.5% | typical outcome 22.2 against a line of 20.5; chance over: ours 51%, Pinnacle 47%; out: Myles Turner; blowout risk (spread 13) (-2% on the projection) | under the minimum edge | `prop|4395725|pts|over|20.5|401910066` |
| Nikola Jokic under 43.5 Pts & Rebs & Asts (Pinnacle +110) | Denver Nuggets at Detroit Pistons | +0.4% | typical outcome 40.5 against a line of 43.5; chance over: ours 52%, Pinnacle 55%; out: Spencer Jones; second night of a back-to-back (-1% on the projection) | under the minimum edge | `prop|3112335|pra|under|43.5|401910062` |
| Kyshawn George over 2.5 Threes Made (Pinnacle +154) | Washington Wizards at Charlotte Hornets | +0.4% | typical outcome 2 against a line of 2.5; chance over: ours 40%, Pinnacle 37% | under the minimum edge | `prop|5174563|fg3m|over|2.5|401910061` |
| Victor Wembanyama under 46.5 Pts & Rebs & Asts (Pinnacle -114) | San Antonio Spurs at Milwaukee Bucks | +0.3% | typical outcome 42.2 against a line of 46.5; chance over: ours 46%, Pinnacle 50%; second night of a back-to-back; blowout risk (spread 13) (-8% on the projection) | under the minimum edge | `prop|5104157|pra|under|46.5|401910066` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 225.5 (Oklahoma City Thunder at Brooklyn Nets) | -110 | Wagerhouse 225.5, Pinnacle 224.5 |
