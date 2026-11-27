# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-5-0, -0.83 units at the grade's size (-1.26 staked), closing-line value -3.9% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Memphis Grizzlies team total over 109 (-115) | Memphis Grizzlies at Minnesota Timberwolves | B | $12.5 | Memphis Grizzlies team total over 109.5 | Fri 6:30 PM | our handicap Memphis Grizzlies 113.6, Minnesota Timberwolves 118.8 (market Memphis Grizzlies 109.2, Minnesota Timberwolves 113.9). Blended at the playbook weight, our team total number is 111.2 against Wagerhouse's 109; win chance 57.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 222.5 (-110) | Memphis Grizzlies at Minnesota Timberwolves | +5.4% | 226.0 / 222.6 / 232.4 | CHECK held: The market has a lot of availability news for this game: Memphis centers Zach Edey (ankle, 16:24 MT) and Isaiah Stewart (hip, 16:27 MT) and Minnesota's LaMelo Ball (ankle, 16:14 MT) are questionable on Friday's report, Anthony Edwards is out after knee surgery (Oct 29), and Memphis is without Jerami Grant and Cameron Boozer. Our script works from box scores and cannot see who plays Friday; a low total with this many questionable rotation players is what I would expect the market to post, and I found no source saying it is wrong. | `401909331|total|over` |
| New York Knicks team total over 112.5 (-115) | Miami Heat at New York Knicks | +4.1% | 114.7 / 112.6 / 117.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401909326|team_total|home_over` |
| Utah Jazz team total over 110.5 (-115) | Denver Nuggets at Utah Jazz | +4.0% | 112.6 / 110.3 / 116.1 | CHECK held: Utah is without Lauri Markkanen (hand fracture, feed Nov 11 11:22 MT) and Jaren Jackson Jr. (MCL, Oct 27), and both centers, Jusuf Nurkic (foot, Nov 26 17:08 MT) and Jaxson Hayes (knee, Nov 26 17:11 MT), are questionable tonight; Denver has no one on the feed. Pinnacle has Denver -10 and DraftKings moved from 9.5 to 10.5, so the market's low Utah number fits a thin, possibly center-less roster that our box-score script cannot see. Nothing new on Utah since yesterday's report, and I found no source saying the market is wrong. | `401909334|team_total|home_over` |
| Detroit Pistons team total over 114.5 (-115) | Milwaukee Bucks at Detroit Pistons | +2.8% | 116.3 / 114.9 / 118.2 | under the minimum edge | `401909327|team_total|home_over` |
| Over 218.5 (-110) | Brooklyn Nets at Toronto Raptors | +2.1% | 220.5 / 218.5 / 224.1 | under the minimum edge | `401909329|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Austin Reaves over 17.5 Points (Pinnacle +103) | Los Angeles Lakers at San Antonio Spurs | +3.5% | typical outcome 22 against a line of 17.5; chance over: ours 53%, Pinnacle 46%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4066457|pts|over|17.5|401909333` |
| Austin Reaves over 23.5 Pts & Rebs & Asts (Pinnacle -122) | Los Angeles Lakers at San Antonio Spurs | +3.1% | typical outcome 28.9 against a line of 23.5; chance over: ours 58%, Pinnacle 51%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4066457|pra|over|23.5|401909333` |
| Brook Lopez over 9.5 Points (Pinnacle -130) | New Orleans Pelicans at Los Angeles Clippers | +1.9% | typical outcome 13 against a line of 9.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|3448|pts|over|9.5|401909335` |
| Daniss Jenkins under 7.5 Assists (Pinnacle -113) | Milwaukee Bucks at Detroit Pistons | +1.8% | typical outcome 6 against a line of 7.5; chance over: ours 45%, Pinnacle 50%; out: Cade Cunningham; blowout risk (spread 10) (+5% on the projection) | under the minimum edge | `prop|5107199|ast|under|7.5|401909327` |
| Isaiah Joe under 15.5 Points (Pinnacle -105) | Milwaukee Bucks at Detroit Pistons | +1.8% | typical outcome 12 against a line of 15.5; chance over: ours 47%, Pinnacle 52%; out: Cade Cunningham (+4% on the projection) | under the minimum edge | `prop|4395702|pts|under|15.5|401909327` |
| Pascal Siakam over 3.5 Assists (Pinnacle +130) | Philadelphia 76ers at Indiana Pacers | +1.6% | typical outcome 3 against a line of 3.5; chance over: ours 45%, Pinnacle 41% | under the minimum edge | `prop|3149673|ast|over|3.5|401909328` |
| Saddiq Bey over 22.5 Pts & Rebs & Asts (Pinnacle -114) | New Orleans Pelicans at Los Angeles Clippers | +1.5% | typical outcome 25.9 against a line of 22.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|4397136|pra|over|22.5|401909335` |
| Cam Spencer over 4.5 Assists (Pinnacle -132) | Memphis Grizzlies at Minnesota Timberwolves | +1.2% | typical outcome 6 against a line of 4.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|4433083|ast|over|4.5|401909331` |
| Nikola Jokic under 48.5 Pts & Rebs & Asts (Pinnacle -112) | Denver Nuggets at Utah Jazz | +1.2% | typical outcome 42.8 against a line of 48.5; chance over: ours 46%, Pinnacle 51%; blowout risk (spread 10) (-2% on the projection) | under the minimum edge | `prop|3112335|pra|under|48.5|401909334` |
| Austin Reaves over 3.5 Assists (Pinnacle -114) | Los Angeles Lakers at San Antonio Spurs | +1.1% | typical outcome 4 against a line of 3.5; chance over: ours 54%, Pinnacle 50%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4066457|ast|over|3.5|401909333` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Miami Heat at New York Knicks | New York Knicks -1.5: OG Anunoby (calf) is doubtful for Friday's game against the Heat (official report via ESPN feed, Nov 26 14:57 MT). Starter likely out, sized 1.5 (not measured,  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Milwaukee Bucks at Detroit Pistons | Detroit Pistons -4: Cade Cunningham (knee) and Duncan Robinson (quadriceps) are out for Friday's game against the Bucks (official report via ESPN feed, Nov 26 15:25 and 15:26 MT);  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Philadelphia 76ers at Indiana Pacers | Philadelphia 76ers -3: Jaylen Brown (hamstring) is out for Friday's game against the Pacers (official report via ESPN feed, Nov 26 15:13 MT); Joel Embiid (illness) is questionable on  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Dallas Mavericks at Phoenix Suns | Dallas Mavericks -1.5: Dereck Lively II (foot) is out for Friday's game against the Suns (official report via ESPN feed, Nov 26 16:56 MT). Starting center out, sized 1.5 (not measured | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 218 (Brooklyn Nets at Toronto Raptors) | -110 | Wagerhouse 218, Pinnacle 219 |
| Wagerhouse trailing Pinnacle | Over 222.5 (Memphis Grizzlies at Minnesota Timberwolves) | -110 | Wagerhouse 222.5, Pinnacle 223.5 |
