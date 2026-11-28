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
| Charlotte Hornets team total over 109.5 (-115) | Brooklyn Nets at Charlotte Hornets | +3.8% | 111.7 / 109.1 / 115.6 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910047|team_total|home_over` |
| Over 219.5 (-110) | Orlando Magic at Washington Wizards | +2.0% | 221.7 / 219.4 / 225.8 | under the minimum edge | `401910046|total|over` |
| Philadelphia 76ers team total over 103.5 (-115) | Philadelphia 76ers at Houston Rockets | +1.9% | 105.0 / 103.7 / 107.0 | under the minimum edge | `401910050|team_total|away_over` |
| Over 233.5 (-110) | Indiana Pacers at Chicago Bulls | +1.8% | 235.6 / 233.0 / 240.4 | under the minimum edge | `401910048|total|over` |
| Over 228.5 (-110) | Oklahoma City Thunder at Milwaukee Bucks | -1.5% | 228.8 / 228.6 / 229.2 | under the minimum edge | `401910049|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Anfernee Simons under 2.5 Threes Made (Pinnacle +104) | Philadelphia 76ers at Houston Rockets | +2.1% | typical outcome 2 against a line of 2.5; chance over: ours 49%, Pinnacle 54%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4351851|fg3m|under|2.5|401910050` |
| Anfernee Simons under 14.5 Points (Pinnacle -107) | Philadelphia 76ers at Houston Rockets | +1.9% | typical outcome 11 against a line of 14.5; chance over: ours 46%, Pinnacle 52%; out: Dean Wade, LeBron James, Jaylen Brown; second night of a back-to-back (+10% on the projection) | under the minimum edge | `prop|4351851|pts|under|14.5|401910050` |
| Pascal Siakam under 34.5 Pts & Rebs & Asts (Pinnacle -114) | Indiana Pacers at Chicago Bulls | +1.9% | typical outcome 29 against a line of 34.5; chance over: ours 45%, Pinnacle 50%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|3149673|pra|under|34.5|401910048` |
| Tyrese Maxey under 37.5 Pts & Rebs & Asts (Pinnacle -118) | Philadelphia 76ers at Houston Rockets | +1.7% | typical outcome 31.8 against a line of 37.5; chance over: ours 44%, Pinnacle 49%; out: Dean Wade, LeBron James, Jaylen Brown; second night of a back-to-back; blowout risk (spread 12.5) (+5% on the projection) | under the minimum edge | `prop|4431678|pra|under|37.5|401910050` |
| Tyrese Maxey under 27.5 Points (Pinnacle -115) | Philadelphia 76ers at Houston Rockets | +1.3% | typical outcome 23.8 against a line of 27.5; chance over: ours 45%, Pinnacle 50%; out: Dean Wade, LeBron James, Jaylen Brown; second night of a back-to-back; blowout risk (spread 12.5) (+5% on the projection) | under the minimum edge | `prop|4431678|pts|under|27.5|401910050` |
| Kentavious Caldwell-Pope under 7.5 Points (Pinnacle +100) | Philadelphia 76ers at Houston Rockets | +1.2% | typical outcome 6 against a line of 7.5; chance over: ours 49%, Pinnacle 53%; out: Dean Wade, LeBron James, Jaylen Brown; second night of a back-to-back (+10% on the projection) | under the minimum edge | `prop|2581018|pts|under|7.5|401910050` |
| VJ Edgecombe under 17.5 Points (Pinnacle -132) | Philadelphia 76ers at Houston Rockets | +1.1% | typical outcome 13 against a line of 17.5; chance over: ours 42%, Pinnacle 47%; out: Dean Wade, LeBron James, Jaylen Brown; second night of a back-to-back; blowout risk (spread 12.5) (+5% on the projection) | under the minimum edge | `prop|5124612|pts|under|17.5|401910050` |
| Jalen Suggs under 11.5 Points (Pinnacle -108) | Orlando Magic at Washington Wizards | +1.0% | typical outcome 9 against a line of 11.5; chance over: ours 47%, Pinnacle 51% | under the minimum edge | `prop|4432165|pts|under|11.5|401910046` |
| Grayson Allen over 12.5 Points (Pinnacle -104) | Brooklyn Nets at Charlotte Hornets | +0.9% | typical outcome 14.1 against a line of 12.5; chance over: ours 52%, Pinnacle 48%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|3135045|pts|over|12.5|401910047` |
| Coby White under 2.5 Threes Made (Pinnacle -148) | Brooklyn Nets at Charlotte Hornets | +0.7% | typical outcome 1 against a line of 2.5; chance over: ours 40%, Pinnacle 44% | under the minimum edge | `prop|4395651|fg3m|under|2.5|401910047` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
