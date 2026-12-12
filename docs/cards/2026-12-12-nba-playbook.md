# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-13-0, +1.38 units at the grade's size (-2.50 staked), closing-line value -2.2% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Charlotte Hornets +1 (-110) | Charlotte Hornets at Washington Wizards | B | tracked, not sent | Charlotte Hornets -0.5 | Sat 5:00 PM | our handicap Charlotte Hornets 113.8, Washington Wizards 109.7 (market Charlotte Hornets 108.9, Washington Wizards 107.9). Blended at the playbook weight, our side number is 1.8 against Wagerhouse's -1; win chance 59.5% against 52.4% needed. |
| Utah Jazz team total over 111.5 (-115) | Denver Nuggets at Utah Jazz | B | tracked, not sent | Utah Jazz team total over 114 | Sat 7:30 PM | our handicap Denver Nuggets 119.3, Utah Jazz 118.5 (market Denver Nuggets 119.6, Utah Jazz 113.8). Blended at the playbook weight, our team total number is 115.8 against Wagerhouse's 111.5; win chance 64.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Cleveland Cavaliers team total under 118 (-115) | Golden St Warriors at Cleveland Cavaliers | +4.2% | 115.9 / 118.0 / 112.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910093|team_total|home_under` |
| Over 216.5 (-110) | Minnesota Timberwolves at Phoenix Suns | +3.2% | 219.1 / 215.8 / 225.3 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910095|total|over` |
| Under 226 (-110) | Atlanta Hawks at Portland Trail Blazers | +1.8% | 224.1 / 225.6 / 221.3 | under the minimum edge | `401910097|total|under` |
| Milwaukee Bucks +8.5 (-110) | Milwaukee Bucks at Memphis Grizzlies | +1.7% | -7.2 / -8.2 / -4.2 | under the minimum edge | `401910090|side|away` |
| New York Knicks team total over 111 (-115) | New York Knicks at Miami Heat | +1.5% | 112.3 / 111.1 / 114.3 | under the minimum edge | `401910094|team_total|away_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Anthony Black over 3.5 Assists (Pinnacle +116) | Orlando Magic at Philadelphia 76ers | +3.1% | typical outcome 4 against a line of 3.5; chance over: ours 49%, Pinnacle 43% | under the minimum edge | `prop|4712849|ast|over|3.5|401910092` |
| Keyonte George over 19.5 Points (Pinnacle +100) | Denver Nuggets at Utah Jazz | +2.2% | typical outcome 22.8 against a line of 19.5; chance over: ours 52%, Pinnacle 47% | under the minimum edge | `prop|4433627|pts|over|19.5|401910096` |
| Nikola Jokic under 46.5 Pts & Rebs & Asts (Pinnacle -110) | Denver Nuggets at Utah Jazz | +1.4% | typical outcome 41.8 against a line of 46.5; chance over: ours 46%, Pinnacle 51% | under the minimum edge | `prop|3112335|pra|under|46.5|401910096` |
| Tristan Da Silva over 2.5 Threes Made (Pinnacle +124) | Orlando Magic at Philadelphia 76ers | +1.4% | typical outcome 3 against a line of 2.5; chance over: ours 46%, Pinnacle 42% | under the minimum edge | `prop|4702382|fg3m|over|2.5|401910092` |
| Joel Embiid under 22.5 Points (Pinnacle -128) | Orlando Magic at Philadelphia 76ers | +1.1% | typical outcome 18.1 against a line of 22.5; chance over: ours 43%, Pinnacle 47% | under the minimum edge | `prop|3059318|pts|under|22.5|401910092` |
| Anthony Davis over 10.5 Rebounds (Pinnacle +110) | Charlotte Hornets at Washington Wizards | +1.0% | typical outcome 11.2 against a line of 10.5; chance over: ours 49%, Pinnacle 45% | under the minimum edge | `prop|6583|reb|over|10.5|401910091` |
| Tristan Da Silva over 10.5 Points (Pinnacle -108) | Orlando Magic at Philadelphia 76ers | +0.6% | typical outcome 12 against a line of 10.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|4702382|pts|over|10.5|401910092` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -106) | Denver Nuggets at Utah Jazz | +0.5% | typical outcome 32.9 against a line of 30.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|4433627|pra|over|30.5|401910096` |
| Kentavious Caldwell-Pope over 1.5 Threes Made (Pinnacle +182) | Orlando Magic at Philadelphia 76ers | +0.5% | typical outcome 1 against a line of 1.5; chance over: ours 36%, Pinnacle 33% | under the minimum edge | `prop|2581018|fg3m|over|1.5|401910092` |
| Zach Edey under 9.5 Points (Pinnacle +101) | Milwaukee Bucks at Memphis Grizzlies | +0.5% | typical outcome 8 against a line of 9.5; chance over: ours 50%, Pinnacle 54%; out: Ty Jerome (+3% on the projection) | under the minimum edge | `prop|4600663|pts|under|9.5|401910090` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Charlotte Hornets +1 (Charlotte Hornets at Washington Wizards) | -110 | Wagerhouse -1, Pinnacle +1.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 226 (Atlanta Hawks at Portland Trail Blazers) | -110 | Wagerhouse 226, Pinnacle 225 |
