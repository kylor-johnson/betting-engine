# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Los Angeles Clippers team total over 104.5 (-115) | Los Angeles Clippers at Minnesota Timberwolves | +5.7% | 107.1 / 104.6 / 110.8 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937100|team_total|away_over` |
| Over 217 (-110) | Washington Wizards at New York Knicks | +2.7% | 219.4 / 216.3 / 225.0 | under the minimum edge | `401937099|total|over` |
| Cleveland Cavaliers team total under 112.5 (-115) | Orlando Magic at Cleveland Cavaliers | +1.8% | 111.0 / 111.7 / 109.9 | under the minimum edge | `401937098|team_total|home_under` |
| Oklahoma City Thunder +2 (-110) | Los Angeles Lakers at Oklahoma City Thunder | +1.1% | 1.0 / 1.8 / -1.6 | under the minimum edge | `401937101|side|home` |
| Over 229.5 (-110) | Milwaukee Bucks at Utah Jazz | +0.8% | 231.0 / 230.1 / 232.6 | under the minimum edge | `401937097|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Anthony Black over 3.5 Assists (Pinnacle -126) | Orlando Magic at Cleveland Cavaliers | +1.5% | typical outcome 4 against a line of 3.5; chance over: ours 57%, Pinnacle 52% | under the minimum edge | `prop|4712849|ast|over|3.5|401937098` |
| Jaylon Tyson under 1.5 Threes Made (Pinnacle +124) | Orlando Magic at Cleveland Cavaliers | +1.3% | typical outcome 1 against a line of 1.5; chance over: ours 54%, Pinnacle 58% | under the minimum edge | `prop|4683747|fg3m|under|1.5|401937098` |
| Jalen Suggs under 10.5 Points (Pinnacle +100) | Orlando Magic at Cleveland Cavaliers | +1.0% | typical outcome 8 against a line of 10.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4432165|pts|under|10.5|401937098` |
| Tari Eason over 4.5 Rebounds (Pinnacle +101) | Phoenix Suns at Houston Rockets | +0.8% | typical outcome 5 against a line of 4.5; chance over: ours 51%, Pinnacle 46%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4433192|reb|over|4.5|401937096` |
| Brook Lopez over 11.5 Points (Pinnacle -112) | Los Angeles Clippers at Minnesota Timberwolves | +0.6% | typical outcome 14 against a line of 11.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|3448|pts|over|11.5|401937100` |
| Darius Acuff under 7.5 Assists (Pinnacle -118) | Sacramento Kings at Denver Nuggets | +0.4% | typical outcome 6 against a line of 7.5; chance over: ours 45%, Pinnacle 49%; blowout risk (spread 14) (-6% on the projection) | under the minimum edge | `prop|5142620|ast|under|7.5|401937102` |
| Isaiah Hartenstein over 10.5 Rebounds (Pinnacle -105) | Los Angeles Lakers at Oklahoma City Thunder | +0.4% | typical outcome 11.7 against a line of 10.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|4222252|reb|over|10.5|401937101` |
| Brook Lopez over 1.5 Threes Made (Pinnacle +120) | Los Angeles Clippers at Minnesota Timberwolves | +0.4% | typical outcome 2 against a line of 1.5; chance over: ours 46%, Pinnacle 42% | under the minimum edge | `prop|3448|fg3m|over|1.5|401937100` |
| Kyshawn George over 2.5 Threes Made (Pinnacle +134) | Washington Wizards at New York Knicks | +0.3% | typical outcome 2 against a line of 2.5; chance over: ours 43%, Pinnacle 40%; blowout risk (spread 10.5) (-3% on the projection) | under the minimum edge | `prop|5174563|fg3m|over|2.5|401937099` |
| Tristan Da Silva over 2.5 Threes Made (Pinnacle -122) | Orlando Magic at Cleveland Cavaliers | +0.2% | typical outcome 3 against a line of 2.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|4702382|fg3m|over|2.5|401937098` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
