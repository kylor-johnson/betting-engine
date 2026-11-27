# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-5-0, -0.83 units at the grade's size (-1.26 staked), closing-line value -3.9% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 220 (-110) | Memphis Grizzlies at Minnesota Timberwolves | +7.5% | 224.3 / 220.0 / 232.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401909331|total|over` |
| Over 228.5 (-110) | Denver Nuggets at Utah Jazz | +4.2% | 231.5 / 228.5 / 237.1 | CHECK held: Utah is missing Lauri Markkanen (hand fracture, feed Nov 11 11:22 MT), Jaren Jackson Jr. (MCL, Oct 27) and Jusuf Nurkic (foot, Nov 20), and Jaxson Hayes was ruled out of Monday's game (Nov 23). Denver has no one on the feed. A thin Utah frontcourt is the kind of thing a market total already prices and our script, built from box scores, may not fully see. A web search turned up no Friday injury report for this game and nothing saying the market total is wrong, so I found nothing the market has missed. | `401909334|total|over` |
| Over 219 (-110) | Milwaukee Bucks at Detroit Pistons | +1.6% | 220.8 / 219.0 / 224.2 | under the minimum edge | `401909327|total|over` |
| New York Knicks -3.5 (-110) | Miami Heat at New York Knicks | +1.4% | -4.6 / -3.5 / -7.8 | under the minimum edge | `401909326|side|home` |
| Over 219.5 (-110) | Brooklyn Nets at Toronto Raptors | +1.2% | 221.1 / 219.5 / 224.1 | under the minimum edge | `401909329|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Milwaukee Bucks at Detroit Pistons | Detroit Pistons -4: Cade Cunningham (knee) and Duncan Robinson (quadriceps) are out for Friday's game against the Bucks (official report via ESPN feed, Nov 26 15:25 and 15:26 MT);  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Philadelphia 76ers at Indiana Pacers | Philadelphia 76ers -3: Jaylen Brown (hamstring) is out for Friday's game against the Pacers (official report via ESPN feed, Nov 26 15:13 MT); Joel Embiid (illness) is questionable on  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
