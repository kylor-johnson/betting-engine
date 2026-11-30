# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 214 (-110) | Washington Wizards at Charlotte Hornets | +4.8% | 217.3 / 213.6 / 224.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910061|total|over` |
| Over 218.5 (-110) | Denver Nuggets at Detroit Pistons | +4.1% | 221.5 / 218.8 / 226.5 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910062|total|over` |
| Over 225 (-110) | Oklahoma City Thunder at Brooklyn Nets | +1.6% | 226.7 / 225.7 / 228.4 | under the minimum edge | `401910063|total|over` |
| Over 228 (-110) | New Orleans Pelicans at Sacramento Kings | +1.5% | 229.8 / 228.1 / 233.0 | under the minimum edge | `401910067|total|over` |
| Over 218 (-110) | Boston Celtics at Dallas Mavericks | +0.4% | 219.2 / 218.0 / 221.4 | under the minimum edge | `401910065|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Isaiah Hartenstein under 9.5 Points (Pinnacle +106) | Oklahoma City Thunder at Brooklyn Nets | -0.4% | typical outcome 8 against a line of 9.5; chance over: ours 52%, Pinnacle 55% | under the minimum edge | `prop|4222252|pts|under|9.5|401910063` |
| Anthony Davis over 22.5 Points (Pinnacle -115) | Washington Wizards at Charlotte Hornets | -0.5% | typical outcome 25.2 against a line of 22.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|6583|pts|over|22.5|401910061` |
| Alex Sarr over 8.5 Points (Pinnacle -130) | Washington Wizards at Charlotte Hornets | -0.8% | typical outcome 10 against a line of 8.5; chance over: ours 56%, Pinnacle 53% | under the minimum edge | `prop|5160992|pts|over|8.5|401910061` |
| Julius Randle over 19.5 Points (Pinnacle -137) | Oklahoma City Thunder at Brooklyn Nets | -1.0% | typical outcome 21.9 against a line of 19.5; chance over: ours 57%, Pinnacle 54%; out: Moritz Wagner; blowout risk (spread 8.5) (+1% on the projection) | under the minimum edge | `prop|3064514|pts|over|19.5|401910063` |
| Mikel Brown under 13.5 Points (Pinnacle -114) | Oklahoma City Thunder at Brooklyn Nets | -1.6% | typical outcome 12 against a line of 13.5; chance over: ours 48%, Pinnacle 50%; out: Moritz Wagner (+2% on the projection) | under the minimum edge | `prop|5101761|pts|under|13.5|401910063` |
| Day'Ron Sharpe over 9.5 Points (Pinnacle -112) | Oklahoma City Thunder at Brooklyn Nets | -1.7% | typical outcome 10 against a line of 9.5; chance over: ours 51%, Pinnacle 49%; out: Moritz Wagner (+2% on the projection) | under the minimum edge | `prop|4432194|pts|over|9.5|401910063` |
| Ajay Mitchell over 18.5 Points (Pinnacle +108) | Oklahoma City Thunder at Brooklyn Nets | -2.3% | typical outcome 17.9 against a line of 18.5; chance over: ours 46%, Pinnacle 45%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|4900671|pts|over|18.5|401910063` |
| Michael Porter Jr. over 18.5 Points (Pinnacle -111) | Oklahoma City Thunder at Brooklyn Nets | -2.3% | typical outcome 18.9 against a line of 18.5; chance over: ours 50%, Pinnacle 49%; out: Moritz Wagner; blowout risk (spread 8.5) (+1% on the projection) | under the minimum edge | `prop|4278104|pts|over|18.5|401910063` |
| Bilal Coulibaly over 6.5 Points (Pinnacle -111) | Washington Wizards at Charlotte Hornets | -2.3% | typical outcome 7 against a line of 6.5; chance over: ours 50%, Pinnacle 49% | under the minimum edge | `prop|5104155|pts|over|6.5|401910061` |
| Jared McCain over 13.5 Points (Pinnacle -126) | Oklahoma City Thunder at Brooklyn Nets | -2.7% | typical outcome 14 against a line of 13.5; chance over: ours 53%, Pinnacle 53%; blowout risk (spread 8.5) | under the minimum edge | `prop|4683778|pts|over|13.5|401910063` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 225.5 (Oklahoma City Thunder at Brooklyn Nets) | -110 | Wagerhouse 225.5, Pinnacle 224.5 |
