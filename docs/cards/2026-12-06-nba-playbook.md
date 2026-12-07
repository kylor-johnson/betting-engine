# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 217 (-110) | Los Angeles Clippers at Minnesota Timberwolves | +5.9% | 220.5 / 216.7 / 227.7 | CHECK held: The market already knows Minnesota is without LaMelo Ball (ruled out, ESPN feed Dec 5 15:10 MT) and Anthony Edwards (knee surgery) and that the Clippers are without Niederhauser (Dec 4 13:51 MT). Jaden McDaniels (illness) was downgraded to questionable for Minnesota at 10:27 MT today and is unresolved. The total fell from a 219.5 DraftKings open to 217. Nothing found that the market has wrong. | `401937100|total|over` |
| Sacramento Kings +14.5 (-110) | Sacramento Kings at Denver Nuggets | +1.2% | -13.5 / -14.7 / -9.7 | under the minimum edge | `401937102|side|away` |
| Over 223 (-110) | Los Angeles Lakers at Oklahoma City Thunder | -1.6% | 223.4 / 222.5 / 225.0 | under the minimum edge | `401937101|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Brook Lopez over 11.5 Points (Pinnacle -113) | Los Angeles Clippers at Minnesota Timberwolves | +1.3% | typical outcome 14 against a line of 11.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|3448|pts|over|11.5|401937100` |
| Terrence Shannon Jr. under 17.5 Points (Pinnacle -101) | Los Angeles Clippers at Minnesota Timberwolves | +1.3% | typical outcome 14.1 against a line of 17.5; chance over: ours 48%, Pinnacle 53%; out: Jaden McDaniels (+5% on the projection) | under the minimum edge | `prop|4432847|pts|under|17.5|401937100` |
| Derrick Jones Jr. over 8.5 Points (Pinnacle -108) | Los Angeles Clippers at Minnesota Timberwolves | +1.1% | typical outcome 10 against a line of 8.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|3936099|pts|over|8.5|401937100` |
| Brandon Ingram under 27.5 Pts & Rebs & Asts (Pinnacle -103) | Los Angeles Clippers at Minnesota Timberwolves | +0.9% | typical outcome 23.1 against a line of 27.5; chance over: ours 48%, Pinnacle 53% | under the minimum edge | `prop|3913176|pra|under|27.5|401937100` |
| Brandon Ingram under 18.5 Points (Pinnacle -103) | Los Angeles Clippers at Minnesota Timberwolves | +0.7% | typical outcome 15.9 against a line of 18.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|3913176|pts|under|18.5|401937100` |
| Brook Lopez over 1.5 Threes Made (Pinnacle +120) | Los Angeles Clippers at Minnesota Timberwolves | +0.5% | typical outcome 2 against a line of 1.5; chance over: ours 46%, Pinnacle 42% | under the minimum edge | `prop|3448|fg3m|over|1.5|401937100` |
| Kris Dunn over 3.5 Assists (Pinnacle +137) | Los Angeles Clippers at Minnesota Timberwolves | +0.3% | typical outcome 3 against a line of 3.5; chance over: ours 43%, Pinnacle 39% | under the minimum edge | `prop|2991139|ast|over|3.5|401937100` |
| Quentin Grimes over 9.5 Points (Pinnacle -102) | Los Angeles Lakers at Oklahoma City Thunder | +0.3% | typical outcome 11 against a line of 9.5; chance over: ours 51%, Pinnacle 47% | under the minimum edge | `prop|4397014|pts|over|9.5|401937101` |
| Isaiah Hartenstein over 10.5 Rebounds (Pinnacle -105) | Los Angeles Lakers at Oklahoma City Thunder | +0.2% | typical outcome 11.7 against a line of 10.5; chance over: ours 51%, Pinnacle 48% | under the minimum edge | `prop|4222252|reb|over|10.5|401937101` |
| Darius Acuff under 7.5 Assists (Pinnacle -124) | Sacramento Kings at Denver Nuggets | -0.1% | typical outcome 6 against a line of 7.5; chance over: ours 45%, Pinnacle 48%; blowout risk (spread 14) (-6% on the projection) | under the minimum edge | `prop|5142620|ast|under|7.5|401937102` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 216 (Los Angeles Clippers at Minnesota Timberwolves) | -110 | Wagerhouse 216, Pinnacle 215 |
