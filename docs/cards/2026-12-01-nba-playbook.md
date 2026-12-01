# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 7-11-0, -2.07 units at the grade's size (-2.50 staked), closing-line value -2.9% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 222 (-110) | New York Knicks at Chicago Bulls | B | paper | Over 222.5 | Tue 6:00 PM | our handicap New York Knicks 117.5, Chicago Bulls 110.9 (market New York Knicks 115.4, Chicago Bulls 107.1). Blended at the playbook weight, our total number is 224.6 against Wagerhouse's 222; win chance 56.1% against 52.4% needed. |
| Minnesota Timberwolves team total over 106.5 (-115) | Minnesota Timberwolves at Portland Trail Blazers | B | paper | Minnesota Timberwolves team total over 107 | Tue 9:00 PM | our handicap Minnesota Timberwolves 111.0, Portland Trail Blazers 114.0 (market Minnesota Timberwolves 106.4, Portland Trail Blazers 109.4). Blended at the playbook weight, our team total number is 108.5 against Wagerhouse's 106.5; win chance 56.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Utah Jazz at Golden St Warriors | +6.2% | 219.5 / 215.1 / 227.7 | CHECK held: The market knows about absences the model underweights. Golden State is without Stephen Curry (feed Nov 30 20:31 UTC: could return next Monday at the earliest), Jimmy Butler, Moses Moody and Kristaps Porzingis, and has Podziemski, Melton and Santos questionable (feed Nov 30 22:32 to 22:39 UTC). Utah is without Markkanen and Jaren Jackson Jr. long-term, and Svi Mykhailiuk was ruled out at Dec 1 01:11 UTC. Pinnacle's 215.5 matches DraftKings' opener, so these were known when the line was set. Nothing sourced points to an over above the market. | `401910075|total|over` |
| Over 221 (-110) | New York Knicks at Chicago Bulls | +3.2% | 223.6 / 220.9 / 228.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910071|total|over` |
| Under 238.5 (-110) | Indiana Pacers at Cleveland Cavaliers | +2.9% | 236.0 / 238.2 / 231.8 | under the minimum edge | `401910068|total|under` |
| Over 213.5 (-110) | Toronto Raptors at Houston Rockets | +2.8% | 216.0 / 213.7 / 220.1 | under the minimum edge | `401910072|total|over` |
| Memphis Grizzlies team total over 111.5 (-115) | Memphis Grizzlies at Philadelphia 76ers | +1.4% | 112.9 / 111.8 / 114.6 | under the minimum edge | `401910069|team_total|away_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Tyrese Haliburton over 14.5 Points (Pinnacle +150) | Indiana Pacers at Cleveland Cavaliers | +8.5% | typical outcome 20.1 against a line of 14.5; chance over: ours 49%, Pinnacle 37% | CHECK held: Haliburton missed all of 2025-26 with a torn Achilles. He had a mild left hamstring strain in October 2026 (NBA.com), and the feed lists him as probable for tonight with a hamstring issue (Nov 30 22:02 UTC). A 14.5 points line for a player the model projects at about 21 most likely prices a minutes limit or a reduced role while the hamstring and the return play out. I found no report since Nov 30 that settles his minutes either way. Finding nothing is a hold. | `prop|4396993|pts|over|14.5|401910068` |
| Tyrese Haliburton over 2.5 Rebounds (Pinnacle -114) | Indiana Pacers at Cleveland Cavaliers | +3.3% | typical outcome 4 against a line of 2.5; chance over: ours 57%, Pinnacle 50% | under the minimum edge | `prop|4396993|reb|over|2.5|401910068` |
| Reed Sheppard under 11.5 Points (Pinnacle -125) | Toronto Raptors at Houston Rockets | +3.2% | typical outcome 7 against a line of 11.5; chance over: ours 41%, Pinnacle 48%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4711272|pts|under|11.5|401910072` |
| Tyrese Haliburton over 6.5 Assists (Pinnacle -141) | Indiana Pacers at Cleveland Cavaliers | +2.0% | typical outcome 8 against a line of 6.5; chance over: ours 61%, Pinnacle 55% | under the minimum edge | `prop|4396993|ast|over|6.5|401910068` |
| Amen Thompson under 4.5 Assists (Pinnacle -143) | Toronto Raptors at Houston Rockets | +1.9% | typical outcome 3 against a line of 4.5; chance over: ours 39%, Pinnacle 45%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4684740|ast|under|4.5|401910072` |
| Andrew Nembhard over 6.5 Assists (Pinnacle +114) | Indiana Pacers at Cleveland Cavaliers | +1.8% | typical outcome 7 against a line of 6.5; chance over: ours 49%, Pinnacle 44% | under the minimum edge | `prop|4395712|ast|over|6.5|401910068` |
| Kevin Durant under 30.5 Pts & Rebs & Asts (Pinnacle -103) | Toronto Raptors at Houston Rockets | +1.5% | typical outcome 25.9 against a line of 30.5; chance over: ours 48%, Pinnacle 53%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|3202|pra|under|30.5|401910072` |
| Jaylon Tyson under 10.5 Points (Pinnacle -123) | Indiana Pacers at Cleveland Cavaliers | +1.2% | typical outcome 7 against a line of 10.5; chance over: ours 44%, Pinnacle 48% | under the minimum edge | `prop|4683747|pts|under|10.5|401910068` |
| Kevin Durant under 3.5 Assists (Pinnacle +102) | Toronto Raptors at Houston Rockets | +1.0% | typical outcome 3 against a line of 3.5; chance over: ours 49%, Pinnacle 54%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|3202|ast|under|3.5|401910072` |
| Deni Avdija under 6.5 Rebounds (Pinnacle +116) | Minnesota Timberwolves at Portland Trail Blazers | +1.0% | typical outcome 6 against a line of 6.5; chance over: ours 53%, Pinnacle 57%; listed Day-To-Day (ESPN); not adjusted | under the minimum edge | `prop|4683021|reb|under|6.5|401910074` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 237.5 (Indiana Pacers at Cleveland Cavaliers) | -110 | Wagerhouse 237.5, Pinnacle 236.5 |
| Wagerhouse trailing Pinnacle | Portland Trail Blazers -2.5 (Minnesota Timberwolves at Portland Trail Blazers) | -110 | Wagerhouse -2.5, Pinnacle -3.5 (home spread) |
