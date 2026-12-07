# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-10-0, +0.69 units at the grade's size (+0.36 staked), closing-line value +0.7% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Seattle Seahawks team total under 29.5 (-105) | Dallas Cowboys at Seattle Seahawks | B | tracked, not sent | Seattle Seahawks team total under 29 | Mon 6:15 PM | our handicap Dallas Cowboys 23.0, Seattle Seahawks 26.4 (market Dallas Cowboys 22.6, Seattle Seahawks 29.0). Blended at the playbook weight, our team total number is 28.3 against Wagerhouse's 29.5; win chance 54.8% against 51.2% needed. |
| Indianapolis Colts +3 (+100) | Indianapolis Colts at Philadelphia Eagles | B | tracked, not sent | Indianapolis Colts +3 | Sun 11:00 AM | our handicap Indianapolis Colts 20.8, Philadelphia Eagles 22.5 (market Indianapolis Colts 19.4, Philadelphia Eagles 22.2). Blended at the playbook weight, our side number is -2.6 against Wagerhouse's -3; win chance 55.1% against 50.0% needed. |
| Under 55 (-110) | Tennessee Titans at Detroit Lions | B | tracked, not sent | Under 54.5 | Sun 11:00 AM | our handicap Tennessee Titans 21.3, Detroit Lions 30.3 (market Tennessee Titans 23.0, Detroit Lions 31.5). Blended at the playbook weight, our total number is 53.5 against Wagerhouse's 55; win chance 55.4% against 52.4% needed. |
| Washington Commanders +3 (-110) | Houston Texans at Washington Commanders | B | tracked, not sent | Washington Commanders +3 | Sun 11:00 AM | our handicap Houston Texans 23.0, Washington Commanders 21.9 (market Houston Texans 23.8, Washington Commanders 21.0). Blended at the playbook weight, our side number is 2.4 against Wagerhouse's 3; win chance 55.9% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| New England Patriots +5 (-110) | Minnesota Vikings at New England Patriots | +6.7% | 3.0 / 4.9 / -2.7 | CHECK held: Drake Maye fractured his right fibula on Nov 15 and is expected out until about the end of the regular season (TSN report, Nov 2026); he was inactive again Dec 6 and ESPN lists him Out (feed Dec 7 16:40 UTC); Tommy DeVito has started since. The line opened Patriots +5.5 at DraftKings and Pinnacle is +5, which prices DeVito starting. The model's gap is what you would expect if it still leans on Maye's play; I found nothing the market has wrong. | `401873109|side|home` |
| Over 46.5 (-110) | Los Angeles Rams at San Francisco 49ers | +4.8% | 48.9 / 46.9 / 52.4 | CHECK held: The market knows something the model does not: Matthew Stafford hurt his right throwing shoulder on a hit late in the first half against the Chiefs on Dec 3, looked uncomfortable throwing on the sideline, had no tests done (Rams spokesperson, Bleacher Report Dec 4), and ESPN moved him Active to Questionable (Dec 5 14:09 MT); Rapoport expects him to play through it if possible. The side has moved from 49ers -4.5 at the DraftKings open to -6, which is the market pricing a real chance he sits or plays hurt, while the model's 52.4 assumes a healthy usual starter. Note: the engine's quarterback table names Cooper Kupp as his replacement, but the reporting says Stetson Bennett would start with Ty Simpson as backup. Nothing I found says the market has it wrong. | `401873120|total|over` |
| Indianapolis Colts +3 (-110) | Indianapolis Colts at Philadelphia Eagles | +2.7% | -2.6 / -2.8 / -1.8 | under the minimum edge | `401873114|side|away` |
| Los Angeles Chargers +3 (+100) | Los Angeles Chargers at Las Vegas Raiders | +1.6% | -2.8 / -3.2 / -1.5 | under the minimum edge | `401873118|side|away` |
| Denver Broncos -3 (+100) | Denver Broncos at New York Jets | +1.1% | 3.2 / 2.8 / 4.4 | under the minimum edge | `401873112|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Emanuel Wilson over 5.5 Rush Attempts (Pinnacle -113) | Dallas Cowboys at Seattle Seahawks | +4.7% | typical outcome 17 against a line of 5.5; chance over: ours 58%, Pinnacle 51%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|00-0038797|carries|over|5.5|401873108` |
| Emanuel Wilson over 19.5 Rushing Yards (Pinnacle -118) | Dallas Cowboys at Seattle Seahawks | +3.2% | typical outcome 56.6 against a line of 19.5; chance over: ours 57%, Pinnacle 52%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|19.5|401873108` |
| Zach Charbonnet under 0.5 Touchdowns (Pinnacle +151) | Dallas Cowboys at Seattle Seahawks | +2.2% | typical outcome 0 against a line of 0.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0039165|tds|under|0.5|401873108` |
| Zach Charbonnet under 18.5 Rush Attempts (Pinnacle -106) | Dallas Cowboys at Seattle Seahawks | +1.6% | typical outcome 15 against a line of 18.5; chance over: ours 47%, Pinnacle 51%; out: Jadarian Price; role up (59% share last two games vs 43%) (+15% on the projection) | under the minimum edge | `prop|00-0039165|carries|under|18.5|401873108` |
| Sam Darnold under 1.5 Touchdown Passes (Pinnacle +169) | Dallas Cowboys at Seattle Seahawks | +1.0% | typical outcome 1 against a line of 1.5; chance over: ours 62%, Pinnacle 64% | under the minimum edge | `prop|00-0034869|passing_tds|under|1.5|401873108` |
| Tory Horton over 7.5 Receiving Yards (Pinnacle +100) | Dallas Cowboys at Seattle Seahawks | +0.9% | typical outcome 14.3 against a line of 7.5; chance over: ours 51%, Pinnacle 48% | under the minimum edge | `prop|00-0040648|receiving_yards|over|7.5|401873108` |
| Emanuel Wilson over 0.5 Touchdowns (Pinnacle +318) | Dallas Cowboys at Seattle Seahawks | +0.5% | typical outcome 0 against a line of 0.5; chance over: ours 24%, Pinnacle 23% | under the minimum edge | `prop|00-0038797|tds|over|0.5|401873108` |
| Jaxon Smith-Njigba under 7.5 Receptions (Pinnacle +103) | Dallas Cowboys at Seattle Seahawks | +0.4% | typical outcome 7 against a line of 7.5; chance over: ours 50%, Pinnacle 53% | under the minimum edge | `prop|00-0038543|receptions|under|7.5|401873108` |
| AJ Barner under 2.5 Receptions (Pinnacle +137) | Dallas Cowboys at Seattle Seahawks | +0.2% | typical outcome 2 against a line of 2.5; chance over: ours 58%, Pinnacle 60% | under the minimum edge | `prop|00-0039793|receptions|under|2.5|401873108` |
| Jason Myers under 1.5 Field Goals (Pinnacle +126) | Dallas Cowboys at Seattle Seahawks | +0.1% | typical outcome 1 against a line of 1.5; chance over: ours 56%, Pinnacle 58% | under the minimum edge | `prop|00-0031492|fg_made|under|1.5|401873108` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Atlanta Falcons at Cleveland Browns | Atlanta Falcons -4.4: Engine quarterback value (decisions 0050, 0051): Tori McElhaney: "Falcons head coach Kevin Stefanski said Michael Penix (shoulder) will not play in Week 14 agai | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; the model counts the starter out instead, decision 0050 |
| Atlanta Falcons at Cleveland Browns | total -3.2: Engine quarterback value (decisions 0050, 0051): Tori McElhaney: "Falcons head coach Kevin Stefanski said Michael Penix (shoulder) will not play in Week 14 agai | NO: not applied: the script counts Atlanta Falcons's backup quarterback, so its total has the absence already, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | Los Angeles Rams -2.2: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Cooper Kupp (EPA a dropback +0.105 agai | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Cooper Kupp (EPA a dropback +0.105 agai | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| NFL derivatives (halves, team totals) | Seattle Seahawks team total under 29.5 (Dallas Cowboys at Seattle Seahawks) | -106 | Game home team total: ours 28.2 against Pinnacle 29.5 (-106), +4.1% |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Cincinnati Bengals +2.5 (Kansas City Chiefs at Cincinnati Bengals) | -110 | Wagerhouse +2.5, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Detroit Lions -9 (Tennessee Titans at Detroit Lions) | -110 | Wagerhouse -9, Pinnacle -10 (home spread) |
| Wagerhouse trailing Pinnacle | Under 42.5 (Denver Broncos at New York Jets) | -110 | Wagerhouse 42.5, Pinnacle 41.5 |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Over 46.5 (Los Angeles Rams at San Francisco 49ers) | -110 | Wagerhouse 46.5, Pinnacle 47.5 |
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
