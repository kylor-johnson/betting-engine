# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-17-0, +0.72 units at the grade's size (-2.50 staked), closing-line value -1.4% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Charlotte Hornets +1 (-110) | Toronto Raptors at Charlotte Hornets | B | tracked, not sent | Charlotte Hornets +0.5 | Mon 5:00 PM | our handicap Toronto Raptors 107.2, Charlotte Hornets 109.8 (market Toronto Raptors 105.1, Charlotte Hornets 105.6). Blended at the playbook weight, our side number is -1.0 against Wagerhouse's 1; win chance 56.9% against 52.4% needed. |
| Memphis Grizzlies +1 (-110) | Golden St Warriors at Memphis Grizzlies | B | tracked, not sent | Memphis Grizzlies +0.5 | Mon 6:00 PM | our handicap Golden St Warriors 112.8, Memphis Grizzlies 113.4 (market Golden St Warriors 112.1, Memphis Grizzlies 112.9). Blended at the playbook weight, our side number is -0.7 against Wagerhouse's 1; win chance 56.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Orlando Magic +2 (-110) | Philadelphia 76ers at Orlando Magic | +6.0% | -0.4 / 1.9 / -7.0 | CHECK held: The market knows Orlando is short its two best forwards: Franz Wagner (ankle) will be re-evaluated in seven to 10 days after an MRI (Shams Charania, ESPN feed, Dec 13 14:38 MT), and Paolo Banchero is still without a timetable (Orlando Sentinel, Dec 4); Isaac and Penda are also out. Philadelphia is without Jaylen Brown and Dean Wade (feed, Dec 13 15:14 and 15:13 MT). Orlando as a home underdog fits a market that has priced the Wagner and Banchero absences; the model's season box scores still carry much of Orlando with them. Finding what the market knows is a hold. | `401910106|side|home` |
| Over 212 (-110) | Brooklyn Nets at Detroit Pistons | +4.3% | 215.0 / 212.9 / 219.0 | CHECK held: Both teams lost rotation players today and the market has had time to price them. Brooklyn ruled out Trey Murphy III (32.9 minutes; ESPN feed, Dec 14 11:06 MT). Detroit listed Jalen Duren doubtful (11:20 MT) and ruled out Paul Reed and Javonte Green (11:23 and 11:25 MT), with Cade Cunningham already out at least two more weeks (Shams Charania, Dec 10). Pinnacle sits a little under DraftKings' unchanged opener, so it has moved on this news, not missed it. The model's number comes from season box scores that still include Cunningham and Duren. I found nothing that says the market total is wrong. | `401910105|total|over` |
| Over 226 (-110) | New Orleans Pelicans at Los Angeles Lakers | +3.1% | 228.3 / 225.5 / 233.5 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910114|total|over` |
| Over 211 (-110) | Toronto Raptors at Charlotte Hornets | +2.5% | 213.3 / 211.2 / 217.1 | under the minimum edge | `401910104|total|over` |
| Over 212.5 (-110) | Washington Wizards at Boston Celtics | +2.4% | 214.8 / 212.3 / 219.4 | under the minimum edge | `401910107|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Collin Sexton under 13.5 Points (Pinnacle +113) | New Orleans Pelicans at Los Angeles Lakers | +5.5% | typical outcome 9 against a line of 13.5; chance over: ours 48%, Pinnacle 56%; out: Luka Doncic (+4% on the projection) | CHECK held: The market knows Luka Doncic (calf) is out for Monday (ESPN Lakers page; feed, Dec 13 18:05 MT), and its line well above Collin Sexton's season scoring (10.2 points in 17.6 minutes, ESPN game log) says it expects him to absorb much of Doncic's minutes and shots. Sexton scored 16 in 20 minutes in his last game (Dec 10). The model adds only a small bump for Doncic's absence to a bench-role projection. That is the gap, and it is the kind of coach's-plan question the market usually has right. I found no report of Sexton's role or minutes being limited, so nothing says the market is wrong. | `prop|4277811|pts|under|13.5|401910114` |
| Jalen Suggs under 12.5 Points (Pinnacle +101) | Philadelphia 76ers at Orlando Magic | +3.3% | typical outcome 9 against a line of 12.5; chance over: ours 47%, Pinnacle 54%; out: Franz Wagner (+4% on the projection) | under the minimum edge | `prop|4432165|pts|under|12.5|401910106` |
| Quentin Grimes under 16.5 Points (Pinnacle +103) | New Orleans Pelicans at Los Angeles Lakers | +2.9% | typical outcome 13 against a line of 16.5; chance over: ours 48%, Pinnacle 54%; out: Luka Doncic (+4% on the projection) | under the minimum edge | `prop|4397014|pts|under|16.5|401910114` |
| Naji Marshall under 12.5 Points (Pinnacle -117) | Milwaukee Bucks at Dallas Mavericks | +2.4% | typical outcome 8 against a line of 12.5; chance over: ours 44%, Pinnacle 50%; out: Kyrie Irving (+4% on the projection) | under the minimum edge | `prop|4278594|pts|under|12.5|401910109` |
| Jaden McDaniels over 3.5 Assists (Pinnacle +138) | Minnesota Timberwolves at Utah Jazz | +2.0% | typical outcome 4 against a line of 3.5; chance over: ours 44%, Pinnacle 39%; out: Terrence Shannon Jr. (+4% on the projection) | under the minimum edge | `prop|4431671|ast|over|3.5|401910113` |
| Austin Reaves under 29.5 Points (Pinnacle -121) | New Orleans Pelicans at Los Angeles Lakers | +1.9% | typical outcome 24.2 against a line of 29.5; chance over: ours 43%, Pinnacle 49%; out: Luka Doncic (+4% on the projection) | under the minimum edge | `prop|4066457|pts|under|29.5|401910114` |
| Josh Hart under 9.5 Points (Pinnacle +115) | New York Knicks at Houston Rockets | +1.7% | typical outcome 7 against a line of 9.5; chance over: ours 52%, Pinnacle 56%; out: Miles McBride (+2% on the projection) | under the minimum edge | `prop|3062679|pts|under|9.5|401910111` |
| Austin Reaves under 40.5 Pts & Rebs & Asts (Pinnacle -126) | New Orleans Pelicans at Los Angeles Lakers | +1.6% | typical outcome 33.8 against a line of 40.5; chance over: ours 43%, Pinnacle 48%; out: Luka Doncic (+4% on the projection) | under the minimum edge | `prop|4066457|pra|under|40.5|401910114` |
| Goga Bitadze under 7.5 Points (Pinnacle -106) | Philadelphia 76ers at Orlando Magic | +1.2% | typical outcome 5 against a line of 7.5; chance over: ours 47%, Pinnacle 52%; out: Franz Wagner (+4% on the projection) | under the minimum edge | `prop|4348700|pts|under|7.5|401910106` |
| Collin Sexton under 1.5 Threes Made (Pinnacle -162) | New Orleans Pelicans at Los Angeles Lakers | +1.2% | typical outcome 0 against a line of 1.5; chance over: ours 37%, Pinnacle 42% | under the minimum edge | `prop|4277811|fg3m|under|1.5|401910114` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 210.5 (Philadelphia 76ers at Orlando Magic) | -110 | Wagerhouse 210.5, Pinnacle 209.5 |
| Wagerhouse trailing Pinnacle | Toronto Raptors pick (Toronto Raptors at Charlotte Hornets) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Charlotte Hornets +1 (Toronto Raptors at Charlotte Hornets) | -110 | Wagerhouse +1, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Under 211 (Toronto Raptors at Charlotte Hornets) | -110 | Wagerhouse 211, Pinnacle 210 |
| Wagerhouse trailing Pinnacle | Memphis Grizzlies +1 (Golden St Warriors at Memphis Grizzlies) | -110 | Wagerhouse +1, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Under 228.5 (Minnesota Timberwolves at Utah Jazz) | -110 | Wagerhouse 228.5, Pinnacle 227 |
