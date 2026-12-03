# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 9-11-0, -1.18 units at the grade's size (-2.50 staked), closing-line value -2.5% win chance; 3 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 215 (-110) | Toronto Raptors at San Antonio Spurs | B | tracked, not sent | Over 215.5 | Wed 6:00 PM | our handicap Toronto Raptors 106.3, San Antonio Spurs 114.9 (market Toronto Raptors 101.0, San Antonio Spurs 115.0). Blended at the playbook weight, our total number is 217.8 against Wagerhouse's 215; win chance 56.2% against 52.4% needed. |
| Los Angeles Lakers team total under 119.5 (-105) | Los Angeles Lakers at New Orleans Pelicans | B | tracked, not sent | Los Angeles Lakers team total under 119 | Wed 6:00 PM | our handicap Los Angeles Lakers 115.9, New Orleans Pelicans 112.3 (market Los Angeles Lakers 119.5, New Orleans Pelicans 110.9). Blended at the playbook weight, our team total number is 118.0 against Wagerhouse's 119.5; win chance 55.3% against 51.2% needed. |
| Minnesota Timberwolves team total over 110.5 (-115) | Minnesota Timberwolves at Los Angeles Clippers | B | tracked, not sent | Minnesota Timberwolves team total over 111.5 | Wed 8:30 PM | our handicap Minnesota Timberwolves 114.2, Los Angeles Clippers 111.6 (market Minnesota Timberwolves 110.5, Los Angeles Clippers 105.9). Blended at the playbook weight, our team total number is 113.0 against Wagerhouse's 110.5; win chance 58.6% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Toronto Raptors team total over 98.5 (-115) | Toronto Raptors at San Antonio Spurs | +7.3% | 101.7 / 98.7 / 106.3 | CHECK held: Toronto is without Kawhi Leonard (knee, not yet cleared for contact, Blake Murphy of Sportsnet, feed Dec 1 17:22 MT), RJ Barrett (hamstring, Michael Grange, feed Dec 1 17:20 MT), Immanuel Quickley (foot, Esfandiar Baraheni of The Athletic, feed Dec 2 11:15 MT) and Collin Murray-Boyles (shin, Josh Lewenberg of TSN, feed Dec 2 11:19 MT), Scottie Barnes is questionable (feed Dec 2 11:15 MT), and it is on the second night of a back-to-back. Pinnacle has San Antonio -15 against DraftKings' -13.5 opener, so it has moved for the new Toronto absences. Nothing found says the market's Toronto number is too low. Update 17:00 MT: the engine's relay reports Barnes not playing (Blake Murphy); the official report and TSN still say questionable, and Pinnacle now has San Antonio -17, so the market has moved further against Toronto. Barnes sitting means fewer Toronto points, not more. | `401910088|team_total|away_over` |
| Orlando Magic team total over 108.5 (-115) | Orlando Magic at Dallas Mavericks | +2.1% | 110.1 / 109.1 / 111.6 | under the minimum edge | `401910079|team_total|away_over` |
| Over 223 (-110) | Brooklyn Nets at Oklahoma City Thunder | +1.5% | 224.6 / 223.7 / 226.4 | under the minimum edge | `401910082|total|over` |
| Sacramento Kings +9 (-110) | Sacramento Kings at Phoenix Suns | +0.2% | -8.2 / -9.1 / -5.7 | under the minimum edge | `401910083|side|away` |
| Over 220.5 (-110) | New York Knicks at Milwaukee Bucks | -0.7% | 221.3 / 220.7 / 222.5 | under the minimum edge | `401910080|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ivica Zubac under 12.5 Points (Pinnacle +120) | Indiana Pacers at Atlanta Hawks | +1.7% | typical outcome 10 against a line of 12.5; chance over: ours 53%, Pinnacle 58%; out: Tyrese Haliburton; second night of a back-to-back | under the minimum edge | `prop|4017837|pts|under|12.5|401910085` |
| De'Aaron Fox under 23.5 Pts & Rebs & Asts (Pinnacle -115) | Toronto Raptors at San Antonio Spurs | +1.6% | typical outcome 17.9 against a line of 23.5; chance over: ours 45%, Pinnacle 50%; out: Stephon Castle; blowout risk (spread 17) (-5% on the projection) | under the minimum edge | `prop|4066259|pra|under|23.5|401910088` |
| De'Aaron Fox under 14.5 Points (Pinnacle -138) | Toronto Raptors at San Antonio Spurs | +1.4% | typical outcome 10 against a line of 14.5; chance over: ours 41%, Pinnacle 46%; out: Stephon Castle; blowout risk (spread 17) (-5% on the projection) | under the minimum edge | `prop|4066259|pts|under|14.5|401910088` |
| Kel'el Ware under 9.5 Rebounds (Pinnacle -106) | New York Knicks at Milwaukee Bucks | +1.3% | typical outcome 8 against a line of 9.5; chance over: ours 47%, Pinnacle 52% | under the minimum edge | `prop|5105623|reb|under|9.5|401910080` |
| Ja'Kobe Walter under 15.5 Points (Pinnacle -130) | Toronto Raptors at San Antonio Spurs | +1.2% | typical outcome 11 against a line of 15.5; chance over: ours 42%, Pinnacle 47%; out: Scottie Barnes, Collin Murray-Boyles, Immanuel Quickley; second night of a back-to-back; blowout risk (spread 17) (+5% on the projection) | under the minimum edge | `prop|4684272|pts|under|15.5|401910088` |
| Jeremiah Fears over 26.5 Pts & Rebs & Asts (Pinnacle -100) | Los Angeles Lakers at New Orleans Pelicans | +1.0% | typical outcome 28.1 against a line of 26.5; chance over: ours 51%, Pinnacle 47%; out: Herbert Jones; blowout risk (spread 8.5) (+2% on the projection) | under the minimum edge | `prop|5144091|pra|over|26.5|401910081` |
| Aday Mara over 6.5 Rebounds (Pinnacle -115) | Brooklyn Nets at Oklahoma City Thunder | +0.9% | typical outcome 8 against a line of 6.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|5174983|reb|over|6.5|401910082` |
| Josh Hart under 8.5 Rebounds (Pinnacle +100) | New York Knicks at Milwaukee Bucks | +0.9% | typical outcome 7.1 against a line of 8.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|3062679|reb|under|8.5|401910080` |
| Terrence Shannon Jr. under 16.5 Points (Pinnacle -118) | Minnesota Timberwolves at Los Angeles Clippers | +0.8% | typical outcome 12.1 against a line of 16.5; chance over: ours 45%, Pinnacle 49%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4432847|pts|under|16.5|401910084` |
| Tyler Herro over 29.5 Pts & Rebs & Asts (Pinnacle -112) | New York Knicks at Milwaukee Bucks | +0.7% | typical outcome 32.2 against a line of 29.5; chance over: ours 54%, Pinnacle 49%; out: Myles Turner (+3% on the projection) | under the minimum edge | `prop|4395725|pra|over|29.5|401910080` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Minnesota Timberwolves at Los Angeles Clippers | Los Angeles Clippers -1.5: Brandon Ingram (Achilles) is out for Wednesday's game against Minnesota, per NBA writer Justin Russo (ESPN feed Dec 2 14:18 MT). A 25-plus-minute regular out, s | yes: unpriced: Pinnacle has not moved since the news |
| Minnesota Timberwolves at Los Angeles Clippers | total +1: Brandon Ingram (Achilles) is out for Wednesday's game against Minnesota, per NBA writer Justin Russo (ESPN feed Dec 2 14:18 MT). A non-star regular out moves th | yes: partly priced: Pinnacle moved +0.5 of the +1 expected, +0.5 points still applied |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 222 (Brooklyn Nets at Oklahoma City Thunder) | -110 | Wagerhouse 222, Pinnacle 223 |
| Wagerhouse trailing Pinnacle | Under 221.5 (New York Knicks at Milwaukee Bucks) | -110 | Wagerhouse 221.5, Pinnacle 220.5 |
| Wagerhouse trailing Pinnacle | New York Knicks -5 (New York Knicks at Milwaukee Bucks) | -110 | Wagerhouse +5, Pinnacle +6 (home spread) |
| Wagerhouse trailing Pinnacle | Over 221 (New York Knicks at Milwaukee Bucks) | -110 | Wagerhouse 221, Pinnacle 222 |
