# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 10-8-0, +0.76 units at the grade's size (+0.36 staked), closing-line value +1.1% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 40 (-110) | Houston Texans at Pittsburgh Steelers | B | tracked, not sent | Over 40 | Sun 6:20 PM | our handicap Houston Texans 21.2, Pittsburgh Steelers 21.7 (market Houston Texans 21.5, Pittsburgh Steelers 18.9). Blended at the playbook weight, our total number is 41.3 against Wagerhouse's 40; win chance 55.4% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Dallas Cowboys +7 (-110) | Dallas Cowboys at Seattle Seahawks | +4.5% | -5.9 / -6.8 / -3.3 | CHECK held: The ESPN feed has no quarterback news for Dallas, and Sam Darnold remains Seattle's starter (Curtis Crabtree, Fox 13, ESPN feed Nov 30 16:11 MT), with Drew Lock on injured reserve. The line has barely moved (DraftKings opened Seattle -6.5, Pinnacle -7 now). A web search turned up no dated report for this game that I could trust. I found nothing the market has wrong, so hold. | `401873108|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Roman Wilson over 4.5 Receiving Yards (Pinnacle -101) | Houston Texans at Pittsburgh Steelers | +3.4% | typical outcome 24.3 against a line of 4.5; chance over: ours 54%, Pinnacle 48% | under the minimum edge | `prop|00-0039739|receiving_yards|over|4.5|401873107` |
| Emanuel Wilson over 19.5 Rushing Yards (Pinnacle -112) | Dallas Cowboys at Seattle Seahawks | +3.1% | typical outcome 56.7 against a line of 19.5; chance over: ours 56%, Pinnacle 50%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|19.5|401873108` |
| C.J. Stroud over 1.5 Touchdown Passes (Pinnacle +209) | Houston Texans at Pittsburgh Steelers | +2.2% | typical outcome 2 against a line of 1.5; chance over: ours 35%, Pinnacle 31% | under the minimum edge | `prop|00-0039163|passing_tds|over|1.5|401873107` |
| Woody Marks over 8.5 Rush Attempts (Pinnacle +112) | Houston Texans at Pittsburgh Steelers | +2.0% | typical outcome 11 against a line of 8.5; chance over: ours 49%, Pinnacle 45%; role down (38% share last two games vs 48%) (-5% on the projection) | under the minimum edge | `prop|00-0040583|carries|over|8.5|401873107` |
| Zach Charbonnet under 0.5 Touchdowns (Pinnacle +148) | Dallas Cowboys at Seattle Seahawks | +1.8% | typical outcome 0 against a line of 0.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0039165|tds|under|0.5|401873108` |
| Tory Horton over 3.5 Receiving Yards (Pinnacle -112) | Dallas Cowboys at Seattle Seahawks | +1.6% | typical outcome 14.9 against a line of 3.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|00-0040648|receiving_yards|over|3.5|401873108` |
| Roman Wilson over 0.5 Receptions (Pinnacle -129) | Houston Texans at Pittsburgh Steelers | +1.3% | typical outcome 2 against a line of 0.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|00-0039739|receptions|over|0.5|401873107` |
| Zach Charbonnet under 19.5 Rush Attempts (Pinnacle -120) | Dallas Cowboys at Seattle Seahawks | +1.3% | typical outcome 15 against a line of 19.5; chance over: ours 44%, Pinnacle 48%; out: Jadarian Price; role up (59% share last two games vs 43%) (+15% on the projection) | under the minimum edge | `prop|00-0039165|carries|under|19.5|401873108` |
| Jaylen Warren under 16.5 Rush Attempts (Pinnacle -104) | Houston Texans at Pittsburgh Steelers | +1.0% | typical outcome 14 against a line of 16.5; chance over: ours 48%, Pinnacle 51% | under the minimum edge | `prop|00-0037228|carries|under|16.5|401873107` |
| DK Metcalf over 0.5 Touchdowns (Pinnacle +386) | Houston Texans at Pittsburgh Steelers | +0.7% | typical outcome 0 against a line of 0.5; chance over: ours 21%, Pinnacle 19% | under the minimum edge | `prop|00-0035640|tds|over|0.5|401873107` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 40 (Houston Texans at Pittsburgh Steelers) | -110 | Wagerhouse 40, Pinnacle 41 |
| Early-week NFL against public ratings | Pittsburgh Steelers +2.5 (Houston Texans at Pittsburgh Steelers) | -110 | ratings home margin +1.1, Wagerhouse home spread +2.5 |
| NFL derivatives (halves, team totals) | Pittsburgh Steelers team total over 19.5 (Houston Texans at Pittsburgh Steelers) | +126 | Game home team total: ours 19.2 against Pinnacle 19.5 (+126), +4.2% |
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
