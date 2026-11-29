# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-9-0, -2.39 units at the grade's size (-2.82 staked), closing-line value -3.9% win chance; 3 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Toronto Raptors team total over 110.5 (-115) | Denver Nuggets at Toronto Raptors | B | $12.5 | Toronto Raptors team total over 111 | Sun 4:00 PM | our handicap Denver Nuggets 113.5, Toronto Raptors 115.4 (market Denver Nuggets 113.4, Toronto Raptors 110.4). Blended at the playbook weight, our team total number is 112.6 against Wagerhouse's 110.5; win chance 57.2% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Detroit Pistons team total over 104.5 (-115) | Orlando Magic at Detroit Pistons | +6.8% | 107.6 / 104.8 / 111.8 | CHECK held: Detroit is without Cade Cunningham (knee, ruled out, Eric Vincent, ClutchPoints, feed Nov 28 17:27 MT), Jalen Duren (hamstring), Ebuka Okorie and Taurean Prince, and Duncan Robinson is doubtful (feed Nov 28 17:31 MT); the market's low Detroit number has all of that, and our box-score script does not see who is out. The only fresh news, Paolo Banchero and Anthony Black coming off Orlando's official report on Nov 29, makes Orlando's defense stronger, which points against this over, not for it. I found nothing saying the market has Detroit's scoring wrong. | `401910055|team_total|home_over` |
| Over 215.5 (-110) | Los Angeles Clippers at Golden St Warriors | +6.4% | 219.6 / 216.2 / 226.0 | CHECK held: Stephen Curry (abdomen/oblique) was ruled out for the Warriors' next three games, including tonight (Anthony Slater, ESPN, feed Nov 27 17:47 MT), and Golden State is also without Butler, Porzingis and Moody; Gui Santos and the Clippers' Niederhauser are questionable. The total was posted after the Curry news, so it already assumes he sits; our box-score script likely counts his scoring. I found nothing saying the market has this wrong. | `401910059|total|over` |
| Over 220 (-110) | Minnesota Timberwolves at Sacramento Kings | +4.5% | 223.1 / 220.8 / 227.3 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910060|total|over` |
| Toronto Raptors team total over 111 (-115) | Denver Nuggets at Toronto Raptors | +2.6% | 112.7 / 110.9 / 115.4 | under the minimum edge | `401910057|team_total|home_over` |
| New York Knicks -5.5 (-110) | Atlanta Hawks at New York Knicks | +0.9% | -6.4 / -5.6 / -9.0 | under the minimum edge | `401910056|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Terrence Shannon Jr. under 16.5 Points (Pinnacle +107) | Minnesota Timberwolves at Sacramento Kings | +3.6% | typical outcome 13 against a line of 16.5; chance over: ours 48%, Pinnacle 55%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4432847|pts|under|16.5|401910060` |
| OG Anunoby over 20.5 Pts & Rebs & Asts (Pinnacle -124) | Atlanta Hawks at New York Knicks | +2.3% | typical outcome 25.9 against a line of 20.5; chance over: ours 58%, Pinnacle 52%; out: Josh Hart (+6% on the projection) | under the minimum edge | `prop|3934719|pra|over|20.5|401910056` |
| Keegan Murray under 1.5 Threes Made (Pinnacle +106) | Minnesota Timberwolves at Sacramento Kings | +1.3% | typical outcome 1 against a line of 1.5; chance over: ours 50%, Pinnacle 55%; blowout risk (spread 9.5) (-2% on the projection) | under the minimum edge | `prop|4594327|fg3m|under|1.5|401910060` |
| OG Anunoby over 14.5 Points (Pinnacle -104) | Atlanta Hawks at New York Knicks | +1.2% | typical outcome 17.9 against a line of 14.5; chance over: ours 52%, Pinnacle 48%; out: Josh Hart (+6% on the projection) | under the minimum edge | `prop|3934719|pts|over|14.5|401910056` |
| Franz Wagner under 23.5 Points (Pinnacle -115) | Orlando Magic at Detroit Pistons | +1.1% | typical outcome 20 against a line of 23.5; chance over: ours 45%, Pinnacle 50%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4566434|pts|under|23.5|401910055` |
| Kevin Huerter under 1.5 Threes Made (Pinnacle +115) | Orlando Magic at Detroit Pistons | +0.1% | typical outcome 1 against a line of 1.5; chance over: ours 53%, Pinnacle 57% | under the minimum edge | `prop|4066372|fg3m|under|1.5|401910055` |
| Daniss Jenkins under 6.5 Assists (Pinnacle -130) | Orlando Magic at Detroit Pistons | +0.1% | typical outcome 5 against a line of 6.5; chance over: ours 43%, Pinnacle 47%; out: Cade Cunningham (+7% on the projection) | under the minimum edge | `prop|5107199|ast|under|6.5|401910055` |
| Aaron Wiggins over 2.5 Threes Made (Pinnacle +162) | Atlanta Hawks at New York Knicks | +0.1% | typical outcome 2 against a line of 2.5; chance over: ours 38%, Pinnacle 36% | under the minimum edge | `prop|4397183|fg3m|over|2.5|401910056` |
| Terrence Shannon Jr. under 3.5 Rebounds (Pinnacle +116) | Minnesota Timberwolves at Sacramento Kings | +0.1% | typical outcome 3 against a line of 3.5; chance over: ours 54%, Pinnacle 57% | under the minimum edge | `prop|4432847|reb|under|3.5|401910060` |
| Jalen Suggs under 10.5 Points (Pinnacle -113) | Orlando Magic at Detroit Pistons | -0.0% | typical outcome 8 against a line of 10.5; chance over: ours 47%, Pinnacle 50%; second night of a back-to-back (-3% on the projection) | under the minimum edge | `prop|4432165|pts|under|10.5|401910055` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| New Orleans Pelicans at Portland Trail Blazers | Portland Trail Blazers -2.5: Damian Lillard (calf) is out for Sunday against the Pelicans (feed Nov 28 18:08 MT) and Yang Hansen (ankle) was ruled out (feed Nov 28 18:16 MT). Ja Morant (ham | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Orlando Magic at Detroit Pistons | Detroit Pistons -3.5: Cade Cunningham (knee) was ruled out for Sunday against Orlando (Eric Vincent, ClutchPoints, feed Nov 28 17:27 MT); Duncan Robinson (quadriceps) is doubtful (fe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Orlando Magic at Detroit Pistons | Orlando Magic +2.5: Paolo Banchero (right high ankle sprain, out since late October) and Anthony Black (back soreness, sat Saturday at Washington) came off the official NBA injury  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at New York Knicks | Atlanta Hawks -1: Jock Landale (toe) was ruled out for Sunday against the Knicks (feed Nov 28 19:13 MT). Starting-caliber big, sized at the bottom of the starter range; not measu | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at Golden St Warriors | Golden St Warriors -3.5: Stephen Curry (abdomen/oblique) was ruled out for each of the Warriors' next three games (Anthony Slater, ESPN, feed Nov 27 17:47 MT); Sunday against the Clippe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Minnesota Timberwolves at Sacramento Kings | Minnesota Timberwolves -2: LaMelo Ball (ankle) is out for Sunday against the Kings (feed Nov 28 18:13 MT). Rudy Gobert (foot) is questionable and is not counted. Starter out, sized at the | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 215.5 (Los Angeles Clippers at Golden St Warriors) | -110 | Wagerhouse 215.5, Pinnacle 216.5 |
