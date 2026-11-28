# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-7-0, -1.39 units at the grade's size (-1.82 staked), closing-line value -4.0% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Chicago Bulls team total over 115 (-115) | Indiana Pacers at Chicago Bulls | +9.4% | 118.5 / 115.5 / 123.0 | CHECK held: Chicago is without Norman Powell (hamstring, out; feed Nov 27 18:54 MT) and Josh Giddey is questionable with right ankle soreness (Joel Lorenzi, The Athletic, feed Nov 28 11:23 MT). Our script counts both as playing; the market's Chicago total is pricing one starter out and another in doubt. Indiana's outs (Haliburton, Quenton Jackson; McConnell questionable) help Chicago only a little. Nothing says the market is wrong. | `401910048|team_total|home_over` |
| Over 222.5 (-110) | Oklahoma City Thunder at Milwaukee Bucks | +3.4% | 225.2 / 223.1 / 229.2 | CHECK held: Milwaukee ruled out Kyle Kuzma, Tyler Herro, Jaime Jaquez Jr. and Kasparas Jakucionis (feed, Nov 28 12:36 to 12:45 MT), and OKC is without Jalen Williams, Holmgren, Mara and Topic. The total has fallen from its opener since this news. Our pace-and-efficiency script does not see who is out, which explains the gap. I found nothing saying the market has this wrong. | `401910049|total|over` |
| Charlotte Hornets team total over 110 (-115) | Brooklyn Nets at Charlotte Hornets | +3.1% | 111.8 / 109.3 / 115.6 | CHECK held: Re-checked at 15:00 MT. Grayson Allen (concussion) was upgraded to probable for tonight (feed, Nov 28 11:08 MT) and Brooklyn ruled out Moritz Wagner (knee; Erik Slater, ClutchPoints, feed Nov 28 11:05 MT). Both broke four hours before this read, so the current Charlotte team total already has them. Knueppel and Schroder remain out. Our box-score script does not see the thin Charlotte backcourt; I found no source saying the market has this wrong. | `401910047|team_total|home_over` |
| Over 220 (-110) | Philadelphia 76ers at Houston Rockets | +0.8% | 221.5 / 220.1 / 224.2 | under the minimum edge | `401910050|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Anfernee Simons under 2.5 Threes Made (Pinnacle +114) | Philadelphia 76ers at Houston Rockets | +3.0% | typical outcome 2 against a line of 2.5; chance over: ours 50%, Pinnacle 56%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4351851|fg3m|under|2.5|401910050` |
| Anfernee Simons under 16.5 Points (Pinnacle -115) | Philadelphia 76ers at Houston Rockets | +2.9% | typical outcome 12 against a line of 16.5; chance over: ours 44%, Pinnacle 50%; out: Joel Embiid, Jaylen Brown, Dean Wade, LeBron James; second night of a back-to-back (+19% on the projection) | under the minimum edge | `prop|4351851|pts|under|16.5|401910050` |
| Jabari Walker under 6.5 Rebounds (Pinnacle -115) | Philadelphia 76ers at Houston Rockets | +2.7% | typical outcome 5 against a line of 6.5; chance over: ours 44%, Pinnacle 50% | under the minimum edge | `prop|4432446|reb|under|6.5|401910050` |
| Ryan Rollins under 16.5 Points (Pinnacle -124) | Oklahoma City Thunder at Milwaukee Bucks | +2.7% | typical outcome 11 against a line of 16.5; chance over: ours 42%, Pinnacle 48%; out: Kasparas Jakucionis, Tyler Herro, Kyle Kuzma, Jaime Jaquez Jr.; second night of a back-to-back (+16% on the projection) | under the minimum edge | `prop|4591725|pts|under|16.5|401910049` |
| Ryan Rollins under 27.5 Pts & Rebs & Asts (Pinnacle -134) | Oklahoma City Thunder at Milwaukee Bucks | +2.6% | typical outcome 20.9 against a line of 27.5; chance over: ours 40%, Pinnacle 46%; out: Kasparas Jakucionis, Tyler Herro, Kyle Kuzma, Jaime Jaquez Jr.; second night of a back-to-back (+16% on the projection) | under the minimum edge | `prop|4591725|pra|under|27.5|401910049` |
| Naz Reid over 8.5 Rebounds (Pinnacle +160) | Brooklyn Nets at Charlotte Hornets | +2.5% | typical outcome 9 against a line of 8.5; chance over: ours 41%, Pinnacle 36% | under the minimum edge | `prop|4396971|reb|over|8.5|401910047` |
| Kel'el Ware under 14.5 Points (Pinnacle -149) | Oklahoma City Thunder at Milwaukee Bucks | +1.2% | typical outcome 10 against a line of 14.5; chance over: ours 39%, Pinnacle 44%; out: Kasparas Jakucionis, Tyler Herro, Kyle Kuzma, Jaime Jaquez Jr.; second night of a back-to-back (+16% on the projection) | under the minimum edge | `prop|5105623|pts|under|14.5|401910049` |
| Ivica Zubac under 13.5 Points (Pinnacle -106) | Indiana Pacers at Chicago Bulls | +1.1% | typical outcome 10 against a line of 13.5; chance over: ours 47%, Pinnacle 52%; out: Quenton Jackson; second night of a back-to-back | under the minimum edge | `prop|4017837|pts|under|13.5|401910048` |
| Josh Giddey under 12.5 Points (Pinnacle +100) | Indiana Pacers at Chicago Bulls | +1.0% | typical outcome 11 against a line of 12.5; chance over: ours 49%, Pinnacle 53%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4871145|pts|under|12.5|401910048` |
| Ryan Rollins under 1.5 Threes Made (Pinnacle +118) | Oklahoma City Thunder at Milwaukee Bucks | +1.0% | typical outcome 1 against a line of 1.5; chance over: ours 53%, Pinnacle 57%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4591725|fg3m|under|1.5|401910049` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Oklahoma City Thunder at Milwaukee Bucks | Milwaukee Bucks -4: Kyle Kuzma (left foot soreness), Tyler Herro (foot), Jaime Jaquez Jr. (right ankle impingement) and Kasparas Jakucionis (ankle) were all ruled out for Saturday  | yes: partly priced: Pinnacle moved +1.5 of the +4 expected, -2.5 points still applied |
| Indiana Pacers at Chicago Bulls | Chicago Bulls -1.5: Norman Powell (hamstring) is out for Saturday against the Pacers (feed, Nov 27 18:54 MT). Rotation scorer and starter, sized at the starter range of 1 to 2 poin | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Philadelphia 76ers at Houston Rockets | Philadelphia 76ers -4: Joel Embiid (right foot plantar fasciitis management) and LeBron James (back injury management) were both ruled out for Saturday at Houston (Kris Rhim, ESPN, vi | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 226 (Oklahoma City Thunder at Milwaukee Bucks) | -110 | Wagerhouse 226, Pinnacle 227 |
