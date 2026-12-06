# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 217.5 (-110) | Los Angeles Clippers at Minnesota Timberwolves | +5.3% | 220.9 / 217.3 / 227.7 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937100|total|over` |
| Over 216.5 (-110) | Washington Wizards at New York Knicks | +4.3% | 219.6 / 216.6 / 225.0 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937099|total|over` |
| Sacramento Kings +14 (-110) | Sacramento Kings at Denver Nuggets | +0.7% | -13.1 / -14.2 / -9.7 | under the minimum edge | `401937102|side|away` |
| Over 230.5 (-110) | Milwaukee Bucks at Utah Jazz | +0.1% | 231.7 / 231.2 / 232.6 | under the minimum edge | `401937097|total|over` |
| Over 223 (-110) | Los Angeles Lakers at Oklahoma City Thunder | -0.1% | 224.0 / 223.5 / 225.0 | under the minimum edge | `401937101|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Brandon Ingram under 18.5 Points (Pinnacle -102) | Los Angeles Clippers at Minnesota Timberwolves | +1.8% | typical outcome 14.9 against a line of 18.5; chance over: ours 48%, Pinnacle 53%; blowout risk (spread 8.5) | under the minimum edge | `prop|3913176|pts|under|18.5|401937100` |
| Aday Mara over 9.5 Points (Pinnacle +108) | Los Angeles Lakers at Oklahoma City Thunder | +1.6% | typical outcome 11 against a line of 9.5; chance over: ours 50%, Pinnacle 45% | under the minimum edge | `prop|5174983|pts|over|9.5|401937101` |
| Brandon Ingram under 27.5 Pts & Rebs & Asts (Pinnacle +101) | Los Angeles Clippers at Minnesota Timberwolves | +1.5% | typical outcome 23 against a line of 27.5; chance over: ours 49%, Pinnacle 54%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|3913176|pra|under|27.5|401937100` |
| Jaylon Tyson under 1.5 Threes Made (Pinnacle +124) | Orlando Magic at Cleveland Cavaliers | +1.4% | typical outcome 1 against a line of 1.5; chance over: ours 54%, Pinnacle 58% | under the minimum edge | `prop|4683747|fg3m|under|1.5|401937098` |
| Jalen Suggs under 10.5 Points (Pinnacle +100) | Orlando Magic at Cleveland Cavaliers | +1.3% | typical outcome 8 against a line of 10.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4432165|pts|under|10.5|401937098` |
| Brayden Burries over 4.5 Rebounds (Pinnacle -117) | Milwaukee Bucks at Utah Jazz | +0.9% | typical outcome 6 against a line of 4.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|5082206|reb|over|4.5|401937097` |
| Jaime Jaquez over 1.5 Threes Made (Pinnacle +157) | Milwaukee Bucks at Utah Jazz | +0.9% | typical outcome 1 against a line of 1.5; chance over: ours 40%, Pinnacle 37% | under the minimum edge | `prop|4432848|fg3m|over|1.5|401937097` |
| Brook Lopez over 11.5 Points (Pinnacle -113) | Los Angeles Clippers at Minnesota Timberwolves | +0.9% | typical outcome 14 against a line of 11.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|3448|pts|over|11.5|401937100` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -118) | Milwaukee Bucks at Utah Jazz | +0.8% | typical outcome 33.2 against a line of 30.5; chance over: ours 55%, Pinnacle 51%; out: Josh Green (+2% on the projection) | under the minimum edge | `prop|4433627|pra|over|30.5|401937097` |
| Tari Eason over 4.5 Rebounds (Pinnacle +101) | Phoenix Suns at Houston Rockets | +0.7% | typical outcome 5 against a line of 4.5; chance over: ours 50%, Pinnacle 46%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4433192|reb|over|4.5|401937096` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 229.5 (Milwaukee Bucks at Utah Jazz) | -110 | Wagerhouse 229.5, Pinnacle 230.5 |
| Wagerhouse trailing Pinnacle | Under 216 (Los Angeles Clippers at Minnesota Timberwolves) | -110 | Wagerhouse 216, Pinnacle 215 |
