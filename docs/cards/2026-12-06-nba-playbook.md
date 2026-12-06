# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| New York Knicks team total over 112.5 (-115) | Washington Wizards at New York Knicks | +6.6% | 115.5 / 112.9 / 119.5 | CHECK held: The news has gone against this over. OG Anunoby (hamstring) was ruled out at 14:31 MT today (Stefan Bondy, New York Post, ESPN feed), on top of Jordan Clarkson (foot, ruled out Dec 5 15:13 MT). Pinnacle moved the Knicks spread 1.5 points for Anunoby. Washington's Deandre Ayton (illness) is also out (10:18 MT). The market has all of it, and nothing says the Knicks total is too low. | `401937099|team_total|home_over` |
| Over 217 (-110) | Los Angeles Clippers at Minnesota Timberwolves | +5.4% | 220.3 / 216.3 / 227.7 | CHECK held: The market already knows Minnesota is without LaMelo Ball (ruled out, ESPN feed Dec 5 15:10 MT) and Anthony Edwards (knee surgery) and that the Clippers are without Niederhauser (Dec 4 13:51 MT). Jaden McDaniels (illness) was downgraded to questionable for Minnesota at 10:27 MT today and is unresolved. The total fell from a 219.5 DraftKings open to 217. Nothing found that the market has wrong. | `401937100|total|over` |
| Sacramento Kings +14 (-110) | Sacramento Kings at Denver Nuggets | +0.0% | -13.3 / -14.5 / -9.7 | under the minimum edge | `401937102|side|away` |
| Cleveland Cavaliers team total under 111.5 (-115) | Orlando Magic at Cleveland Cavaliers | -0.5% | 110.5 / 110.9 / 109.9 | under the minimum edge | `401937098|team_total|home_under` |
| Over 223 (-110) | Los Angeles Lakers at Oklahoma City Thunder | -1.2% | 223.6 / 222.8 / 225.0 | under the minimum edge | `401937101|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Brook Lopez over 11.5 Points (Pinnacle -113) | Los Angeles Clippers at Minnesota Timberwolves | +1.4% | typical outcome 14 against a line of 11.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|3448|pts|over|11.5|401937100` |
| Brandon Ingram under 27.5 Pts & Rebs & Asts (Pinnacle -103) | Los Angeles Clippers at Minnesota Timberwolves | +1.3% | typical outcome 22.9 against a line of 27.5; chance over: ours 48%, Pinnacle 53% | under the minimum edge | `prop|3913176|pra|under|27.5|401937100` |
| Jalen Suggs under 10.5 Points (Pinnacle +100) | Orlando Magic at Cleveland Cavaliers | +1.3% | typical outcome 8 against a line of 10.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4432165|pts|under|10.5|401937098` |
| Aday Mara over 9.5 Points (Pinnacle +109) | Los Angeles Lakers at Oklahoma City Thunder | +1.2% | typical outcome 11 against a line of 9.5; chance over: ours 49%, Pinnacle 45% | under the minimum edge | `prop|5174983|pts|over|9.5|401937101` |
| Jaylon Tyson under 1.5 Threes Made (Pinnacle +114) | Orlando Magic at Cleveland Cavaliers | +1.0% | typical outcome 1 against a line of 1.5; chance over: ours 52%, Pinnacle 56% | under the minimum edge | `prop|4683747|fg3m|under|1.5|401937098` |
| Anthony Black over 3.5 Assists (Pinnacle -141) | Orlando Magic at Cleveland Cavaliers | +0.6% | typical outcome 4 against a line of 3.5; chance over: ours 59%, Pinnacle 55% | under the minimum edge | `prop|4712849|ast|over|3.5|401937098` |
| Brandon Ingram under 18.5 Points (Pinnacle -105) | Los Angeles Clippers at Minnesota Timberwolves | +0.5% | typical outcome 15.9 against a line of 18.5; chance over: ours 48%, Pinnacle 52% | under the minimum edge | `prop|3913176|pts|under|18.5|401937100` |
| Isaiah Hartenstein over 10.5 Rebounds (Pinnacle -105) | Los Angeles Lakers at Oklahoma City Thunder | +0.2% | typical outcome 11.7 against a line of 10.5; chance over: ours 51%, Pinnacle 48% | under the minimum edge | `prop|4222252|reb|over|10.5|401937101` |
| Tristan Da Silva over 2.5 Threes Made (Pinnacle -120) | Orlando Magic at Cleveland Cavaliers | +0.1% | typical outcome 3 against a line of 2.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|4702382|fg3m|over|2.5|401937098` |
| Jaylon Tyson under 9.5 Points (Pinnacle -117) | Orlando Magic at Cleveland Cavaliers | +0.1% | typical outcome 7 against a line of 9.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|4683747|pts|under|9.5|401937098` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Washington Wizards at New York Knicks | New York Knicks -1.5: OG Anunoby (hamstring) ruled out for Sunday against the Wizards, Stefan Bondy of the New York Post (ESPN feed Dec 6 14:31 MT; he had been questionable since Dec | NO: not applied: the research agent marked this game Pass, decision 0044 |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 216 (Los Angeles Clippers at Minnesota Timberwolves) | -110 | Wagerhouse 216, Pinnacle 215 |
