# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-9-0, -2.39 units at the grade's size (-2.82 staked), closing-line value -3.9% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 216 (-110) | Los Angeles Clippers at Golden St Warriors | +5.0% | 219.4 / 215.8 / 226.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910059|total|over` |
| Over 223 (-110) | Phoenix Suns at Utah Jazz | +4.7% | 226.2 / 223.1 / 231.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910053|total|over` |
| Over 207 (-110) | Orlando Magic at Detroit Pistons | +3.2% | 209.6 / 206.9 / 214.6 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910055|total|over` |
| Over 220.5 (-110) | Minnesota Timberwolves at Sacramento Kings | +2.9% | 223.0 / 220.7 / 227.3 | under the minimum edge | `401910060|total|over` |
| Toronto Raptors +3 (-110) | Denver Nuggets at Toronto Raptors | +2.7% | 1.6 / 2.8 / -1.8 | under the minimum edge | `401910057|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Daniss Jenkins under 6.5 Assists (Pinnacle +104) | Orlando Magic at Detroit Pistons | +2.4% | typical outcome 5 against a line of 6.5; chance over: ours 49%, Pinnacle 54%; out: Cade Cunningham (+7% on the projection) | under the minimum edge | `prop|5107199|ast|under|6.5|401910055` |
| Jordan Poole over 9.5 Points (Pinnacle -119) | New Orleans Pelicans at Portland Trail Blazers | +2.1% | typical outcome 13.9 against a line of 9.5; chance over: ours 56%, Pinnacle 51% | under the minimum edge | `prop|4277956|pts|over|9.5|401910058` |
| Quentin Grimes over 8.5 Points (Pinnacle -130) | Los Angeles Lakers at Memphis Grizzlies | +1.6% | typical outcome 12.1 against a line of 8.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|4397014|pts|over|8.5|401910051` |
| Ja Morant over 23.5 Pts & Rebs & Asts (Pinnacle -122) | New Orleans Pelicans at Portland Trail Blazers | +1.6% | typical outcome 27.1 against a line of 23.5; chance over: ours 57%, Pinnacle 52%; out: Damian Lillard; listed Questionable (official report); not adjusted (+4% on the projection) | under the minimum edge | `prop|4279888|pra|over|23.5|401910058` |
| Keldon Johnson over 4.5 Rebounds (Pinnacle +122) | Boston Celtics at San Antonio Spurs | +1.5% | typical outcome 5 against a line of 4.5; chance over: ours 47%, Pinnacle 42%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395723|reb|over|4.5|401910052` |
| Ja Morant over 5.5 Assists (Pinnacle -124) | New Orleans Pelicans at Portland Trail Blazers | +1.4% | typical outcome 7 against a line of 5.5; chance over: ours 57%, Pinnacle 52%; out: Damian Lillard; listed Questionable (official report); not adjusted (+6% on the projection) | under the minimum edge | `prop|4279888|ast|over|5.5|401910058` |
| Stephon Castle over 26.5 Pts & Rebs & Asts (Pinnacle -107) | Boston Celtics at San Antonio Spurs | +1.1% | typical outcome 29.1 against a line of 26.5; chance over: ours 53%, Pinnacle 48% | under the minimum edge | `prop|4845367|pra|over|26.5|401910052` |
| Ace Bailey under 1.5 Threes Made (Pinnacle +120) | Phoenix Suns at Utah Jazz | +0.8% | typical outcome 1 against a line of 1.5; chance over: ours 54%, Pinnacle 58% | under the minimum edge | `prop|4873138|fg3m|under|1.5|401910053` |
| Allen Graves under 10.5 Points (Pinnacle -120) | Denver Nuggets at Toronto Raptors | +0.8% | typical outcome 7 against a line of 10.5; chance over: ours 45%, Pinnacle 49% | under the minimum edge | `prop|5149115|pts|under|10.5|401910057` |
| Isaiah Joe under 15.5 Points (Pinnacle -108) | Orlando Magic at Detroit Pistons | +0.8% | typical outcome 13 against a line of 15.5; chance over: ours 47%, Pinnacle 51%; out: Cade Cunningham (+4% on the projection) | under the minimum edge | `prop|4395702|pts|under|15.5|401910055` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 215 (Boston Celtics at San Antonio Spurs) | -110 | Wagerhouse 215, Pinnacle 214 |
