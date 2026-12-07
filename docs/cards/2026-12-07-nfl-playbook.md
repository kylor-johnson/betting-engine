# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-10-0, +0.69 units at the grade's size (+0.36 staked), closing-line value +0.7% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Seattle Seahawks team total under 29.5 (-105) | Dallas Cowboys at Seattle Seahawks | B | tracked, not sent | Seattle Seahawks team total under 29 | Mon 6:15 PM | our handicap Dallas Cowboys 23.0, Seattle Seahawks 26.4 (market Dallas Cowboys 22.6, Seattle Seahawks 29.0). Blended at the playbook weight, our team total number is 28.3 against Wagerhouse's 29.5; win chance 54.8% against 51.2% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| New England Patriots +5 (-110) | Minnesota Vikings at New England Patriots | +6.7% | 3.0 / 4.9 / -2.7 | CHECK held: Drake Maye fractured his right fibula on Nov 15 and is expected out until about the end of the regular season (TSN report, Nov 2026); he was inactive again Dec 6 (ESPN feed Dec 6 20:00 UTC) and Tommy DeVito has started since. The line opened Patriots +5.5 at DraftKings and Pinnacle is +5, which prices DeVito starting. The model's gap is what you would expect if it still leans on Maye's play; I found nothing the market has wrong. | `401873109|side|home` |
| Over 47 (-110) | Los Angeles Rams at San Francisco 49ers | +3.4% | 48.9 / 47.0 / 52.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401873120|total|over` |
| Over 40.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +2.5% | 42.0 / 40.3 / 45.2 | under the minimum edge | `401873123|total|over` |
| Washington Commanders +3.5 (-110) | Houston Texans at Washington Commanders | +2.4% | 2.9 / 3.5 / 1.1 | under the minimum edge | `401873113|side|home` |
| Los Angeles Chargers +3 (+100) | Los Angeles Chargers at Las Vegas Raiders | +1.6% | -2.8 / -3.2 / -1.5 | under the minimum edge | `401873118|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Emanuel Wilson over 5.5 Rush Attempts (Pinnacle -124) | Dallas Cowboys at Seattle Seahawks | +4.2% | typical outcome 17 against a line of 5.5; chance over: ours 60%, Pinnacle 53%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|00-0038797|carries|over|5.5|401873108` |
| Emanuel Wilson over 19.5 Rushing Yards (Pinnacle -117) | Dallas Cowboys at Seattle Seahawks | +3.3% | typical outcome 56.6 against a line of 19.5; chance over: ours 57%, Pinnacle 52%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|19.5|401873108` |
| Zach Charbonnet under 0.5 Touchdowns (Pinnacle +150) | Dallas Cowboys at Seattle Seahawks | +2.1% | typical outcome 0 against a line of 0.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0039165|tds|under|0.5|401873108` |
| Tory Horton over 4.5 Receiving Yards (Pinnacle -117) | Dallas Cowboys at Seattle Seahawks | +1.5% | typical outcome 14.3 against a line of 4.5; chance over: ours 55%, Pinnacle 52% | under the minimum edge | `prop|00-0040648|receiving_yards|over|4.5|401873108` |
| Zach Charbonnet under 19.5 Rush Attempts (Pinnacle -126) | Dallas Cowboys at Seattle Seahawks | +1.4% | typical outcome 15 against a line of 19.5; chance over: ours 43%, Pinnacle 47%; out: Jadarian Price; role up (59% share last two games vs 43%) (+15% on the projection) | under the minimum edge | `prop|00-0039165|carries|under|19.5|401873108` |
| Jason Myers under 1.5 Field Goals (Pinnacle +144) | Dallas Cowboys at Seattle Seahawks | +0.8% | typical outcome 1 against a line of 1.5; chance over: ours 58%, Pinnacle 61% | under the minimum edge | `prop|00-0031492|fg_made|under|1.5|401873108` |
| Emanuel Wilson over 0.5 Touchdowns (Pinnacle +318) | Dallas Cowboys at Seattle Seahawks | +0.5% | typical outcome 0 against a line of 0.5; chance over: ours 24%, Pinnacle 23% | under the minimum edge | `prop|00-0038797|tds|over|0.5|401873108` |
| Jaxon Smith-Njigba under 7.5 Receptions (Pinnacle +101) | Dallas Cowboys at Seattle Seahawks | +0.4% | typical outcome 7 against a line of 7.5; chance over: ours 50%, Pinnacle 52% | under the minimum edge | `prop|00-0038543|receptions|under|7.5|401873108` |
| Zach Charbonnet under 78.5 Rushing Yards (Pinnacle -104) | Dallas Cowboys at Seattle Seahawks | +0.3% | typical outcome 63.1 against a line of 78.5; chance over: ours 49%, Pinnacle 51%; out: Jadarian Price; role up (59% share last two games vs 43%) (+15% on the projection) | under the minimum edge | `prop|00-0039165|rushing_yards|under|78.5|401873108` |
| AJ Barner under 2.5 Receptions (Pinnacle +139) | Dallas Cowboys at Seattle Seahawks | +0.3% | typical outcome 2 against a line of 2.5; chance over: ours 58%, Pinnacle 60% | under the minimum edge | `prop|00-0039793|receptions|under|2.5|401873108` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Atlanta Falcons at Cleveland Browns | Atlanta Falcons -1.9: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Questionable. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 agains | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Atlanta Falcons at Cleveland Browns | total -1.4: Engine quarterback value (decisions 0050, 0051): ESPN: Out to Questionable. Michael Penix Jr. is worth 4.4 points over Cooper Rush (EPA a dropback -0.044 agains | NO: priced: the news broke 2026-11-30 11:06 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | Los Angeles Rams -2.2: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Cooper Kupp (EPA a dropback +0.105 agai | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |
| Los Angeles Rams at San Francisco 49ers | total -1.6: Engine quarterback value (decisions 0050, 0051): ESPN: Active to Questionable. Matthew Stafford is worth 4.9 points over Cooper Kupp (EPA a dropback +0.105 agai | NO: priced: the news broke 2026-12-05 14:09 MT, more than 6 hours ago, so the market has it; too small for the model to count him out, so a later return adds nothing, decision 0056 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Denver Broncos -3 (Denver Broncos at New York Jets) | -120 | Wagerhouse +3, Pinnacle +3.5 (home spread) |
| Wagerhouse trailing Pinnacle | Las Vegas Raiders -3 (Los Angeles Chargers at Las Vegas Raiders) | -120 | Wagerhouse -3, Pinnacle -3.5 (home spread) |
