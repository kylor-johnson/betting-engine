# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-10-0, +0.69 units at the grade's size (+0.36 staked), closing-line value +0.7% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Dallas Cowboys +7 (-120) | Dallas Cowboys at Seattle Seahawks | +2.8% | -5.8 / -6.7 / -3.3 | under the minimum edge | `401873108|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Emanuel Wilson over 19.5 Rushing Yards (Pinnacle -112) | Dallas Cowboys at Seattle Seahawks | +3.1% | typical outcome 56.7 against a line of 19.5; chance over: ours 56%, Pinnacle 50%; out: Jadarian Price; role up (56% share last two games vs 46%) (+12% on the projection) | under the minimum edge | `prop|00-0038797|rushing_yards|over|19.5|401873108` |
| Zach Charbonnet under 0.5 Touchdowns (Pinnacle +148) | Dallas Cowboys at Seattle Seahawks | +1.8% | typical outcome 0 against a line of 0.5; chance over: ours 58%, Pinnacle 62% | under the minimum edge | `prop|00-0039165|tds|under|0.5|401873108` |
| Tory Horton over 3.5 Receiving Yards (Pinnacle -115) | Dallas Cowboys at Seattle Seahawks | +1.6% | typical outcome 15 against a line of 3.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|00-0040648|receiving_yards|over|3.5|401873108` |
| Zach Charbonnet under 19.5 Rush Attempts (Pinnacle -120) | Dallas Cowboys at Seattle Seahawks | +1.3% | typical outcome 15 against a line of 19.5; chance over: ours 44%, Pinnacle 48%; out: Jadarian Price; role up (59% share last two games vs 43%) (+15% on the projection) | under the minimum edge | `prop|00-0039165|carries|under|19.5|401873108` |
| Jason Myers under 1.5 Field Goals (Pinnacle +142) | Dallas Cowboys at Seattle Seahawks | +0.6% | typical outcome 1 against a line of 1.5; chance over: ours 58%, Pinnacle 61% | under the minimum edge | `prop|00-0031492|fg_made|under|1.5|401873108` |
| Jaxon Smith-Njigba under 7.5 Receptions (Pinnacle +101) | Dallas Cowboys at Seattle Seahawks | +0.0% | typical outcome 7 against a line of 7.5; chance over: ours 50%, Pinnacle 53% | under the minimum edge | `prop|00-0038543|receptions|under|7.5|401873108` |
| AJ Barner under 2.5 Receptions (Pinnacle +137) | Dallas Cowboys at Seattle Seahawks | -0.1% | typical outcome 2 against a line of 2.5; chance over: ours 58%, Pinnacle 60% | under the minimum edge | `prop|00-0039793|receptions|under|2.5|401873108` |
| Ryan Flournoy over 2.5 Receptions (Pinnacle -102) | Dallas Cowboys at Seattle Seahawks | -0.2% | typical outcome 3 against a line of 2.5; chance over: ours 50%, Pinnacle 48% | under the minimum edge | `prop|00-0039410|receptions|over|2.5|401873108` |
| Sam Darnold over 30.5 Pass Attempts (Pinnacle +129) | Dallas Cowboys at Seattle Seahawks | -0.4% | typical outcome 31 against a line of 30.5; chance over: ours 43%, Pinnacle 41% | under the minimum edge | `prop|00-0034869|attempts|over|30.5|401873108` |
| Jaxon Smith-Njigba under 0.5 Touchdowns (Pinnacle +146) | Dallas Cowboys at Seattle Seahawks | -0.7% | typical outcome 1 against a line of 0.5; chance over: ours 60%, Pinnacle 62% | under the minimum edge | `prop|00-0038543|tds|under|0.5|401873108` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Dallas Cowboys +7 (Dallas Cowboys at Seattle Seahawks) | -110 | Wagerhouse -7, Pinnacle -6.5 (home spread) |
