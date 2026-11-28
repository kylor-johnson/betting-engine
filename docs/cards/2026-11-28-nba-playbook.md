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
| Charlotte Hornets team total over 109.5 (-115) | Brooklyn Nets at Charlotte Hornets | +4.7% | 111.8 / 109.3 / 115.6 | CHECK held: Charlotte is without Kon Knueppel (hamstring, re-evaluated in four weeks from Nov 8) and Dennis Schroder (hamstring, out since Nov 24 15:32 MT). Grayson Allen (concussion) is questionable for tonight (feed, Nov 27 15:17 MT), and Ryan Kalkbrenner (hip) is probable. Our box-score script cannot see a perimeter rotation this thin with Allen in doubt; a lower Charlotte number is what the market should post. A web search found no newer Charlotte status and no source saying the market is wrong. | `401910047|team_total|home_over` |
| Chicago Bulls team total over 117.5 (-115) | Indiana Pacers at Chicago Bulls | +2.5% | 119.3 / 116.9 / 123.0 | under the minimum edge | `401910048|team_total|home_over` |
| Philadelphia 76ers team total over 103.5 (-115) | Philadelphia 76ers at Houston Rockets | +1.6% | 104.9 / 103.6 / 107.0 | under the minimum edge | `401910050|team_total|away_over` |
| Milwaukee Bucks +12 (-110) | Oklahoma City Thunder at Milwaukee Bucks | -0.1% | 11.4 / 12.0 / 9.4 | under the minimum edge | `401910049|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Anfernee Simons under 14.5 Points (Pinnacle +112) | Philadelphia 76ers at Houston Rockets | +3.2% | typical outcome 11 against a line of 14.5; chance over: ours 50%, Pinnacle 56%; out: Jaylen Brown, Dean Wade, LeBron James; second night of a back-to-back (+10% on the projection) | under the minimum edge | `prop|4351851|pts|under|14.5|401910050` |
| Anfernee Simons under 2.5 Threes Made (Pinnacle -100) | Philadelphia 76ers at Houston Rockets | +1.7% | typical outcome 2 against a line of 2.5; chance over: ours 48%, Pinnacle 53%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4351851|fg3m|under|2.5|401910050` |
| Tyrese Maxey under 37.5 Pts & Rebs & Asts (Pinnacle -121) | Philadelphia 76ers at Houston Rockets | +1.6% | typical outcome 31.1 against a line of 37.5; chance over: ours 44%, Pinnacle 49%; out: Jaylen Brown, Dean Wade, LeBron James; second night of a back-to-back; blowout risk (spread 12.5) (+5% on the projection) | under the minimum edge | `prop|4431678|pra|under|37.5|401910050` |
| Tyrese Maxey under 27.5 Points (Pinnacle -115) | Philadelphia 76ers at Houston Rockets | +1.2% | typical outcome 23.8 against a line of 27.5; chance over: ours 45%, Pinnacle 50%; out: Jaylen Brown, Dean Wade, LeBron James; second night of a back-to-back; blowout risk (spread 12.5) (+5% on the projection) | under the minimum edge | `prop|4431678|pts|under|27.5|401910050` |
| Pascal Siakam under 34.5 Pts & Rebs & Asts (Pinnacle -121) | Indiana Pacers at Chicago Bulls | +1.1% | typical outcome 29.1 against a line of 34.5; chance over: ours 44%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|3149673|pra|under|34.5|401910048` |
| Kentavious Caldwell-Pope under 7.5 Points (Pinnacle +100) | Philadelphia 76ers at Houston Rockets | +1.0% | typical outcome 6 against a line of 7.5; chance over: ours 49%, Pinnacle 53%; out: Jaylen Brown, Dean Wade, LeBron James; second night of a back-to-back (+10% on the projection) | under the minimum edge | `prop|2581018|pts|under|7.5|401910050` |
| Grayson Allen over 12.5 Points (Pinnacle -104) | Brooklyn Nets at Charlotte Hornets | +0.9% | typical outcome 14.1 against a line of 12.5; chance over: ours 52%, Pinnacle 48%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|3135045|pts|over|12.5|401910047` |
| Jalen Suggs under 11.5 Points (Pinnacle -108) | Orlando Magic at Washington Wizards | +0.9% | typical outcome 9 against a line of 11.5; chance over: ours 47%, Pinnacle 51% | under the minimum edge | `prop|4432165|pts|under|11.5|401910046` |
| Brandon Miller under 3.5 Assists (Pinnacle -132) | Brooklyn Nets at Charlotte Hornets | +0.8% | typical outcome 2 against a line of 3.5; chance over: ours 42%, Pinnacle 47% | under the minimum edge | `prop|4433287|ast|under|3.5|401910047` |
| Coby White under 2.5 Threes Made (Pinnacle -148) | Brooklyn Nets at Charlotte Hornets | +0.8% | typical outcome 1 against a line of 2.5; chance over: ours 40%, Pinnacle 44% | under the minimum edge | `prop|4395651|fg3m|under|2.5|401910047` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Indiana Pacers at Chicago Bulls | Chicago Bulls -1.5: Norman Powell (hamstring) is out for Saturday against the Pacers (feed, Nov 27 18:54 MT). Rotation scorer and starter, sized at the starter range of 1 to 2 poin | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Philadelphia 76ers at Houston Rockets | Philadelphia 76ers -4: Joel Embiid (right foot plantar fasciitis management) and LeBron James (back injury management) were both ruled out for Saturday at Houston (Kris Rhim, ESPN, vi | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 218 (Orlando Magic at Washington Wizards) | -110 | Wagerhouse 218, Pinnacle 219.5 |
