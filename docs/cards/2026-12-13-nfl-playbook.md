# NFL playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NFL game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.15). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $50; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-14-1, +1.08 units at the grade's size (+0.36 staked), closing-line value +0.5% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nfl-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 37.5 (-110) | Pittsburgh Steelers at Jacksonville Jaguars | +5.0% | 40.2 / 37.4 / 45.2 | CHECK held: Rechecked at 18:45 MT. Neither quarterback is on either final report: Rudolph starts for Pittsburgh and Lawrence has no designation (Steelers.com Week 14 report, Dec 12 2:35 PM; ESPN feed, nothing newer for either). The market knows something the model does not. Rain is off in the model, but the sheet's Open-Meteo forecast has 3 mm of rain at kickoff, and Steelers.com's "Four-Down Territory: Let it rain" says Pittsburgh "could be in for another wet one". The total opened 40.5 at DraftKings and is 37.5 now. Pittsburgh's offense is also #29 in points per drive over its last four games. Nothing says 37.5 is wrong; hold. | `401873123|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Michael Pittman Jr. over 1.5 Receptions (Pinnacle +111) | Pittsburgh Steelers at Jacksonville Jaguars | +0.9% | typical outcome 3 against a line of 1.5; chance over: ours 48%, Pinnacle 44% | under the minimum edge | `prop|00-0036252|receptions|over|1.5|401873123` |
| Michael Pittman Jr. over 12.5 Receiving Yards (Pinnacle -114) | Pittsburgh Steelers at Jacksonville Jaguars | -0.6% | typical outcome 20.2 against a line of 12.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0036252|receiving_yards|over|12.5|401873123` |
| Rico Dowdle under 30.5 Rushing Yards (Pinnacle -115) | Pittsburgh Steelers at Jacksonville Jaguars | -0.7% | typical outcome 19.1 against a line of 30.5; chance over: ours 47%, Pinnacle 50%; out: Rico Dowdle (Questionable, DNP; 58% of such players sit); role down (21% share last two games vs 31%); listed Questionable (-18% on the projection) | under the minimum edge | `prop|00-0036139|rushing_yards|under|30.5|401873123` |
| DK Metcalf over 0.5 Touchdowns (Pinnacle +330) | Pittsburgh Steelers at Jacksonville Jaguars | -1.0% | typical outcome 0 against a line of 0.5; chance over: ours 22%, Pinnacle 22% | under the minimum edge | `prop|00-0035640|tds|over|0.5|401873123` |
| Germie Bernard over 2.5 Receptions (Pinnacle +104) | Pittsburgh Steelers at Jacksonville Jaguars | -1.1% | typical outcome 3 against a line of 2.5; chance over: ours 48%, Pinnacle 46% | under the minimum edge | `prop|00-0041489|receptions|over|2.5|401873123` |
| Darnell Washington over 12.5 Receiving Yards (Pinnacle -116) | Pittsburgh Steelers at Jacksonville Jaguars | -1.1% | typical outcome 20 against a line of 12.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|00-0038558|receiving_yards|over|12.5|401873123` |
| Darnell Washington over 1.5 Receptions (Pinnacle +112) | Pittsburgh Steelers at Jacksonville Jaguars | -1.1% | typical outcome 2 against a line of 1.5; chance over: ours 46%, Pinnacle 44% | under the minimum edge | `prop|00-0038558|receptions|over|1.5|401873123` |
| Josh Cameron under 3.5 Receptions (Pinnacle -188) | Pittsburgh Steelers at Jacksonville Jaguars | -1.4% | typical outcome 2 against a line of 3.5; chance over: ours 36%, Pinnacle 39% | under the minimum edge | `prop|00-0041100|receptions|under|3.5|401873123` |
| Chris Boswell over 1.5 Field Goals (Pinnacle +105) | Pittsburgh Steelers at Jacksonville Jaguars | -1.4% | typical outcome 2 against a line of 1.5; chance over: ours 47%, Pinnacle 46% | under the minimum edge | `prop|00-0031136|fg_made|over|1.5|401873123` |
| Cam Little under 1.5 Field Goals (Pinnacle +134) | Pittsburgh Steelers at Jacksonville Jaguars | -1.5% | typical outcome 2 against a line of 1.5; chance over: ours 59%, Pinnacle 60% | under the minimum edge | `prop|00-0039409|fg_made|under|1.5|401873123` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 41.5 (Pittsburgh Steelers at Jacksonville Jaguars) | -110 | Wagerhouse 41.5, Pinnacle 40.5 |
| NFL derivatives (halves, team totals) | 1st Half Over 20.5 (Pittsburgh Steelers at Jacksonville Jaguars) | +133 | 1st Half total: ours 19.8 against Pinnacle 20.5 (+133), +4.0% |
