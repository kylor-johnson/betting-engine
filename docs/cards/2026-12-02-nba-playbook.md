# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 9-11-0, -1.18 units at the grade's size (-2.50 staked), closing-line value -2.5% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215 (-110) | Minnesota Timberwolves at Los Angeles Clippers | +6.6% | 219.0 / 215.3 / 225.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910084|total|over` |
| Over 216.5 (-110) | Memphis Grizzlies at Detroit Pistons | +4.3% | 219.6 / 216.9 / 224.5 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910076|total|over` |
| Toronto Raptors team total over 101 (-115) | Toronto Raptors at San Antonio Spurs | +3.6% | 102.9 / 100.7 / 106.3 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910088|team_total|away_over` |
| Los Angeles Lakers team total under 119.5 (-115) | Los Angeles Lakers at New Orleans Pelicans | +2.4% | 117.8 / 119.1 / 115.9 | under the minimum edge | `401910081|team_total|away_under` |
| Over 218 (-110) | Orlando Magic at Dallas Mavericks | +2.0% | 220.0 / 218.6 / 222.8 | under the minimum edge | `401910079|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Cade Cunningham over 28.5 Pts & Rebs & Asts (Pinnacle -112) | Memphis Grizzlies at Detroit Pistons | +4.7% | typical outcome 36.1 against a line of 28.5; chance over: ours 58%, Pinnacle 49%; listed Questionable (official report); not adjusted | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4432166|pra|over|28.5|401910076` |
| Cade Cunningham over 17.5 Points (Pinnacle -115) | Memphis Grizzlies at Detroit Pistons | +3.9% | typical outcome 23 against a line of 17.5; chance over: ours 57%, Pinnacle 50%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4432166|pts|over|17.5|401910076` |
| John Collins over 1.5 Threes Made (Pinnacle +182) | Memphis Grizzlies at Detroit Pistons | +3.4% | typical outcome 2 against a line of 1.5; chance over: ours 39%, Pinnacle 33% | under the minimum edge | `prop|3908845|fg3m|over|1.5|401910076` |
| Aday Mara over 6.5 Rebounds (Pinnacle +112) | Brooklyn Nets at Oklahoma City Thunder | +3.2% | typical outcome 8 against a line of 6.5; chance over: ours 50%, Pinnacle 44% | under the minimum edge | `prop|5174983|reb|over|6.5|401910082` |
| Tyrese Maxey under 36.5 Pts & Rebs & Asts (Pinnacle -110) | Denver Nuggets at Philadelphia 76ers | +3.0% | typical outcome 29.8 against a line of 36.5; chance over: ours 45%, Pinnacle 51%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4431678|pra|under|36.5|401910077` |
| Tyrese Maxey under 27.5 Points (Pinnacle -122) | Denver Nuggets at Philadelphia 76ers | +2.9% | typical outcome 21.9 against a line of 27.5; chance over: ours 42%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4431678|pts|under|27.5|401910077` |
| Cade Cunningham over 1.5 Threes Made (Pinnacle +130) | Memphis Grizzlies at Detroit Pistons | +2.1% | typical outcome 2 against a line of 1.5; chance over: ours 46%, Pinnacle 41%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4432166|fg3m|over|1.5|401910076` |
| VJ Edgecombe under 27.5 Pts & Rebs & Asts (Pinnacle -102) | Denver Nuggets at Philadelphia 76ers | +2.1% | typical outcome 22 against a line of 27.5; chance over: ours 47%, Pinnacle 53%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|5124612|pra|under|27.5|401910077` |
| Immanuel Quickley under 18.5 Points (Pinnacle -102) | Toronto Raptors at San Antonio Spurs | +1.9% | typical outcome 14.1 against a line of 18.5; chance over: ours 48%, Pinnacle 53%; second night of a back-to-back; blowout risk (spread 13.5) (-8% on the projection) | under the minimum edge | `prop|4395724|pts|under|18.5|401910088` |
| VJ Edgecombe under 16.5 Points (Pinnacle -110) | Denver Nuggets at Philadelphia 76ers | +1.9% | typical outcome 13 against a line of 16.5; chance over: ours 46%, Pinnacle 51%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|5124612|pts|under|16.5|401910077` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 222 (Brooklyn Nets at Oklahoma City Thunder) | -110 | Wagerhouse 222, Pinnacle 223 |
