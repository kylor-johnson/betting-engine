# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 9-11-0, -1.18 units at the grade's size (-2.50 staked), closing-line value -2.5% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 215 (-110) | Toronto Raptors at San Antonio Spurs | B | tracked, not sent | Over 215.5 | Wed 6:00 PM | our handicap Toronto Raptors 106.3, San Antonio Spurs 114.9 (market Toronto Raptors 101.0, San Antonio Spurs 115.0). Blended at the playbook weight, our total number is 217.8 against Wagerhouse's 215; win chance 56.2% against 52.4% needed. |
| Minnesota Timberwolves team total over 110.5 (-115) | Minnesota Timberwolves at Los Angeles Clippers | B | tracked, not sent | Minnesota Timberwolves team total over 111.5 | Wed 8:30 PM | our handicap Minnesota Timberwolves 114.2, Los Angeles Clippers 111.6 (market Minnesota Timberwolves 110.5, Los Angeles Clippers 105.9). Blended at the playbook weight, our team total number is 113.0 against Wagerhouse's 110.5; win chance 58.6% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Detroit Pistons team total over 109.5 (-115) | Memphis Grizzlies at Detroit Pistons | +6.7% | 112.4 / 109.1 / 117.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910076|team_total|home_over` |
| Toronto Raptors team total over 99.5 (-115) | Toronto Raptors at San Antonio Spurs | +6.5% | 102.3 / 99.7 / 106.3 | CHECK held: Toronto is without Kawhi Leonard (knee, not yet cleared for contact, Blake Murphy of Sportsnet, feed Dec 1 17:22 MT) and RJ Barrett (hamstring, not yet cleared for practice, Michael Grange, feed Dec 1 17:20 MT), and it is on the second night of a back-to-back. That is most of the gap between the model's team points and the market's. San Antonio losing Stephon Castle (hip, out, feed Dec 1 16:16 MT) is known and priced in a spread that matches DraftKings' 13.5 opener. Nothing found says the market's Toronto number is too low. | `401910088|team_total|away_over` |
| Charlotte Hornets team total over 96.5 (-115) | Charlotte Hornets at Boston Celtics | +2.6% | 98.2 / 96.0 / 101.5 | under the minimum edge | `401910078|team_total|away_over` |
| Philadelphia 76ers +8 (-110) | Denver Nuggets at Philadelphia 76ers | +1.7% | 6.8 / 8.0 / 3.1 | under the minimum edge | `401910077|side|home` |
| Orlando Magic team total over 108.5 (-115) | Orlando Magic at Dallas Mavericks | +1.6% | 109.9 / 108.8 / 111.6 | under the minimum edge | `401910079|team_total|away_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| John Collins over 1.5 Threes Made (Pinnacle +180) | Memphis Grizzlies at Detroit Pistons | +3.4% | typical outcome 2 against a line of 1.5; chance over: ours 39%, Pinnacle 33% | under the minimum edge | `prop|3908845|fg3m|over|1.5|401910076` |
| De'Aaron Fox under 5.5 Assists (Pinnacle +108) | Toronto Raptors at San Antonio Spurs | +2.0% | typical outcome 4 against a line of 5.5; chance over: ours 50%, Pinnacle 55%; out: Stephon Castle; blowout risk (spread 15) (-2% on the projection) | under the minimum edge | `prop|4066259|ast|under|5.5|401910088` |
| Kel'el Ware under 9.5 Rebounds (Pinnacle -106) | New York Knicks at Milwaukee Bucks | +1.6% | typical outcome 8 against a line of 9.5; chance over: ours 47%, Pinnacle 52% | under the minimum edge | `prop|5105623|reb|under|9.5|401910080` |
| Coby White over 24.5 Pts & Rebs & Asts (Pinnacle +112) | Charlotte Hornets at Boston Celtics | +1.4% | typical outcome 25.9 against a line of 24.5; chance over: ours 49%, Pinnacle 44% | under the minimum edge | `prop|4395651|pra|over|24.5|401910078` |
| De'Aaron Fox under 23.5 Pts & Rebs & Asts (Pinnacle -118) | Toronto Raptors at San Antonio Spurs | +1.3% | typical outcome 18.1 against a line of 23.5; chance over: ours 45%, Pinnacle 49%; out: Stephon Castle; blowout risk (spread 15) (-3% on the projection) | under the minimum edge | `prop|4066259|pra|under|23.5|401910088` |
| Jeremiah Fears over 26.5 Pts & Rebs & Asts (Pinnacle -100) | Los Angeles Lakers at New Orleans Pelicans | +1.3% | typical outcome 29 against a line of 26.5; chance over: ours 51%, Pinnacle 47%; out: Herbert Jones (+3% on the projection) | under the minimum edge | `prop|5144091|pra|over|26.5|401910081` |
| Neemias Queta over 8.5 Points (Pinnacle -110) | Charlotte Hornets at Boston Celtics | +1.2% | typical outcome 10.9 against a line of 8.5; chance over: ours 54%, Pinnacle 49% | under the minimum edge | `prop|4397424|pts|over|8.5|401910078` |
| Naz Reid over 25.5 Pts & Rebs & Asts (Pinnacle -102) | Charlotte Hornets at Boston Celtics | +1.2% | typical outcome 27.1 against a line of 25.5; chance over: ours 52%, Pinnacle 47%; blowout risk (spread 12) (-4% on the projection) | under the minimum edge | `prop|4396971|pra|over|25.5|401910078` |
| De'Aaron Fox under 14.5 Points (Pinnacle -137) | Toronto Raptors at San Antonio Spurs | +1.2% | typical outcome 10 against a line of 14.5; chance over: ours 41%, Pinnacle 46%; out: Stephon Castle; blowout risk (spread 15) (-3% on the projection) | under the minimum edge | `prop|4066259|pts|under|14.5|401910088` |
| Aday Mara over 6.5 Rebounds (Pinnacle -115) | Brooklyn Nets at Oklahoma City Thunder | +1.0% | typical outcome 8 against a line of 6.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|5174983|reb|over|6.5|401910082` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Memphis Grizzlies at Detroit Pistons | Detroit Pistons -2: Cade Cunningham (knee), questionable since Dec 1 15:22 MT, is listed out for Wednesday's game versus Memphis (ESPN feed Dec 2 11:05 MT). He is Detroit's lead cr | NO: priced: Pinnacle moved +3.5 since the news |
| Memphis Grizzlies at Detroit Pistons | total -1.5: Cade Cunningham (knee) is listed out for Wednesday's game versus Memphis (ESPN feed Dec 2 11:05 MT). Lead player out, total effect sized at the measured star ra | NO: priced: Pinnacle moved -1.5 since the news |
| Minnesota Timberwolves at Los Angeles Clippers | Los Angeles Clippers -1.5: Brandon Ingram (Achilles) is out for Wednesday's game against Minnesota, per NBA writer Justin Russo (ESPN feed Dec 2 14:18 MT). A 25-plus-minute regular out, s | yes: unpriced: Pinnacle has not moved since the news |
| Minnesota Timberwolves at Los Angeles Clippers | total +1: Brandon Ingram (Achilles) is out for Wednesday's game against Minnesota, per NBA writer Justin Russo (ESPN feed Dec 2 14:18 MT). A non-star regular out moves th | yes: partly priced: Pinnacle moved +0.5 of the +1 expected, +0.5 points still applied |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 227 (Denver Nuggets at Philadelphia 76ers) | -110 | Wagerhouse 227, Pinnacle 228 |
| Wagerhouse trailing Pinnacle | Over 222 (Brooklyn Nets at Oklahoma City Thunder) | -110 | Wagerhouse 222, Pinnacle 223 |
| Wagerhouse trailing Pinnacle | Under 221.5 (New York Knicks at Milwaukee Bucks) | -110 | Wagerhouse 221.5, Pinnacle 220.5 |
