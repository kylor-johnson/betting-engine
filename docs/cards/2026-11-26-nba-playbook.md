# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-5-0, -0.83 units at the grade's size (-1.26 staked), closing-line value -3.9% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 221 (-110) | Memphis Grizzlies at Minnesota Timberwolves | +6.2% | 224.7 / 220.5 / 232.4 | CHECK held: The market has a lot of availability news for this game: Memphis centers Zach Edey (ankle, 16:24 MT) and Isaiah Stewart (hip, 16:27 MT) and Minnesota's LaMelo Ball (ankle, 16:14 MT) are questionable on Friday's report, Anthony Edwards is out after knee surgery (Oct 29), and Memphis is without Jerami Grant and Cameron Boozer. Our script works from box scores and cannot see who plays Friday; a low total with this many questionable rotation players is what I would expect the market to post, and I found no source saying it is wrong. | `401909331|total|over` |
| Over 228.5 (-110) | Denver Nuggets at Utah Jazz | +4.2% | 231.5 / 228.5 / 237.1 | CHECK held: Utah is missing Lauri Markkanen (hand fracture, feed Nov 11 11:22 MT) and Jaren Jackson Jr. (MCL, Oct 27); on the Friday report Jusuf Nurkic (foot, 17:08 MT) and Jaxson Hayes (knee, 17:11 MT) are both questionable. Denver has no one on the feed. A thin Utah frontcourt is the kind of thing a market total already prices and our box-score script may not fully see. I found nothing saying the market total is wrong. | `401909334|total|over` |
| New York Knicks -3.5 (-110) | Miami Heat at New York Knicks | +1.7% | -4.8 / -3.8 / -7.8 | under the minimum edge | `401909326|side|home` |
| Over 219 (-110) | Milwaukee Bucks at Detroit Pistons | +1.6% | 220.8 / 219.0 / 224.2 | under the minimum edge | `401909327|total|over` |
| Over 227.5 (-110) | Dallas Mavericks at Phoenix Suns | +1.1% | 229.3 / 227.5 / 232.5 | under the minimum edge | `401909332|total|over` |

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Miami Heat at New York Knicks | New York Knicks -1.5: OG Anunoby (calf) is doubtful for Friday's game against the Heat (official report via ESPN feed, Nov 26 14:57 MT). Starter likely out, sized 1.5 (not measured,  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Milwaukee Bucks at Detroit Pistons | Detroit Pistons -4: Cade Cunningham (knee) and Duncan Robinson (quadriceps) are out for Friday's game against the Bucks (official report via ESPN feed, Nov 26 15:25 and 15:26 MT);  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Philadelphia 76ers at Indiana Pacers | Philadelphia 76ers -3: Jaylen Brown (hamstring) is out for Friday's game against the Pacers (official report via ESPN feed, Nov 26 15:13 MT); Joel Embiid (illness) is questionable on  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Dallas Mavericks at Phoenix Suns | Dallas Mavericks -1.5: Dereck Lively II (foot) is out for Friday's game against the Suns (official report via ESPN feed, Nov 26 16:56 MT). Starting center out, sized 1.5 (not measured | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
