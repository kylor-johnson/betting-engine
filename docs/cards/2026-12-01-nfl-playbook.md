# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044); news picks staked: sourced news Pinnacle has not priced is what clears the bar (decisions 0029, 0044). Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-5-0, +0.86 units at the grade's size (+0.86 staked), closing-line value +2.0% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | paper | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Jacksonville Jaguars +3.5 (-110) | Jacksonville Jaguars at Chicago Bears | +6.7% | -2.6 / -3.4 / -0.3 | CHECK held: Nothing new since yesterday: Caleb Williams is still listed Questionable with an abdomen bruise and said he is "fine" (Jason Lieser, Chicago Sun-Times, ESPN feed Nov 26 15:41 MT), and Trevor Lawrence is active after a full game Sunday (ESPN feed Nov 29 14:51 MT). I found no news that explains a Jacksonville edge or says Pinnacle's Chicago number is wrong. Nothing found is a hold. | `401873100|side|away` |
| New Orleans Saints +7 (-110) | Green Bay Packers at New Orleans Saints | +6.0% | 5.5 / 7.0 / 0.9 | CHECK held: The market has news the model does not: Tyler Shough (right shoulder) is Questionable and still being evaluated (Matthew Paras, Times-Picayune, ESPN feed Nov 30 12:53 MT), and Kellen Moore confirmed Spencer Rattler starts if Shough cannot (Ross Jackson, WWL-TV, ESPN feed Nov 30 15:30 MT). The model prices New Orleans with Shough; the market's number already carries the doubt. Unresolved, and nothing says the market is wrong. | `401873099|side|home` |
| Over 43 (-110) | Buffalo Bills at New England Patriots | +4.8% | 45.2 / 43.0 / 49.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873105|total|over` |
| Over 46 (-110) | San Francisco 49ers at New York Giants | +3.8% | 47.9 / 46.0 / 51.4 | CHECK held: This run's trigger includes Brock Purdy moving from Out to Questionable in the ESPN feed, but the only news behind it is Kyle Shanahan saying Monday Purdy "had a good weekend" of rehab and the team will decide Wednesday whether he practices (Matt Barrows, The Athletic, ESPN feed Nov 30 14:19 MT). He is not cleared; Mac Jones started Sunday. The model's high total assumes the usual 49ers offense; the market's 46 prices Jones with a chance of Purdy. A Wednesday practice decision is not a reason the market is wrong. | `401873095|total|over` |
| Los Angeles Rams +2.5 (-110) | Kansas City Chiefs at Los Angeles Rams | +2.8% | 0.7 / 2.5 / -4.9 | under the minimum edge | `401873096|side|home` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Cincinnati Bengals at Cleveland Browns | Cleveland Browns -2.5: Deshaun Watson was carted off in the fourth quarter of Sunday night's loss to the Raiders (Daniel Oyefusi, ESPN.com, ESPN feed Nov 29 21:23 MT). He is now Out:  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Los Angeles Rams +2.5 (Kansas City Chiefs at Los Angeles Rams) | -110 | Wagerhouse +2.5, Pinnacle +1.5 (home spread) |
| Wagerhouse trailing Pinnacle | Kansas City Chiefs -1.5 (Kansas City Chiefs at Los Angeles Rams) | -110 | Wagerhouse +1.5, Pinnacle +2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cleveland Browns +7.5 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7.5, Pinnacle +7 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47 (Jacksonville Jaguars at Chicago Bears) | -110 | Wagerhouse 47, Pinnacle 48 |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals -7 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Atlanta Falcons +5.5 (Detroit Lions at Atlanta Falcons) | -110 | Wagerhouse +5.5, Pinnacle +4.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse 47.5, Pinnacle 48.5 |
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
