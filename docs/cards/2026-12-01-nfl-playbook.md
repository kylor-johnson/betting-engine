# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044); news picks staked: sourced news Pinnacle has not priced is what clears the bar (decisions 0029, 0044). Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-5-0, +0.86 units at the grade's size (+0.86 staked), closing-line value +2.0% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Jacksonville Jaguars +3.5 (-110) | Jacksonville Jaguars at Chicago Bears | B | paper | Jacksonville Jaguars +3 | Sun 11:00 AM | our handicap Jacksonville Jaguars 24.0, Chicago Bears 24.3 (market Jacksonville Jaguars 21.7, Chicago Bears 24.9). Blended at the playbook weight, our side number is -2.4 against Wagerhouse's -3.5; win chance 60.2% against 52.4% needed. |
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | paper | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Miami Dolphins +16.5 (-110) | Miami Dolphins at Denver Broncos | +5.0% | -13.9 / -16.3 / -7.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873103|side|away` |
| Over 43 (-110) | Buffalo Bills at New England Patriots | +4.9% | 45.3 / 43.1 / 49.4 | CHECK held: New CHECK row at the 08:15 run. The market knows what the model does not: Drake Maye is listed Out (ESPN feed Nov 30 09:30 MT) after the ankle injury an AP source said will keep him out indefinitely (reported Nov 17), and Tommy DeVito starts. The model's high total leans on Maye-era Patriots play-by-play; the market's 43 prices DeVito. Josh Allen is active with no note. Nothing says the market is wrong. | `401873105|total|over` |
| New Orleans Saints +7 (-120) | Green Bay Packers at New Orleans Saints | +4.5% | 5.0 / 6.3 / 0.9 | CHECK held: Updated at the 14:33 MT run: the market has what the model does not. Tyler Shough is now Out with a separated right shoulder and a roughly six-week timeline (Adam Schefter, ESPN feed Dec 1 12:45 MT), and Spencer Rattler is in line to start against Green Bay (ESPN feed Dec 1 12:17 MT). The model prices New Orleans with Shough. Pinnacle's Saints +7.5 had already moved for the doubt and held after the report, so it prices Rattler. This side is the wrong way round for the news. | `401873099|side|home` |
| Over 46 (-110) | San Francisco 49ers at New York Giants | +4.2% | 48.0 / 46.0 / 51.7 | CHECK held: This run's trigger includes Brock Purdy moving from Out to Questionable in the ESPN feed, but the only news behind it is Kyle Shanahan saying Monday Purdy "had a good weekend" of rehab and the team will decide Wednesday whether he practices (Matt Barrows, The Athletic, ESPN feed Nov 30 14:19 MT). He is not cleared; Mac Jones started Sunday. The model's high total assumes the usual 49ers offense; the market's 46 prices Jones with a chance of Purdy. A Wednesday practice decision is not a reason the market is wrong. | `401873095|total|over` |
| Los Angeles Rams +2.5 (-110) | Kansas City Chiefs at Los Angeles Rams | +2.8% | 0.7 / 2.5 / -4.9 | under the minimum edge | `401873096|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Konata Mumpfield under 47.5 Receiving Yards (Pinnacle -119) | Kansas City Chiefs at Los Angeles Rams | +0.9% | typical outcome 21.3 against a line of 47.5; chance over: ours 45%, Pinnacle 49% | under the minimum edge | `prop|00-0040590|receiving_yards|under|47.5|401873096` |
| Emmett Johnson over 20.5 Rushing Yards (Pinnacle -118) | Kansas City Chiefs at Los Angeles Rams | +0.7% | typical outcome 41.8 against a line of 20.5; chance over: ours 55%, Pinnacle 51%; role up (80% share last two games vs 36%) (+19% on the projection) | under the minimum edge | `prop|00-0041013|rushing_yards|over|20.5|401873096` |
| Konata Mumpfield under 4.5 Receptions (Pinnacle -185) | Kansas City Chiefs at Los Angeles Rams | +0.6% | typical outcome 2 against a line of 4.5; chance over: ours 35%, Pinnacle 39% | under the minimum edge | `prop|00-0040590|receptions|under|4.5|401873096` |
| Matthew Stafford over 1.5 Touchdown Passes (Pinnacle +182) | Kansas City Chiefs at Los Angeles Rams | -0.2% | typical outcome 1 against a line of 1.5; chance over: ours 35%, Pinnacle 33% | under the minimum edge | `prop|00-0026498|passing_tds|over|1.5|401873096` |
| Kenneth Walker III over 61.5 Rushing Yards (Pinnacle -115) | Kansas City Chiefs at Los Angeles Rams | -1.4% | typical outcome 76.4 against a line of 61.5; chance over: ours 52%, Pinnacle 50% | under the minimum edge | `prop|00-0038134|rushing_yards|over|61.5|401873096` |
| Rashee Rice over 4.5 Receptions (Pinnacle +124) | Kansas City Chiefs at Los Angeles Rams | -1.6% | typical outcome 5 against a line of 4.5; chance over: ours 43%, Pinnacle 42% | under the minimum edge | `prop|00-0039067|receptions|over|4.5|401873096` |
| Blake Corum under 71.5 Rushing Yards (Pinnacle -115) | Kansas City Chiefs at Los Angeles Rams | -1.6% | typical outcome 61 against a line of 71.5; chance over: ours 48%, Pinnacle 50%; role up (53% share last two games vs 39%) (+7% on the projection) | under the minimum edge | `prop|00-0039738|rushing_yards|under|71.5|401873096` |
| Matthew Stafford over 210.5 Passing Yards (Pinnacle -116) | Kansas City Chiefs at Los Angeles Rams | -1.7% | typical outcome 231.2 against a line of 210.5; chance over: ours 52%, Pinnacle 50% | under the minimum edge | `prop|00-0026498|passing_yards|over|210.5|401873096` |
| Josh Downs under 3.5 Receptions (Pinnacle -131) | Kansas City Chiefs at Los Angeles Rams | -2.2% | typical outcome 3 against a line of 3.5; chance over: ours 45%, Pinnacle 47% | under the minimum edge | `prop|00-0038997|receptions|under|3.5|401873096` |
| Josh Downs under 35.5 Receiving Yards (Pinnacle -114) | Kansas City Chiefs at Los Angeles Rams | -2.2% | typical outcome 29.2 against a line of 35.5; chance over: ours 49%, Pinnacle 50% | under the minimum edge | `prop|00-0038997|receiving_yards|under|35.5|401873096` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Cincinnati Bengals at Cleveland Browns | Cleveland Browns -2.5: Deshaun Watson was carted off in the fourth quarter of Sunday night's loss to the Raiders (Daniel Oyefusi, ESPN.com, ESPN feed Nov 29 21:23 MT). He is now Out:  | NO: not applied: the research agent marked this game Pass, decision 0044 |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Los Angeles Rams +2.5 (Kansas City Chiefs at Los Angeles Rams) | -110 | Wagerhouse +2.5, Pinnacle +1.5 (home spread) |
| Wagerhouse trailing Pinnacle | Kansas City Chiefs -1.5 (Kansas City Chiefs at Los Angeles Rams) | -110 | Wagerhouse +1.5, Pinnacle +2.5 (home spread) |
| Early-week NFL against public ratings | Los Angeles Rams +2 (Kansas City Chiefs at Los Angeles Rams) | -110 | ratings home margin +1.9, Wagerhouse home spread +2 |
| Wagerhouse trailing Pinnacle | Cleveland Browns +7.5 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7.5, Pinnacle +7 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47 (Jacksonville Jaguars at Chicago Bears) | -110 | Wagerhouse 47, Pinnacle 48 |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals -7 (Cincinnati Bengals at Cleveland Browns) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Atlanta Falcons +5.5 (Detroit Lions at Atlanta Falcons) | -110 | Wagerhouse +5.5, Pinnacle +4.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 47.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse 47.5, Pinnacle 48.5 |
| Wagerhouse trailing Pinnacle | Tampa Bay Buccaneers -7 (Los Angeles Chargers at Tampa Bay Buccaneers) | -110 | Wagerhouse -7, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Green Bay Packers -7 (Green Bay Packers at New Orleans Saints) | -110 | Wagerhouse +7, Pinnacle +7.5 (home spread) |
| Early-week NFL against public ratings | Jacksonville Jaguars +3.5 (Jacksonville Jaguars at Chicago Bears) | -110 | ratings home margin -0.3, Wagerhouse home spread -3.5 |
| Early-week NFL against public ratings | New Orleans Saints +7 (Green Bay Packers at New Orleans Saints) | -110 | ratings home margin -3.7, Wagerhouse home spread +7 |
| Wagerhouse trailing Pinnacle | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse -16.5, Pinnacle -15 (home spread) |
| Early-week NFL against public ratings | Arizona Cardinals +4.5 (Philadelphia Eagles at Arizona Cardinals) | -110 | ratings home margin -2.7, Wagerhouse home spread +4.5 |
| Early-week NFL against public ratings | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | ratings home margin +12.5, Wagerhouse home spread -16.5 |
| Early-week NFL against public ratings | New England Patriots +10 (Buffalo Bills at New England Patriots) | -120 | ratings home margin -5.1, Wagerhouse home spread +10 |
| Wagerhouse trailing Pinnacle | Buffalo Bills -9.5 (Buffalo Bills at New England Patriots) | -110 | Wagerhouse +9.5, Pinnacle +10.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
| Early-week NFL against public ratings | Pittsburgh Steelers +2.5 (Houston Texans at Pittsburgh Steelers) | -110 | ratings home margin +1.1, Wagerhouse home spread +2.5 |
