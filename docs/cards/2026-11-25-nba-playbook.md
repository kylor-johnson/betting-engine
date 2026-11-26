# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-3-0, +0.17 units at the grade's size (-0.26 staked), closing-line value -3.0% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Los Angeles Clippers team total over 111 (-115) | Los Angeles Clippers at Memphis Grizzlies | B | $12.5 | Los Angeles Clippers team total over 111 | Wed 6:00 PM | our handicap Los Angeles Clippers 115.9, Memphis Grizzlies 120.3 (market Los Angeles Clippers 110.9, Memphis Grizzlies 117.6). Blended at the playbook weight, our team total number is 112.9 against Wagerhouse's 111; win chance 56.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215 (-110) | Sacramento Kings at Golden St Warriors | +6.6% | 219.0 / 215.9 / 224.6 | CHECK held: The market knows about missing players the NBA script cannot see, and now one more. Sacramento's Zach LaVine (knee) went from questionable to out on the official report (feed Nov 25 15:40 MT), and Pinnacle has already moved most of the way for it. Golden State is without Stephen Curry (oblique tear, feed Nov 12 10:03 MT), Jimmy Butler, Kristaps Porzingis and Moses Moody, with Brandon Williams (Nov 24 13:58 MT) and Yaxel Lendeborg (Nov 24 16:20 MT) questionable. DraftKings' total fell from its opener, which fits all of this. Nothing says the low total is wrong. | `401909324|total|over` |
| Over 228 (-110) | Los Angeles Clippers at Memphis Grizzlies | +4.7% | 231.2 / 228.5 / 236.1 | CHECK held: Memphis is missing Scotty Pippen Jr. (back, ruled out Nov 24 16:04 MT), Jerami Grant (calf, Nov 22 21:04 MT), Cameron Boozer (ankle, Nov 23 16:07 MT) and GG Jackson; the Clippers are without Bradley Beal and Jordan Miller. DraftKings' total fell from its opener, which fits a thinner Memphis rotation that our script cannot see. I found nothing saying the market total is wrong. | `401909321|total|over` |
| Under 227 (-110) | San Antonio Spurs at Portland Trail Blazers | +2.0% | 225.0 / 227.4 / 220.5 | under the minimum edge | `401909325|total|under` |
| Phoenix Suns team total over 106.5 (-115) | Phoenix Suns at Houston Rockets | +1.1% | 107.8 / 106.7 / 109.5 | under the minimum edge | `401909323|team_total|away_over` |
| Milwaukee Bucks -1 (-110) | Brooklyn Nets at Milwaukee Bucks | -0.0% | -1.7 / -1.0 / -3.9 | under the minimum edge | `401909322|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Cam Spencer over 9.5 Points (Pinnacle -123) | Los Angeles Clippers at Memphis Grizzlies | +3.1% | typical outcome 14 against a line of 9.5; chance over: ours 58%, Pinnacle 52%; out: Cameron Boozer, Jerami Grant (+6% on the projection) | under the minimum edge | `prop|4433083|pts|over|9.5|401909321` |
| Brook Lopez over 12.5 Points (Pinnacle +144) | Los Angeles Clippers at Memphis Grizzlies | +3.0% | typical outcome 14 against a line of 12.5; chance over: ours 44%, Pinnacle 38% | under the minimum edge | `prop|3448|pts|over|12.5|401909321` |
| Cam Spencer over 4.5 Assists (Pinnacle -151) | Los Angeles Clippers at Memphis Grizzlies | +2.5% | typical outcome 7 against a line of 4.5; chance over: ours 63%, Pinnacle 56%; out: Cameron Boozer, Jerami Grant (+6% on the projection) | under the minimum edge | `prop|4433083|ast|over|4.5|401909321` |
| Cam Spencer over 1.5 Threes Made (Pinnacle +112) | Los Angeles Clippers at Memphis Grizzlies | +2.3% | typical outcome 2 against a line of 1.5; chance over: ours 49%, Pinnacle 44% | under the minimum edge | `prop|4433083|fg3m|over|1.5|401909321` |
| De'Aaron Fox under 25.5 Pts & Rebs & Asts (Pinnacle -144) | San Antonio Spurs at Portland Trail Blazers | +1.2% | typical outcome 18.9 against a line of 25.5; chance over: ours 40%, Pinnacle 45%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4066259|pra|under|25.5|401909325` |
| Isaiah Stewart under 3.5 Rebounds (Pinnacle +135) | Los Angeles Clippers at Memphis Grizzlies | +1.1% | typical outcome 3 against a line of 3.5; chance over: ours 56%, Pinnacle 60% | under the minimum edge | `prop|4432810|reb|under|3.5|401909321` |
| Jaime Jaquez over 1.5 Threes Made (Pinnacle +137) | Brooklyn Nets at Milwaukee Bucks | +1.1% | typical outcome 1 against a line of 1.5; chance over: ours 43%, Pinnacle 39% | under the minimum edge | `prop|4432848|fg3m|over|1.5|401909322` |
| Sidy Cissoko over 6.5 Points (Pinnacle +103) | San Antonio Spurs at Portland Trail Blazers | +0.8% | typical outcome 8 against a line of 6.5; chance over: ours 50%, Pinnacle 46% | under the minimum edge | `prop|5081727|pts|over|6.5|401909325` |
| Fred VanVleet over 5.5 Assists (Pinnacle +148) | Phoenix Suns at Houston Rockets | +0.8% | typical outcome 5 against a line of 5.5; chance over: ours 41%, Pinnacle 38%; blowout risk (spread 9.5) (-2% on the projection) | under the minimum edge | `prop|2991230|ast|over|5.5|401909323` |
| De'Aaron Fox under 14.5 Points (Pinnacle -132) | San Antonio Spurs at Portland Trail Blazers | +0.8% | typical outcome 10 against a line of 14.5; chance over: ours 42%, Pinnacle 47%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4066259|pts|under|14.5|401909325` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Sacramento Kings at Golden St Warriors | Sacramento Kings -2: Zach LaVine (knee) is listed as out for Wednesday's game at Golden State, moved from questionable to out on the official report (ESPN injury feed, Nov 25 15:40  | yes: partly priced: Pinnacle moved -1.5 of the -2 expected, -0.5 points still applied |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 232.5 (Brooklyn Nets at Milwaukee Bucks) | -110 | Wagerhouse 232.5, Pinnacle 231.5 |
| Wagerhouse trailing Pinnacle | Under 229.5 (Los Angeles Clippers at Memphis Grizzlies) | -110 | Wagerhouse 229.5, Pinnacle 228.5 |
| Wagerhouse trailing Pinnacle | Under 223.5 (Phoenix Suns at Houston Rockets) | -110 | Wagerhouse 223.5, Pinnacle 222.5 |
| Wagerhouse trailing Pinnacle | Under 218 (Sacramento Kings at Golden St Warriors) | -110 | Wagerhouse 218, Pinnacle 217 |
| Wagerhouse trailing Pinnacle | Sacramento Kings +8.5 (Sacramento Kings at Golden St Warriors) | -110 | Wagerhouse -8.5, Pinnacle -7.5 (home spread) |
