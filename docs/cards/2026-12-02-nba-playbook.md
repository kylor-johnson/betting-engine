# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 9-11-0, -1.18 units at the grade's size (-2.50 staked), closing-line value -2.5% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 215 (-110) | Toronto Raptors at San Antonio Spurs | B | paper | Over 215.5 | Wed 6:00 PM | our handicap Toronto Raptors 106.3, San Antonio Spurs 114.9 (market Toronto Raptors 101.0, San Antonio Spurs 115.0). Blended at the playbook weight, our total number is 217.8 against Wagerhouse's 215; win chance 56.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 214 (-110) | Minnesota Timberwolves at Los Angeles Clippers | +7.5% | 218.4 / 214.3 / 225.9 | CHECK held: The market knows about absences the model underweights. Minnesota is without Anthony Edwards (knee surgery, feed Oct 29), Donte DiVincenzo (Achilles, targeting January, feed Nov 24) and Jaylen Clark (hamstring, feed Nov 29), and LaMelo Ball sat Tuesday with an ankle (feed Nov 30 15:49 MT) with no update for tonight. The Clippers are without Bradley Beal and Jordan Miller, and Yanic Konan Niederhauser was downgraded to out Tuesday (feed Dec 2 07:57 MT). Both teams played Tuesday. The model's high total is the same overestimate that the market corrected on Minnesota's game yesterday; I found nothing saying an over beats this market. | `401910084|total|over` |
| Over 216 (-110) | Memphis Grizzlies at Detroit Pistons | +4.1% | 218.7 / 215.7 / 224.5 | CHECK held: Detroit ruled out Jalen Duren (hamstring, feed Dec 1 16:53 MT) and lists Cade Cunningham (knee), Kevin Huerter (calf) and Paul Reed (wrist) as questionable (feed Dec 1 15:22 MT). Memphis is without Jerami Grant, Cameron Boozer, GG Jackson and Scotty Pippen Jr., is on the second night of a back-to-back, and Zach Edey sat Tuesday with an ankle (feed Dec 2 07:55 MT). Pinnacle's 216.5 matches DraftKings' opener, so the news was known when the line was set. Absences on both sides point to fewer points, not more; nothing sourced supports the over. The 10:00 MT run's trigger had Jerami Grant and Cameron Boozer leaving the official report, but the ESPN feed still has Grant re-evaluated two weeks from Nov 23 and Boozer four weeks from Nov 23, and the official PDF did not load, so neither return is confirmed. | `401910076|total|over` |
| Over 218 (-110) | Orlando Magic at Dallas Mavericks | +2.0% | 220.0 / 218.5 / 222.8 | under the minimum edge | `401910079|total|over` |
| Sacramento Kings +10 (-110) | Sacramento Kings at Phoenix Suns | +1.9% | -8.7 / -9.7 / -5.7 | under the minimum edge | `401910083|side|away` |
| New Orleans Pelicans +8.5 (-110) | Los Angeles Lakers at New Orleans Pelicans | +1.6% | 7.2 / 8.4 / 3.7 | under the minimum edge | `401910081|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Cade Cunningham over 28.5 Pts & Rebs & Asts (Pinnacle -135) | Memphis Grizzlies at Detroit Pistons | +3.5% | typical outcome 36.4 against a line of 28.5; chance over: ours 61%, Pinnacle 54%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4432166|pra|over|28.5|401910076` |
| Cade Cunningham over 17.5 Points (Pinnacle -126) | Memphis Grizzlies at Detroit Pistons | +3.1% | typical outcome 23 against a line of 17.5; chance over: ours 59%, Pinnacle 52%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4432166|pts|over|17.5|401910076` |
| Tyrese Maxey under 36.5 Pts & Rebs & Asts (Pinnacle -110) | Denver Nuggets at Philadelphia 76ers | +3.0% | typical outcome 29.8 against a line of 36.5; chance over: ours 45%, Pinnacle 51%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4431678|pra|under|36.5|401910077` |
| Aday Mara over 6.5 Rebounds (Pinnacle +109) | Brooklyn Nets at Oklahoma City Thunder | +2.9% | typical outcome 8 against a line of 6.5; chance over: ours 51%, Pinnacle 45% | under the minimum edge | `prop|5174983|reb|over|6.5|401910082` |
| VJ Edgecombe under 16.5 Points (Pinnacle +105) | Denver Nuggets at Philadelphia 76ers | +2.9% | typical outcome 13 against a line of 16.5; chance over: ours 48%, Pinnacle 54%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|5124612|pts|under|16.5|401910077` |
| Tyrese Maxey under 27.5 Points (Pinnacle -122) | Denver Nuggets at Philadelphia 76ers | +2.8% | typical outcome 21.9 against a line of 27.5; chance over: ours 42%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4431678|pts|under|27.5|401910077` |
| John Collins over 1.5 Threes Made (Pinnacle +174) | Memphis Grizzlies at Detroit Pistons | +2.8% | typical outcome 2 against a line of 1.5; chance over: ours 39%, Pinnacle 34% | under the minimum edge | `prop|3908845|fg3m|over|1.5|401910076` |
| VJ Edgecombe under 28.5 Pts & Rebs & Asts (Pinnacle -111) | Denver Nuggets at Philadelphia 76ers | +2.3% | typical outcome 22 against a line of 28.5; chance over: ours 45%, Pinnacle 51%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|5124612|pra|under|28.5|401910077` |
| Kel'el Ware under 9.5 Rebounds (Pinnacle -102) | New York Knicks at Milwaukee Bucks | +2.0% | typical outcome 8 against a line of 9.5; chance over: ours 48%, Pinnacle 53% | under the minimum edge | `prop|5105623|reb|under|9.5|401910080` |
| Immanuel Quickley under 18.5 Points (Pinnacle -107) | Toronto Raptors at San Antonio Spurs | +1.4% | typical outcome 14.1 against a line of 18.5; chance over: ours 47%, Pinnacle 52%; second night of a back-to-back; blowout risk (spread 13.5) (-8% on the projection) | under the minimum edge | `prop|4395724|pts|under|18.5|401910088` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 222 (Brooklyn Nets at Oklahoma City Thunder) | -110 | Wagerhouse 222, Pinnacle 223 |
