# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.0, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-17-0, +0.72 units at the grade's size (-2.50 staked), closing-line value -1.4% win chance; 3 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 226 (-110) | New Orleans Pelicans at Los Angeles Lakers | +3.1% | 228.3 / 225.5 / 233.5 | CHECK held: The market has the Lakers and Pelicans absences and has moved on them. Luka Doncic (calf) is out (ESPN feed, Dec 13 18:05 MT), and Pinnacle's total sits two points under DraftKings' first number, which fits a star out. Today New Orleans ruled out Bennedict Mathurin (14.5 minutes) and Karlo Matkovic (16.0 minutes) at 13:51 and 13:48 MT, and the Lakers ruled out Bronny James (illness, 14:04 MT); these are bench pieces (ESPN team stats). The model's pace and efficiency come from season box scores that include Doncic, which is the gap. I found nothing that says the market total is wrong. | `401910114|total|over` |
| Over 228.5 (-110) | Minnesota Timberwolves at Utah Jazz | +2.3% | 230.6 / 228.3 / 234.8 | under the minimum edge | `401910113|total|over` |
| Atlanta Hawks +1.5 (-110) | Atlanta Hawks at Phoenix Suns | -0.1% | -0.8 / -1.4 / 0.7 | under the minimum edge | `401910112|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Collin Sexton under 13.5 Points (Pinnacle +112) | New Orleans Pelicans at Los Angeles Lakers | +5.4% | typical outcome 9 against a line of 13.5; chance over: ours 47%, Pinnacle 56%; out: Luka Doncic (+4% on the projection) | CHECK held: The market knows Luka Doncic (calf) is out for Monday (ESPN Lakers page; feed, Dec 13 18:05 MT), and its line well above Collin Sexton's season scoring (10.2 points in 17.6 minutes, ESPN game log) says it expects him to absorb much of Doncic's minutes and shots. Sexton scored 16 in 20 minutes in his last game (Dec 10). The model adds only a small bump for Doncic's absence to a bench-role projection. That is the gap, and it is the kind of coach's-plan question the market usually has right. I found no report of Sexton's role or minutes being limited, so nothing says the market is wrong. | `prop|4277811|pts|under|13.5|401910114` |
| Quentin Grimes under 16.5 Points (Pinnacle +103) | New Orleans Pelicans at Los Angeles Lakers | +2.9% | typical outcome 13 against a line of 16.5; chance over: ours 48%, Pinnacle 54%; out: Luka Doncic (+4% on the projection) | under the minimum edge | `prop|4397014|pts|under|16.5|401910114` |
| Austin Reaves under 29.5 Points (Pinnacle -127) | New Orleans Pelicans at Los Angeles Lakers | +1.5% | typical outcome 24.2 against a line of 29.5; chance over: ours 43%, Pinnacle 48%; out: Luka Doncic (+4% on the projection) | under the minimum edge | `prop|4066457|pts|under|29.5|401910114` |
| Austin Reaves under 40.5 Pts & Rebs & Asts (Pinnacle -132) | New Orleans Pelicans at Los Angeles Lakers | +1.3% | typical outcome 33.8 against a line of 40.5; chance over: ours 42%, Pinnacle 47%; out: Luka Doncic (+4% on the projection) | under the minimum edge | `prop|4066457|pra|under|40.5|401910114` |
| Collin Sexton under 1.5 Threes Made (Pinnacle -162) | New Orleans Pelicans at Los Angeles Lakers | +1.2% | typical outcome 0 against a line of 1.5; chance over: ours 37%, Pinnacle 42% | under the minimum edge | `prop|4277811|fg3m|under|1.5|401910114` |
| Kingston Flemings under 10.5 Points (Pinnacle -112) | Atlanta Hawks at Phoenix Suns | +1.0% | typical outcome 8 against a line of 10.5; chance over: ours 46%, Pinnacle 51%; out: Jalen Johnson (+4% on the projection) | under the minimum edge | `prop|5149077|pts|under|10.5|401910112` |
| Yves Missi over 5.5 Rebounds (Pinnacle -136) | New Orleans Pelicans at Los Angeles Lakers | +0.8% | typical outcome 7 against a line of 5.5; chance over: ours 58%, Pinnacle 54% | under the minimum edge | `prop|5061589|reb|over|5.5|401910114` |
| Dyson Daniels under 11.5 Points (Pinnacle -129) | Atlanta Hawks at Phoenix Suns | +0.1% | typical outcome 8 against a line of 11.5; chance over: ours 44%, Pinnacle 47%; out: Jalen Johnson (+4% on the projection) | under the minimum edge | `prop|4869342|pts|under|11.5|401910112` |
| Quentin Grimes under 3.5 Rebounds (Pinnacle -126) | New Orleans Pelicans at Los Angeles Lakers | +0.0% | typical outcome 3 against a line of 3.5; chance over: ours 44%, Pinnacle 48% | under the minimum edge | `prop|4397014|reb|under|3.5|401910114` |
| Jalen Green under 14.5 Points (Pinnacle -122) | New Orleans Pelicans at Los Angeles Lakers | -0.1% | typical outcome 12 against a line of 14.5; chance over: ours 45%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4437244|pts|under|14.5|401910114` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 228.5 (Minnesota Timberwolves at Utah Jazz) | -110 | Wagerhouse 228.5, Pinnacle 227 |
