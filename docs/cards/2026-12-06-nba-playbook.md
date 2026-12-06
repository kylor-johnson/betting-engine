# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Los Angeles Clippers team total over 104 (-115) | Los Angeles Clippers at Minnesota Timberwolves | +5.8% | 106.5 / 103.7 / 110.8 | CHECK held: The market has news the low total reflects: Minnesota's LaMelo Ball (ankle) ruled out for Sunday against the Clippers (ESPN feed, Dec 5 15:10 MT; he was also out Dec 1), and the Clippers' Yanic Konan Niederhauser (toe, illness) not travelling (ESPN feed, Dec 4 13:51 MT). DraftKings opened the game total 219.5 and it is now 215.5. Nothing found that the Clippers team total has wrong. | `401937100|team_total|away_over` |
| New York Knicks team total over 113.5 (-115) | Washington Wizards at New York Knicks | +4.6% | 115.8 / 113.4 / 119.5 | CHECK held: The market knows the Knicks are without Jordan Clarkson (foot, ruled out Dec 5 15:13 MT) and that OG Anunoby is questionable with right hamstring tightness (Dec 5 15:06 MT), both ESPN feed; Washington's Deandre Ayton is also questionable (illness, Dec 5 14:48 MT). DraftKings moved the game total from 218.5 to 216.5. With Anunoby unresolved, nothing found that the market has wrong. | `401937099|team_total|home_over` |
| Sacramento Kings +14 (-110) | Sacramento Kings at Denver Nuggets | +0.7% | -13.1 / -14.2 / -9.7 | under the minimum edge | `401937102|side|away` |
| Over 230 (-110) | Milwaukee Bucks at Utah Jazz | +0.2% | 231.1 / 230.3 / 232.6 | under the minimum edge | `401937097|total|over` |
| Over 223 (-110) | Los Angeles Lakers at Oklahoma City Thunder | -0.1% | 224.0 / 223.5 / 225.0 | under the minimum edge | `401937101|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Jaylon Tyson under 1.5 Threes Made (Pinnacle +124) | Orlando Magic at Cleveland Cavaliers | +1.4% | typical outcome 1 against a line of 1.5; chance over: ours 54%, Pinnacle 58% | under the minimum edge | `prop|4683747|fg3m|under|1.5|401937098` |
| Brayden Burries over 4.5 Rebounds (Pinnacle -114) | Milwaukee Bucks at Utah Jazz | +1.4% | typical outcome 6 against a line of 4.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|5082206|reb|over|4.5|401937097` |
| Jalen Suggs under 10.5 Points (Pinnacle +100) | Orlando Magic at Cleveland Cavaliers | +1.2% | typical outcome 8 against a line of 10.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4432165|pts|under|10.5|401937098` |
| Jaime Jaquez over 1.5 Threes Made (Pinnacle +157) | Milwaukee Bucks at Utah Jazz | +1.0% | typical outcome 1 against a line of 1.5; chance over: ours 40%, Pinnacle 37% | under the minimum edge | `prop|4432848|fg3m|over|1.5|401937097` |
| Brandon Ingram under 27.5 Pts & Rebs & Asts (Pinnacle -108) | Los Angeles Clippers at Minnesota Timberwolves | +0.7% | typical outcome 23 against a line of 27.5; chance over: ours 47%, Pinnacle 52%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|3913176|pra|under|27.5|401937100` |
| Anthony Black over 3.5 Assists (Pinnacle -141) | Orlando Magic at Cleveland Cavaliers | +0.7% | typical outcome 5 against a line of 3.5; chance over: ours 59%, Pinnacle 55% | under the minimum edge | `prop|4712849|ast|over|3.5|401937098` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -118) | Milwaukee Bucks at Utah Jazz | +0.7% | typical outcome 33.2 against a line of 30.5; chance over: ours 55%, Pinnacle 51%; out: Josh Green (+2% on the projection) | under the minimum edge | `prop|4433627|pra|over|30.5|401937097` |
| Tari Eason over 4.5 Rebounds (Pinnacle +101) | Phoenix Suns at Houston Rockets | +0.7% | typical outcome 5 against a line of 4.5; chance over: ours 50%, Pinnacle 46%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4433192|reb|over|4.5|401937096` |
| Jaylon Tyson under 9.5 Points (Pinnacle -113) | Orlando Magic at Cleveland Cavaliers | +0.6% | typical outcome 7 against a line of 9.5; chance over: ours 46%, Pinnacle 50% | under the minimum edge | `prop|4683747|pts|under|9.5|401937098` |
| Brandon Ingram under 18.5 Points (Pinnacle -130) | Los Angeles Clippers at Minnesota Timberwolves | +0.6% | typical outcome 14.9 against a line of 18.5; chance over: ours 43%, Pinnacle 47%; blowout risk (spread 8.5) (-1% on the projection) | under the minimum edge | `prop|3913176|pts|under|18.5|401937100` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 229.5 (Milwaukee Bucks at Utah Jazz) | -110 | Wagerhouse 229.5, Pinnacle 230.5 |
| Wagerhouse trailing Pinnacle | Under 216 (Los Angeles Clippers at Minnesota Timberwolves) | -110 | Wagerhouse 216, Pinnacle 215 |
