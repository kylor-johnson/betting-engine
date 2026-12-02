# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: staked, except team totals, tracked, not sent (decision 0044); news picks staked: sourced news Pinnacle has not priced is what clears the bar (decisions 0029, 0044). Props: staked. Units: $50; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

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
| Jacksonville Jaguars +3.5 (-110) | Jacksonville Jaguars at Chicago Bears | +6.5% | -2.7 / -3.4 / -0.3 | CHECK held: Nothing new: Caleb Williams is still listed Questionable with an abdomen bruise and said he is "fine" (Jason Lieser, Chicago Sun-Times, ESPN feed Nov 26 15:41 MT), and Trevor Lawrence is active after a full game Sunday (ESPN feed Nov 29 14:51 MT). I found no news that explains a Jacksonville edge or says Pinnacle's Chicago number is wrong. Nothing found is a hold. | `401873100|side|away` |
| Miami Dolphins +16.5 (-110) | Miami Dolphins at Denver Broncos | +5.0% | -13.9 / -16.3 / -7.0 | CHECK held: I checked both quarterbacks. Malik Willis is on injured reserve (groin/core), and Jeff Hafley said Monday he is "not sure" Willis will be ready when eligible after Week 13 (C. Isaiah Smalls II, Miami Herald, ESPN feed Nov 30 10:26 MT). Kyle McCord started Sunday's 23-12 loss to the Jets. Bo Nix is active with no note. If the model is pricing Miami with its usual starter, that is the gap. The market's Denver number prices McCord, and I found nothing that says it is wrong. | `401873103|side|away` |
| Over 43 (-110) | Buffalo Bills at New England Patriots | +4.9% | 45.3 / 43.1 / 49.4 | CHECK held: The market knows what the model does not: Drake Maye is listed Out (ESPN feed Nov 30 09:30 MT) and Tommy DeVito starts. The model's high total leans on Maye-era Patriots play-by-play; the market's 43 prices DeVito. Josh Allen is active with no note. | `401873105|total|over` |
| Over 46 (-110) | San Francisco 49ers at New York Giants | +4.1% | 48.0 / 46.0 / 51.7 | CHECK held: This run's trigger is on this game, but it does not touch the Giants' starter: Jameis Winston, newly listed Questionable with no detail (ESPN feed Dec 2 05:59 MT), is a backup behind J.J. McCarthy, who is Active after Sunday's win over the Colts. On the 49ers side Brock Purdy is still Questionable and the team will decide Wednesday whether he practices (Matt Barrows, The Athletic, ESPN feed Nov 30 14:19 MT); Mac Jones started Sunday. The market's 46 prices Jones with a chance of Purdy. Nothing says it is wrong. | `401873095|total|over` |
| New Orleans Saints +6.5 (-110) | Green Bay Packers at New Orleans Saints | +4.0% | 5.0 / 6.3 / 0.9 | CHECK held: The market has what the model does not. Tyler Shough is Out with a separated right shoulder and a roughly six-week timeline (Adam Schefter, ESPN feed Dec 1 12:45 MT), and Spencer Rattler is in line to start against Green Bay (ESPN feed Dec 1 12:17 MT). The model prices New Orleans with Shough. Pinnacle's Saints +7.5 had already moved for the doubt and held after the report, so it prices Rattler. | `401873099|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Konata Mumpfield under 3.5 Receptions (Pinnacle +102) | Kansas City Chiefs at Los Angeles Rams | +3.2% | typical outcome 2 against a line of 3.5; chance over: ours 47%, Pinnacle 53% | under the minimum edge | `prop|00-0040590|receptions|under|3.5|401873096` |
| Emmett Johnson over 6.5 Rush Attempts (Pinnacle -111) | Kansas City Chiefs at Los Angeles Rams | +3.1% | typical outcome 13 against a line of 6.5; chance over: ours 56%, Pinnacle 50%; role up (80% share last two games vs 36%) (+19% on the projection) | under the minimum edge | `prop|00-0041013|carries|over|6.5|401873096` |
| Emmett Johnson over 0.5 Touchdowns (Pinnacle +295) | Kansas City Chiefs at Los Angeles Rams | +1.8% | typical outcome 0 against a line of 0.5; chance over: ours 27%, Pinnacle 24% | under the minimum edge | `prop|00-0041013|tds|over|0.5|401873096` |
| Konata Mumpfield under 46.5 Receiving Yards (Pinnacle -111) | Kansas City Chiefs at Los Angeles Rams | +1.6% | typical outcome 20.7 against a line of 46.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0040590|receiving_yards|under|46.5|401873096` |
| Emmett Johnson over 22.5 Rushing Yards (Pinnacle -112) | Kansas City Chiefs at Los Angeles Rams | +1.3% | typical outcome 41.5 against a line of 22.5; chance over: ours 54%, Pinnacle 50%; role up (80% share last two games vs 36%) (+19% on the projection) | under the minimum edge | `prop|00-0041013|rushing_yards|over|22.5|401873096` |
| Justin Jefferson under 6.5 Receptions (Pinnacle +108) | Carolina Panthers at Minnesota Vikings | +1.1% | typical outcome 5 against a line of 6.5; chance over: ours 51%, Pinnacle 55% | under the minimum edge | `prop|00-0036322|receptions|under|6.5|401873106` |
| Justin Jefferson under 81.5 Receiving Yards (Pinnacle -114) | Carolina Panthers at Minnesota Vikings | +0.4% | typical outcome 54.2 against a line of 81.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|00-0036322|receiving_yards|under|81.5|401873106` |
| Matthew Stafford over 1.5 Touchdown Passes (Pinnacle +185) | Kansas City Chiefs at Los Angeles Rams | +0.2% | typical outcome 1 against a line of 1.5; chance over: ours 35%, Pinnacle 33% | under the minimum edge | `prop|00-0026498|passing_tds|over|1.5|401873096` |
| Ryan Flournoy over 2.5 Receptions (Pinnacle +116) | Dallas Cowboys at Seattle Seahawks | +0.2% | typical outcome 3 against a line of 2.5; chance over: ours 46%, Pinnacle 43% | under the minimum edge | `prop|00-0039410|receptions|over|2.5|401873108` |
| Colby Parkinson under 2.5 Receptions (Pinnacle +139) | Kansas City Chiefs at Los Angeles Rams | +0.0% | typical outcome 2 against a line of 2.5; chance over: ours 58%, Pinnacle 60% | under the minimum edge | `prop|00-0036244|receptions|under|2.5|401873096` |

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
| Wagerhouse trailing Pinnacle | Washington Commanders -4.5 (Washington Commanders at Tennessee Titans) | -110 | Wagerhouse +4.5, Pinnacle +5.5 (home spread) |
| Wagerhouse trailing Pinnacle | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse -16.5, Pinnacle -15 (home spread) |
| Early-week NFL against public ratings | Arizona Cardinals +4.5 (Philadelphia Eagles at Arizona Cardinals) | -110 | ratings home margin -2.7, Wagerhouse home spread +4.5 |
| Early-week NFL against public ratings | Miami Dolphins +16.5 (Miami Dolphins at Denver Broncos) | -110 | ratings home margin +12.5, Wagerhouse home spread -16.5 |
| Wagerhouse trailing Pinnacle | Over 35.5 (Miami Dolphins at Denver Broncos) | -110 | Wagerhouse 35.5, Pinnacle 36.5 |
| NFL derivatives (halves, team totals) | 1st Half Miami Dolphins +8.5 (Miami Dolphins at Denver Broncos) | -106 | 1st Half spread: ours 7.1 against Pinnacle -8.5 (-106), +4.3% |
| Early-week NFL against public ratings | New England Patriots +10 (Buffalo Bills at New England Patriots) | -120 | ratings home margin -5.1, Wagerhouse home spread +10 |
| Wagerhouse trailing Pinnacle | Buffalo Bills -9.5 (Buffalo Bills at New England Patriots) | -110 | Wagerhouse +9.5, Pinnacle +10.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
| Early-week NFL against public ratings | Pittsburgh Steelers +2.5 (Houston Texans at Pittsburgh Steelers) | -110 | ratings home margin +1.1, Wagerhouse home spread +2.5 |
