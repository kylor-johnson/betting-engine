# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-11-0, -2.07 units at the grade's size (-2.50 staked), closing-line value -2.9% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 222 (-110) | New York Knicks at Chicago Bulls | B | paper | Over 222.5 | Tue 6:00 PM | our handicap New York Knicks 117.5, Chicago Bulls 110.9 (market New York Knicks 115.4, Chicago Bulls 107.1). Blended at the playbook weight, our total number is 224.6 against Wagerhouse's 222; win chance 56.1% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Utah Jazz at Golden St Warriors | +6.5% | 219.7 / 215.3 / 227.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910075|total|over` |
| Over 215.5 (-110) | Minnesota Timberwolves at Portland Trail Blazers | +5.4% | 219.0 / 215.7 / 225.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910074|total|over` |
| Over 222.5 (-110) | New York Knicks at Chicago Bulls | +2.6% | 224.7 / 222.7 / 228.4 | under the minimum edge | `401910071|total|over` |
| Under 237.5 (-110) | Indiana Pacers at Cleveland Cavaliers | +1.8% | 235.6 / 237.7 / 231.8 | under the minimum edge | `401910068|total|under` |
| Over 215 (-110) | Toronto Raptors at Houston Rockets | +1.8% | 216.9 / 215.2 / 220.1 | under the minimum edge | `401910072|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Tyrese Haliburton over 14.5 Points (Pinnacle +102) | Indiana Pacers at Cleveland Cavaliers | +5.7% | typical outcome 20.9 against a line of 14.5; chance over: ours 55%, Pinnacle 46% | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4396993|pts|over|14.5|401910068` |
| Tyrese Haliburton over 2.5 Rebounds (Pinnacle -116) | Indiana Pacers at Cleveland Cavaliers | +3.7% | typical outcome 4 against a line of 2.5; chance over: ours 57%, Pinnacle 50% | under the minimum edge | `prop|4396993|reb|over|2.5|401910068` |
| Amen Thompson under 4.5 Assists (Pinnacle -122) | Toronto Raptors at Houston Rockets | +3.1% | typical outcome 3 against a line of 4.5; chance over: ours 42%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4684740|ast|under|4.5|401910072` |
| Reed Sheppard under 11.5 Points (Pinnacle -122) | Toronto Raptors at Houston Rockets | +2.9% | typical outcome 7 against a line of 11.5; chance over: ours 42%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4711272|pts|under|11.5|401910072` |
| Tyrese Haliburton over 6.5 Assists (Pinnacle -132) | Indiana Pacers at Cleveland Cavaliers | +2.5% | typical outcome 8 against a line of 6.5; chance over: ours 59%, Pinnacle 53% | under the minimum edge | `prop|4396993|ast|over|6.5|401910068` |
| Jaylon Tyson under 10.5 Points (Pinnacle -118) | Indiana Pacers at Cleveland Cavaliers | +1.9% | typical outcome 7 against a line of 10.5; chance over: ours 44%, Pinnacle 49% | under the minimum edge | `prop|4683747|pts|under|10.5|401910068` |
| Andrew Nembhard over 6.5 Assists (Pinnacle +116) | Indiana Pacers at Cleveland Cavaliers | +1.8% | typical outcome 7 against a line of 6.5; chance over: ours 48%, Pinnacle 43% | under the minimum edge | `prop|4395712|ast|over|6.5|401910068` |
| Joel Embiid under 24.5 Points (Pinnacle -121) | Memphis Grizzlies at Philadelphia 76ers | +1.5% | typical outcome 20.1 against a line of 24.5; chance over: ours 44%, Pinnacle 49%; out: Dean Wade, Jaylen Brown (+7% on the projection) | under the minimum edge | `prop|3059318|pts|under|24.5|401910069` |
| VJ Edgecombe over 4.5 Assists (Pinnacle +122) | Memphis Grizzlies at Philadelphia 76ers | +1.2% | typical outcome 5 against a line of 4.5; chance over: ours 46%, Pinnacle 42%; out: Dean Wade, Jaylen Brown (+6% on the projection) | under the minimum edge | `prop|5124612|ast|over|4.5|401910069` |
| Tari Eason under 5.5 Rebounds (Pinnacle +104) | Toronto Raptors at Houston Rockets | +1.2% | typical outcome 4 against a line of 5.5; chance over: ours 50%, Pinnacle 54% | under the minimum edge | `prop|4433192|reb|under|5.5|401910072` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 237.5 (Indiana Pacers at Cleveland Cavaliers) | -110 | Wagerhouse 237.5, Pinnacle 236.5 |
