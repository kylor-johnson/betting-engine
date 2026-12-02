# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: paper (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 9-11-0, -1.18 units at the grade's size (-2.50 staked), closing-line value -2.5% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 215 (-110) | Toronto Raptors at San Antonio Spurs | B | paper | Over 215.5 | Wed 6:00 PM | our handicap Toronto Raptors 106.3, San Antonio Spurs 114.9 (market Toronto Raptors 101.0, San Antonio Spurs 115.0). Blended at the playbook weight, our total number is 217.8 against Wagerhouse's 215; win chance 56.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 214 (-110) | Minnesota Timberwolves at Los Angeles Clippers | +7.4% | 218.3 / 214.2 / 225.9 | CHECK held: The market knows about absences the model underweights. Minnesota is without Anthony Edwards (knee surgery, feed Oct 29), Donte DiVincenzo (Achilles, targeting January, feed Nov 24) and Jaylen Clark (hamstring, feed Nov 29), and LaMelo Ball sat Tuesday with an ankle (feed Nov 30 15:49 MT) with no update for tonight. The Clippers are without Bradley Beal and Jordan Miller, and Yanic Konan Niederhauser was downgraded to out Tuesday (feed Dec 2 07:57 MT). Both teams played Tuesday. The model's high total is the same overestimate that the market corrected on Minnesota's game yesterday; I found nothing saying an over beats this market. | `401910084|total|over` |
| Detroit Pistons team total over 109.5 (-115) | Memphis Grizzlies at Detroit Pistons | +7.1% | 112.5 / 109.3 / 117.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910076|team_total|home_over` |
| Toronto Raptors team total over 99.5 (-115) | Toronto Raptors at San Antonio Spurs | +6.7% | 102.4 / 99.8 / 106.3 | CHECK held: Toronto is without Kawhi Leonard (knee, not yet cleared for contact, Blake Murphy of Sportsnet, feed Dec 1 17:22 MT) and RJ Barrett (hamstring, not yet cleared for practice, Michael Grange, feed Dec 1 17:20 MT), and it is on the second night of a back-to-back. That is most of the gap between the model's team points and the market's. San Antonio losing Stephon Castle (hip, out, feed Dec 1 16:16 MT) is known and priced in a spread that matches DraftKings' 13.5 opener. Nothing found says the market's Toronto number is too low. | `401910088|team_total|away_over` |
| Charlotte Hornets team total over 97 (-115) | Charlotte Hornets at Boston Celtics | +1.6% | 98.4 / 96.3 / 101.5 | under the minimum edge | `401910078|team_total|away_over` |
| Sacramento Kings team total over 106 (-115) | Sacramento Kings at Phoenix Suns | +1.5% | 107.5 / 106.0 / 109.8 | under the minimum edge | `401910083|team_total|away_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Aday Mara over 6.5 Rebounds (Pinnacle +109) | Brooklyn Nets at Oklahoma City Thunder | +3.0% | typical outcome 8 against a line of 6.5; chance over: ours 51%, Pinnacle 45% | under the minimum edge | `prop|5174983|reb|over|6.5|401910082` |
| Kel'el Ware under 9.5 Rebounds (Pinnacle -102) | New York Knicks at Milwaukee Bucks | +1.8% | typical outcome 8 against a line of 9.5; chance over: ours 48%, Pinnacle 53% | under the minimum edge | `prop|5105623|reb|under|9.5|401910080` |
| De'Aaron Fox under 23.5 Pts & Rebs & Asts (Pinnacle -112) | Toronto Raptors at San Antonio Spurs | +1.8% | typical outcome 18.1 against a line of 23.5; chance over: ours 45%, Pinnacle 51%; out: Stephon Castle; blowout risk (spread 14.5) (-3% on the projection) | under the minimum edge | `prop|4066259|pra|under|23.5|401910088` |
| Neemias Queta over 8.5 Points (Pinnacle -110) | Charlotte Hornets at Boston Celtics | +1.2% | typical outcome 10.1 against a line of 8.5; chance over: ours 54%, Pinnacle 49% | under the minimum edge | `prop|4397424|pts|over|8.5|401910078` |
| De'Aaron Fox under 5.5 Assists (Pinnacle +101) | Toronto Raptors at San Antonio Spurs | +1.2% | typical outcome 4 against a line of 5.5; chance over: ours 49%, Pinnacle 54%; out: Stephon Castle; blowout risk (spread 14.5) (-2% on the projection) | under the minimum edge | `prop|4066259|ast|under|5.5|401910088` |
| VJ Edgecombe under 17.5 Points (Pinnacle -118) | Denver Nuggets at Philadelphia 76ers | +1.1% | typical outcome 13.9 against a line of 17.5; chance over: ours 45%, Pinnacle 49%; out: LeBron James, Joel Embiid; second night of a back-to-back (+6% on the projection) | under the minimum edge | `prop|5124612|pts|under|17.5|401910077` |
| Tyrese Maxey under 38.5 Pts & Rebs & Asts (Pinnacle -133) | Denver Nuggets at Philadelphia 76ers | +1.0% | typical outcome 32.8 against a line of 38.5; chance over: ours 42%, Pinnacle 47%; out: LeBron James, Joel Embiid; second night of a back-to-back (+6% on the projection) | under the minimum edge | `prop|4431678|pra|under|38.5|401910077` |
| Ja'Kobe Walter under 4.5 Rebounds (Pinnacle -131) | Toronto Raptors at San Antonio Spurs | +1.0% | typical outcome 3 against a line of 4.5; chance over: ours 42%, Pinnacle 47%; blowout risk (spread 14.5) (-6% on the projection) | under the minimum edge | `prop|4684272|reb|under|4.5|401910088` |
| De'Aaron Fox under 14.5 Points (Pinnacle -137) | Toronto Raptors at San Antonio Spurs | +1.0% | typical outcome 10 against a line of 14.5; chance over: ours 41%, Pinnacle 46%; out: Stephon Castle; blowout risk (spread 14.5) (-3% on the projection) | under the minimum edge | `prop|4066259|pts|under|14.5|401910088` |
| Devin Booker under 27.5 Points (Pinnacle -136) | Sacramento Kings at Phoenix Suns | +0.9% | typical outcome 22.2 against a line of 27.5; chance over: ours 41%, Pinnacle 46%; second night of a back-to-back; blowout risk (spread 10) (-5% on the projection) | under the minimum edge | `prop|3136193|pts|under|27.5|401910083` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 227 (Denver Nuggets at Philadelphia 76ers) | -110 | Wagerhouse 227, Pinnacle 228 |
| Wagerhouse trailing Pinnacle | Over 222 (Brooklyn Nets at Oklahoma City Thunder) | -110 | Wagerhouse 222, Pinnacle 223 |
