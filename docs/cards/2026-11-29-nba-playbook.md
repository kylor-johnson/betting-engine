# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 5-9-0, -1.94 units at the grade's size (-2.37 staked), closing-line value -3.6% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Los Angeles Clippers at Golden St Warriors | +6.4% | 219.6 / 216.2 / 226.0 | CHECK held: Stephen Curry (abdomen/oblique) was ruled out for the Warriors' next three games, including tonight (Anthony Slater, ESPN, feed Nov 27 17:47 MT), and Golden State is also without Butler, Porzingis and Moody; Gui Santos is questionable, and the Clippers' Yanic Konan Niederhauser was ruled out (Ohm Youngmisuk, ESPN, feed Nov 29 14:02 MT). The total was posted after the Curry news, so it already assumes he sits; our box-score script likely counts his scoring. I found nothing saying the market has this wrong. | `401910059|total|over` |
| Over 220 (-110) | Minnesota Timberwolves at Sacramento Kings | +4.4% | 223.0 / 220.7 / 227.3 | CHECK held: Sacramento ruled out Zach LaVine (knee) at 12:50 MT today (ESPN feed), on top of Ben Simmons and Maxime Raynaud; Minnesota is without Anthony Edwards, LaMelo Ball (feed Nov 28 18:13 MT), Donte DiVincenzo and Jaylen Clark, and Rudy Gobert is questionable. Our pace-and-efficiency script does not see that two teams' lead scorers are out, which is why it sits above the market's 220.5. I found nothing saying the market has this total wrong. | `401910060|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Terrence Shannon Jr. under 16.5 Points (Pinnacle +107) | Minnesota Timberwolves at Sacramento Kings | +3.4% | typical outcome 13 against a line of 16.5; chance over: ours 48%, Pinnacle 55%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4432847|pts|under|16.5|401910060` |
| Keegan Murray under 1.5 Threes Made (Pinnacle +106) | Minnesota Timberwolves at Sacramento Kings | +1.5% | typical outcome 1 against a line of 1.5; chance over: ours 50%, Pinnacle 55%; blowout risk (spread 9.5) (-2% on the projection) | under the minimum edge | `prop|4594327|fg3m|under|1.5|401910060` |
| Terrence Shannon Jr. under 3.5 Rebounds (Pinnacle +116) | Minnesota Timberwolves at Sacramento Kings | +0.1% | typical outcome 3 against a line of 3.5; chance over: ours 54%, Pinnacle 57% | under the minimum edge | `prop|4432847|reb|under|3.5|401910060` |
| Rudy Gobert under 9.5 Points (Pinnacle -110) | Minnesota Timberwolves at Sacramento Kings | -0.3% | typical outcome 8 against a line of 9.5; chance over: ours 48%, Pinnacle 51%; out: LaMelo Ball; blowout risk (spread 9.5); listed Questionable (official report); not adjusted (+2% on the projection) | under the minimum edge | `prop|3032976|pts|under|9.5|401910060` |
| Ayo Dosunmu under 30.5 Pts & Rebs & Asts (Pinnacle -113) | Minnesota Timberwolves at Sacramento Kings | -0.8% | typical outcome 27.8 against a line of 30.5; chance over: ours 48%, Pinnacle 50%; out: LaMelo Ball; blowout risk (spread 9.5) (+2% on the projection) | under the minimum edge | `prop|4397002|pra|under|30.5|401910060` |
| Darius Acuff over 6.5 Assists (Pinnacle -112) | Minnesota Timberwolves at Sacramento Kings | -0.9% | typical outcome 7 against a line of 6.5; chance over: ours 52%, Pinnacle 49%; out: Zach LaVine; blowout risk (spread 9.5) (+3% on the projection) | under the minimum edge | `prop|5142620|ast|over|6.5|401910060` |
| Bones Hyland under 2.5 Threes Made (Pinnacle -115) | Minnesota Timberwolves at Sacramento Kings | -0.9% | typical outcome 2 against a line of 2.5; chance over: ours 47%, Pinnacle 50% | under the minimum edge | `prop|4592492|fg3m|under|2.5|401910060` |
| Domantas Sabonis over 4.5 Assists (Pinnacle -140) | Minnesota Timberwolves at Sacramento Kings | -1.0% | typical outcome 5 against a line of 4.5; chance over: ours 57%, Pinnacle 55%; out: Zach LaVine; blowout risk (spread 9.5) (+3% on the projection) | under the minimum edge | `prop|3155942|ast|over|4.5|401910060` |
| Ayo Dosunmu under 5.5 Assists (Pinnacle -169) | Minnesota Timberwolves at Sacramento Kings | -1.0% | typical outcome 4 against a line of 5.5; chance over: ours 38%, Pinnacle 41%; out: LaMelo Ball; blowout risk (spread 9.5) (+4% on the projection) | under the minimum edge | `prop|4397002|ast|under|5.5|401910060` |
| Bones Hyland under 14.5 Points (Pinnacle -124) | Minnesota Timberwolves at Sacramento Kings | -1.0% | typical outcome 12 against a line of 14.5; chance over: ours 46%, Pinnacle 48%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4592492|pts|under|14.5|401910060` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Los Angeles Clippers at Golden St Warriors | Golden St Warriors -3.5: Stephen Curry (abdomen/oblique) was ruled out for each of the Warriors' next three games (Anthony Slater, ESPN, feed Nov 27 17:47 MT); Sunday against the Clippe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Minnesota Timberwolves at Sacramento Kings | Minnesota Timberwolves -2: LaMelo Ball (ankle) is out for Sunday against the Kings (feed Nov 28 18:13 MT). Rudy Gobert (foot) is questionable and is not counted. Starter out, sized at the | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Minnesota Timberwolves at Sacramento Kings | Sacramento Kings -1.5: Zach LaVine (knee), questionable earlier, was ruled out for Sunday against Minnesota (ESPN feed Nov 29 12:50 MT; Questionable to Out on the official report). St | yes: partly priced: Pinnacle moved +1 of the +1.5 expected, -0.5 points still applied |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 215.5 (Los Angeles Clippers at Golden St Warriors) | -110 | Wagerhouse 215.5, Pinnacle 216.5 |
