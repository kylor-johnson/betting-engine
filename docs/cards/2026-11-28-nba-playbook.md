# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-7-0, -1.39 units at the grade's size (-1.82 staked), closing-line value -4.0% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Washington Wizards team total over 107.5 (-115) | Orlando Magic at Washington Wizards | B | $12.5 | Washington Wizards team total over 107.5 | Sat 3:00 PM | our handicap Orlando Magic 114.2, Washington Wizards 111.7 (market Orlando Magic 111.7, Washington Wizards 107.8). Blended at the playbook weight, our team total number is 109.5 against Wagerhouse's 107.5; win chance 56.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Charlotte Hornets -6 (-110) | Brooklyn Nets at Charlotte Hornets | +3.4% | -7.7 / -6.4 / -11.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910047|side|home` |
| Washington Wizards team total over 107.5 (-115) | Orlando Magic at Washington Wizards | +3.0% | 109.5 / 108.0 / 111.7 | under the minimum edge | `401910046|team_total|home_over` |
| Over 234 (-110) | Indiana Pacers at Chicago Bulls | +1.9% | 236.0 / 233.6 / 240.4 | under the minimum edge | `401910048|total|over` |
| Philadelphia 76ers +13 (-110) | Philadelphia 76ers at Houston Rockets | +1.1% | -12.0 / -12.6 / -10.2 | under the minimum edge | `401910050|side|away` |
| Over 228.5 (-110) | Oklahoma City Thunder at Milwaukee Bucks | -1.5% | 228.8 / 228.6 / 229.2 | under the minimum edge | `401910049|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Jalen Suggs under 11.5 Points (Pinnacle -108) | Orlando Magic at Washington Wizards | +1.0% | typical outcome 9 against a line of 11.5; chance over: ours 47%, Pinnacle 51% | under the minimum edge | `prop|4432165|pts|under|11.5|401910046` |
| Josh Giddey under 12.5 Points (Pinnacle +100) | Indiana Pacers at Chicago Bulls | +0.6% | typical outcome 11 against a line of 12.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4871145|pts|under|12.5|401910048` |
| Kyshawn George over 15.5 Points (Pinnacle -122) | Orlando Magic at Washington Wizards | +0.3% | typical outcome 18 against a line of 15.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|5174563|pts|over|15.5|401910046` |
| Jared McCain under 2.5 Threes Made (Pinnacle -106) | Oklahoma City Thunder at Milwaukee Bucks | -0.3% | typical outcome 2 against a line of 2.5; chance over: ours 49%, Pinnacle 52%; blowout risk (spread 11.5) (-4% on the projection) | under the minimum edge | `prop|4683778|fg3m|under|2.5|401910049` |
| Ajay Mitchell under 17.5 Points (Pinnacle +102) | Oklahoma City Thunder at Milwaukee Bucks | -0.3% | typical outcome 15.9 against a line of 17.5; chance over: ours 51%, Pinnacle 54%; blowout risk (spread 11.5) (-4% on the projection) | under the minimum edge | `prop|4900671|pts|under|17.5|401910049` |
| Kenrich Williams over 1.5 Threes Made (Pinnacle +120) | Oklahoma City Thunder at Milwaukee Bucks | -0.4% | typical outcome 2 against a line of 1.5; chance over: ours 45%, Pinnacle 43% | under the minimum edge | `prop|3133626|fg3m|over|1.5|401910049` |
| Jalen Smith under 7.5 Rebounds (Pinnacle +111) | Indiana Pacers at Chicago Bulls | -0.5% | typical outcome 7 against a line of 7.5; chance over: ours 53%, Pinnacle 56% | under the minimum edge | `prop|4397189|reb|under|7.5|401910048` |
| Myles Turner under 8.5 Points (Pinnacle +100) | Oklahoma City Thunder at Milwaukee Bucks | -0.5% | typical outcome 7 against a line of 8.5; chance over: ours 50%, Pinnacle 53%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|3133628|pts|under|8.5|401910049` |
| Jalen Suggs under 1.5 Threes Made (Pinnacle +108) | Orlando Magic at Washington Wizards | -0.7% | typical outcome 1 against a line of 1.5; chance over: ours 53%, Pinnacle 55% | under the minimum edge | `prop|4432165|fg3m|under|1.5|401910046` |
| Myles Turner over 5.5 Rebounds (Pinnacle -140) | Oklahoma City Thunder at Milwaukee Bucks | -1.0% | typical outcome 7 against a line of 5.5; chance over: ours 57%, Pinnacle 55% | under the minimum edge | `prop|3133628|reb|over|5.5|401910049` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
