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
| Over 216.5 (-110) | Utah Jazz at Golden St Warriors | +5.8% | 220.2 / 216.1 / 227.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910075|total|over` |
| Over 215.5 (-110) | Minnesota Timberwolves at Portland Trail Blazers | +5.1% | 218.7 / 215.3 / 225.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910074|total|over` |
| Over 222 (-110) | Los Angeles Clippers at Phoenix Suns | +2.2% | 224.1 / 222.4 / 227.2 | under the minimum edge | `401910073|total|over` |
| Under 237.5 (-110) | Indiana Pacers at Cleveland Cavaliers | +2.0% | 235.6 / 237.6 / 231.8 | under the minimum edge | `401910068|total|under` |
| Memphis Grizzlies +5.5 (-110) | Memphis Grizzlies at Philadelphia 76ers | +1.2% | -4.3 / -5.4 / -1.1 | under the minimum edge | `401910069|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| VJ Edgecombe over 4.5 Assists (Pinnacle +122) | Memphis Grizzlies at Philadelphia 76ers | +1.6% | typical outcome 5 against a line of 4.5; chance over: ours 47%, Pinnacle 42%; out: Jaylen Brown, Dean Wade (+6% on the projection) | under the minimum edge | `prop|5124612|ast|over|4.5|401910069` |
| Brook Lopez over 11.5 Points (Pinnacle -115) | Los Angeles Clippers at Phoenix Suns | +1.2% | typical outcome 14 against a line of 11.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|3448|pts|over|11.5|401910073` |
| Joel Embiid under 24.5 Points (Pinnacle -121) | Memphis Grizzlies at Philadelphia 76ers | +1.0% | typical outcome 20.9 against a line of 24.5; chance over: ours 44%, Pinnacle 49%; out: Jaylen Brown, Dean Wade (+7% on the projection) | under the minimum edge | `prop|3059318|pts|under|24.5|401910069` |
| Tre Jones over 9.5 Points (Pinnacle -123) | New York Knicks at Chicago Bulls | +0.9% | typical outcome 12.1 against a line of 9.5; chance over: ours 56%, Pinnacle 52% | under the minimum edge | `prop|4395626|pts|over|9.5|401910071` |
| Brandon Ingram under 18.5 Points (Pinnacle -120) | Los Angeles Clippers at Phoenix Suns | +0.8% | typical outcome 14.9 against a line of 18.5; chance over: ours 45%, Pinnacle 49% | under the minimum edge | `prop|3913176|pts|under|18.5|401910073` |
| Josh Hart under 9.5 Points (Pinnacle -112) | New York Knicks at Chicago Bulls | +0.5% | typical outcome 7 against a line of 9.5; chance over: ours 47%, Pinnacle 51%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|3062679|pts|under|9.5|401910071` |
| Brandon Ingram under 1.5 Threes Made (Pinnacle -129) | Los Angeles Clippers at Phoenix Suns | +0.2% | typical outcome 1 against a line of 1.5; chance over: ours 43%, Pinnacle 47% | under the minimum edge | `prop|3913176|fg3m|under|1.5|401910073` |
| Josh Giddey over 7.5 Assists (Pinnacle -136) | New York Knicks at Chicago Bulls | +0.1% | typical outcome 9 against a line of 7.5; chance over: ours 58%, Pinnacle 54% | under the minimum edge | `prop|4871145|ast|over|7.5|401910071` |
| Jordan Goodwin over 1.5 Threes Made (Pinnacle -102) | Los Angeles Clippers at Phoenix Suns | -0.8% | typical outcome 2 against a line of 1.5; chance over: ours 50%, Pinnacle 47% | under the minimum edge | `prop|4278402|fg3m|over|1.5|401910073` |
| Tyrese Maxey over 5.5 Assists (Pinnacle +114) | Memphis Grizzlies at Philadelphia 76ers | -0.8% | typical outcome 5 against a line of 5.5; chance over: ours 46%, Pinnacle 44%; out: Jaylen Brown, Dean Wade (+6% on the projection) | under the minimum edge | `prop|4431678|ast|over|5.5|401910069` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 237.5 (Indiana Pacers at Cleveland Cavaliers) | -110 | Wagerhouse 237.5, Pinnacle 236.5 |
