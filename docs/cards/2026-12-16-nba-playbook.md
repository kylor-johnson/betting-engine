# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 23-17-0, +2.09 units at the grade's size (-2.50 staked), closing-line value -1.1% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Boston Celtics team total over 110 (-115) | Washington Wizards at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 113 | Wed 5:00 PM | our handicap Washington Wizards 101.5, Boston Celtics 119.4 (market Washington Wizards 102.4, Boston Celtics 114.5). Blended at the playbook weight, our team total number is 114.6 against Wagerhouse's 110; win chance 66.3% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Orlando Magic -4 (-110) | Cleveland Cavaliers at Orlando Magic | +5.7% | -6.3 / -4.2 / -12.5 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910121|side|home` |
| Over 227 (-110) | Miami Heat at Memphis Grizzlies | +4.9% | 230.2 / 226.9 / 236.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910125|total|over` |
| Boston Celtics -11.5 (-110) | Washington Wizards at Boston Celtics | +2.9% | -13.2 / -11.6 / -17.9 | under the minimum edge | `401910117|side|home` |
| Over 215 (-110) | Phoenix Suns at Detroit Pistons | +1.5% | 216.6 / 214.9 / 219.8 | under the minimum edge | `401910119|total|over` |
| Over 236 (-110) | Utah Jazz at Chicago Bulls | +1.5% | 237.8 / 236.0 / 241.1 | under the minimum edge | `401910124|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Payton Pritchard under 16.5 Points (Pinnacle -107) | Washington Wizards at Boston Celtics | +2.1% | typical outcome 13 against a line of 16.5; chance over: ours 46%, Pinnacle 52%; out: Derrick White; blowout risk (spread 12) (-1% on the projection) | under the minimum edge | `prop|4066354|pts|under|16.5|401910117` |
| Rui Hachimura over 5.5 Rebounds (Pinnacle +128) | Los Angeles Clippers at Charlotte Hornets | +1.0% | typical outcome 6 against a line of 5.5; chance over: ours 45%, Pinnacle 41% | under the minimum edge | `prop|4066648|reb|over|5.5|401910118` |
| Payton Pritchard under 2.5 Threes Made (Pinnacle -104) | Washington Wizards at Boston Celtics | +0.5% | typical outcome 2 against a line of 2.5; chance over: ours 49%, Pinnacle 52%; blowout risk (spread 12) (-4% on the projection) | under the minimum edge | `prop|4066354|fg3m|under|2.5|401910117` |
| Baylor Scheierman over 7.5 Points (Pinnacle -102) | Washington Wizards at Boston Celtics | +0.1% | typical outcome 8 against a line of 7.5; chance over: ours 51%, Pinnacle 47%; out: Derrick White (+4% on the projection) | under the minimum edge | `prop|4593841|pts|over|7.5|401910117` |
| Jalen Duren under 12.5 Points (Pinnacle -102) | Phoenix Suns at Detroit Pistons | -0.0% | typical outcome 11 against a line of 12.5; chance over: ours 50%, Pinnacle 53%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4433621|pts|under|12.5|401910119` |
| John Collins under 5.5 Rebounds (Pinnacle -130) | Phoenix Suns at Detroit Pistons | -0.1% | typical outcome 4 against a line of 5.5; chance over: ours 44%, Pinnacle 47% | under the minimum edge | `prop|3908845|reb|under|5.5|401910119` |
| Brook Lopez over 9.5 Points (Pinnacle -114) | Los Angeles Clippers at Charlotte Hornets | -0.3% | typical outcome 11 against a line of 9.5; chance over: ours 53%, Pinnacle 50% | under the minimum edge | `prop|3448|pts|over|9.5|401910118` |
| Danny Wolf over 1.5 Threes Made (Pinnacle -125) | Dallas Mavericks at Brooklyn Nets | -0.4% | typical outcome 2 against a line of 1.5; chance over: ours 55%, Pinnacle 52% | under the minimum edge | `prop|5107173|fg3m|over|1.5|401910122` |
| Brandon Ingram under 20.5 Points (Pinnacle -105) | Los Angeles Clippers at Charlotte Hornets | -0.4% | typical outcome 18 against a line of 20.5; chance over: ours 49%, Pinnacle 52% | under the minimum edge | `prop|3913176|pts|under|20.5|401910118` |
| Cooper Flagg under 1.5 Threes Made (Pinnacle +126) | Dallas Mavericks at Brooklyn Nets | -0.4% | typical outcome 1 against a line of 1.5; chance over: ours 56%, Pinnacle 59% | under the minimum edge | `prop|5041939|fg3m|under|1.5|401910122` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Toronto Raptors pick (San Antonio Spurs at Toronto Raptors) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Utah Jazz pick (Utah Jazz at Chicago Bulls) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Under 224.5 (Los Angeles Lakers at Minnesota Timberwolves) | -110 | Wagerhouse 224.5, Pinnacle 223.5 |
