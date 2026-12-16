# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 23-17-0, +2.09 units at the grade's size (-2.50 staked), closing-line value after the price -1.8% on 39 (luck ±1.3); 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Boston Celtics team total over 110 (-115) | Washington Wizards at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 113 | Wed 5:00 PM | our handicap Washington Wizards 101.5, Boston Celtics 119.4 (market Washington Wizards 102.4, Boston Celtics 114.5). Blended at the playbook weight, our team total number is 114.6 against Wagerhouse's 110; win chance 66.3% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Orlando Magic -2.5 (-110) | Cleveland Cavaliers at Orlando Magic | +6.3% | -5.1 / -2.6 / -12.5 | CHECK held: The market knows what the model does not: Orlando is without Franz Wagner (35.6 minutes a game in 23 games, out since Dec 13, re-evaluated in seven to 10 days per Shams Charania), Paolo Banchero (high ankle sprain), Jonathan Isaac and Noah Penda (all three ruled out Dec 15), per the ESPN Magic injury page. The model's Orlando -12.5 is built from season pace and efficiency that include Wagner's minutes, and it cannot see who is out. Cleveland lists only Nae'Qwan Tomlin and is on the second night of a back-to-back, which Pinnacle already prices. The line has come down further today (DraftKings opened Orlando -4.5, Pinnacle now -2.5) and I found no new Orlando or Cleveland news that explains it, so there is nothing that says the market is wrong. | `401910121|side|home` |
| Over 227 (-110) | Miami Heat at Memphis Grizzlies | +5.8% | 230.5 / 227.3 / 236.4 | CHECK held: I found nothing that says the market is wrong. Memphis is without Ty Jerome (29.2 minutes, out since Dec 10, at least three weeks per Marc Stein) and Cameron Boozer (30.9 minutes, out since Nov 23), both long known; Karim Lopez (ruled out Dec 15) plays 3.0 minutes a game. Miami lists only Nikola Jovic as questionable (elbow, 13.8 minutes). The total has come down since the opener (DraftKings opened 230.5, now 227.5; Pinnacle 226), and I cannot explain that move from the injury pages, so the gap between the model's 236.4 and the market is a hold, not a clear. | `401910125|total|over` |
| Over 211 (-110) | Los Angeles Clippers at Charlotte Hornets | +3.0% | 213.5 / 210.7 / 218.7 | CHECK held: I found nothing that says the market is wrong. Charlotte is without Kon Knueppel (hamstring, no timetable, out since Dec 10) and the Clippers without Bradley Beal (all season) and Jordan Miller (shoulder surgery), all long known, and neither ESPN injury page shows anything new today beyond a G League recall. The total has come down from DraftKings' 212.5 opener to 210.5 (Pinnacle 210.5) and I cannot explain that move from the injury pages, so the model's 218.7 being far above the market is a hold. | `401910118|total|over` |
| Over 214 (-110) | Phoenix Suns at Detroit Pistons | +2.1% | 216.0 / 214.0 / 219.8 | under the minimum edge | `401910119|total|over` |
| Over 218 (-110) | Washington Wizards at Boston Celtics | +1.7% | 219.9 / 217.8 / 220.9 | under the minimum edge | `401910117|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Brice Sensabaugh over 10.5 Points (Pinnacle -109) | Utah Jazz at Chicago Bulls | +3.6% | typical outcome 15.9 against a line of 10.5; chance over: ours 56%, Pinnacle 49%; out: Darryn Peterson (+3% on the projection) | under the minimum edge | `prop|5105839|pts|over|10.5|401910124` |
| Victor Wembanyama over 46.5 Pts & Rebs & Asts (Pinnacle -115) | San Antonio Spurs at Toronto Raptors | +2.0% | typical outcome 51.2 against a line of 46.5; chance over: ours 56%, Pinnacle 50%; out: Tobias Harris, De'Aaron Fox; second night of a back-to-back; listed Questionable (official report); not adjusted (+5% on the projection) | under the minimum edge | `prop|5104157|pra|over|46.5|401910123` |
| Brice Sensabaugh over 1.5 Threes Made (Pinnacle -128) | Utah Jazz at Chicago Bulls | +1.8% | typical outcome 2 against a line of 1.5; chance over: ours 58%, Pinnacle 52% | under the minimum edge | `prop|5105839|fg3m|over|1.5|401910124` |
| Jalen Suggs under 14.5 Points (Pinnacle -130) | Cleveland Cavaliers at Orlando Magic | +1.7% | typical outcome 10 against a line of 14.5; chance over: ours 42%, Pinnacle 47%; out: Franz Wagner (+4% on the projection) | under the minimum edge | `prop|4432165|pts|under|14.5|401910121` |
| Keyonte George over 29.5 Pts & Rebs & Asts (Pinnacle -123) | Utah Jazz at Chicago Bulls | +1.4% | typical outcome 33.9 against a line of 29.5; chance over: ours 57%, Pinnacle 52%; out: Darryn Peterson (+3% on the projection) | under the minimum edge | `prop|4433627|pra|over|29.5|401910124` |
| Rui Hachimura over 5.5 Rebounds (Pinnacle +130) | Los Angeles Clippers at Charlotte Hornets | +1.2% | typical outcome 6 against a line of 5.5; chance over: ours 45%, Pinnacle 41% | under the minimum edge | `prop|4066648|reb|over|5.5|401910118` |
| Jaxson Hayes over 9.5 Points (Pinnacle +114) | Utah Jazz at Chicago Bulls | +1.1% | typical outcome 11 against a line of 9.5; chance over: ours 48%, Pinnacle 44%; out: Darryn Peterson (+3% on the projection) | under the minimum edge | `prop|4397077|pts|over|9.5|401910124` |
| Jaren Jackson Jr. over 3.5 Rebounds (Pinnacle -110) | Utah Jazz at Chicago Bulls | +1.1% | typical outcome 4 against a line of 3.5; chance over: ours 54%, Pinnacle 49% | under the minimum edge | `prop|4277961|reb|over|3.5|401910124` |
| Jaden McDaniels over 3.5 Assists (Pinnacle -106) | Los Angeles Lakers at Minnesota Timberwolves | +0.9% | typical outcome 4 against a line of 3.5; chance over: ours 52%, Pinnacle 48%; out: Terrence Shannon Jr., Joan Beringer (+4% on the projection) | under the minimum edge | `prop|4431671|ast|over|3.5|401910129` |
| Jaren Jackson Jr. over 11.5 Points (Pinnacle -132) | Utah Jazz at Chicago Bulls | +0.7% | typical outcome 15 against a line of 11.5; chance over: ours 58%, Pinnacle 53%; out: Darryn Peterson (+3% on the projection) | under the minimum edge | `prop|4277961|pts|over|11.5|401910124` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Cleveland Cavaliers at Orlando Magic | Orlando Magic -1.5: Franz Wagner (35.6 minutes a game in 23 games, ESPN Magic stats 2026-27) is out with an ankle injury and will be re-evaluated in seven to 10 days (Shams Charani | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Cleveland Cavaliers at Orlando Magic | total +1: Franz Wagner out (Shams Charania, ESPN; feed Dec 13 14:38 MT). A non-star regular out, about +1 on the total (research 35, decision 0053). Separate entry from t | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Phoenix Suns at Detroit Pistons | Phoenix Suns -1.5: Collin Gillespie (25.6 minutes a game in 25 games, ESPN Suns stats 2026-27) is out Wednesday at Detroit with a right ankle sprain (Kellan Olson, ArizonaSports.c | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Phoenix Suns at Detroit Pistons | total +1: Collin Gillespie out (Kellan Olson, ArizonaSports.com; feed Dec 15 15:23 MT). A non-star regular out, about +1 on the total (research 35, decision 0053). Separa | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Washington Wizards at Boston Celtics | Boston Celtics -1.5: Derrick White (30.3 minutes a game in 25 games, second on the team, ESPN Celtics stats 2026-27) has been ruled out for Wednesday's game against Washington (rest | yes: partly priced: Pinnacle moved +0.5 of the +1.5 expected, -1 points still applied |
| Washington Wizards at Boston Celtics | total +1: Derrick White out (rest; Bobby Manning, CLNS Media Network; feed Dec 16 10:52 MT). A non-star regular out, about +1 on the total (research 35, decision 0053). S | yes: unpriced: Pinnacle has not moved since the news |
| Dallas Mavericks at Brooklyn Nets | Dallas Mavericks -1.5: P.J. Washington (30.5 minutes a game in 22 games, ESPN Mavericks stats 2026-27) has been ruled out for Wednesday's game at Brooklyn with a left finger sprain (E | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Dallas Mavericks at Brooklyn Nets | total +1: P.J. Washington out (finger; ruled out per ESPN feed Dec 16 10:36 MT, first listed doubtful Dec 15 4:32 PM EST per Underdog NBA via HotTakes). A non-star regula | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Utah Jazz at Chicago Bulls | Utah Jazz -1.5: Darryn Peterson (30.6 minutes a game in 27 games, ESPN Jazz stats 2026-27) is expected to miss one to two weeks with a strained groin (Tim MacMahon, ESPN; ESPN  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Utah Jazz at Chicago Bulls | total +1: Darryn Peterson out (Tim MacMahon, ESPN; feed Dec 15 10:32 MT). A non-star regular out, about +1 on the total (research 35, decision 0053). Separate entry from  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 211.5 (Los Angeles Clippers at Charlotte Hornets) | -110 | Wagerhouse 211.5, Pinnacle 210.5 |
| Wagerhouse trailing Pinnacle | Toronto Raptors pick (San Antonio Spurs at Toronto Raptors) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 224.5 (Dallas Mavericks at Brooklyn Nets) | -110 | Wagerhouse 224.5, Pinnacle 225.5 |
| Wagerhouse trailing Pinnacle | Utah Jazz pick (Utah Jazz at Chicago Bulls) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Under 230 (Milwaukee Bucks at Houston Rockets) | -110 | Wagerhouse 230, Pinnacle 229 |
| Wagerhouse trailing Pinnacle | Under 224.5 (Los Angeles Lakers at Minnesota Timberwolves) | -110 | Wagerhouse 224.5, Pinnacle 223.5 |
