# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-9-0, -2.39 units at the grade's size (-2.82 staked), closing-line value -3.9% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Toronto Raptors team total over 110.5 (-115) | Denver Nuggets at Toronto Raptors | B | $12.5 | Toronto Raptors team total over 111 | Sun 4:00 PM | our handicap Denver Nuggets 113.5, Toronto Raptors 115.4 (market Denver Nuggets 113.4, Toronto Raptors 110.4). Blended at the playbook weight, our team total number is 112.6 against Wagerhouse's 110.5; win chance 57.2% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Los Angeles Clippers at Golden St Warriors | +5.9% | 219.4 / 215.8 / 226.0 | CHECK held: Stephen Curry (abdomen/oblique) was ruled out for the Warriors' next three games, including tonight (Anthony Slater, ESPN, feed Nov 27 17:47 MT), and Golden State is also without Butler, Porzingis and Moody; Gui Santos and the Clippers' Niederhauser are questionable. The total was posted after the Curry news, so it already assumes he sits; our box-score script likely counts his scoring. I found nothing saying the market has this wrong. | `401910059|total|over` |
| Over 205 (-110) | Orlando Magic at Detroit Pistons | +5.3% | 208.3 / 204.9 / 214.6 | CHECK held: Cade Cunningham (knee) was ruled out for tonight (Eric Vincent, ClutchPoints, feed Nov 28 17:27 MT) and Duncan Robinson is doubtful; Orlando is on the second night of a back-to-back without Banchero and Isaac, and Anthony Black and Kevin Porter Jr. sat Saturday. The total of 207 is low because the market has these. Our pace-and-efficiency script does not see who is out; I found nothing saying the market is wrong. | `401910055|total|over` |
| Utah Jazz team total over 108.5 (-115) | Phoenix Suns at Utah Jazz | +4.8% | 110.9 / 108.5 / 114.4 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401910053|team_total|home_over` |
| Over 220.5 (-110) | Minnesota Timberwolves at Sacramento Kings | +2.9% | 223.0 / 220.7 / 227.3 | under the minimum edge | `401910060|total|over` |
| Memphis Grizzlies +4.5 (-110) | Los Angeles Lakers at Memphis Grizzlies | +1.2% | 3.5 / 4.6 / 0.1 | under the minimum edge | `401910051|side|home` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ja Morant over 5.5 Assists (Pinnacle -114) | New Orleans Pelicans at Portland Trail Blazers | +2.2% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 50%; out: Damian Lillard; listed Questionable (official report); not adjusted (+6% on the projection) | under the minimum edge | `prop|4279888|ast|over|5.5|401910058` |
| Jordan Poole over 9.5 Points (Pinnacle -125) | New Orleans Pelicans at Portland Trail Blazers | +1.6% | typical outcome 13 against a line of 9.5; chance over: ours 57%, Pinnacle 52% | under the minimum edge | `prop|4277956|pts|over|9.5|401910058` |
| Ja Morant over 23.5 Pts & Rebs & Asts (Pinnacle -122) | New Orleans Pelicans at Portland Trail Blazers | +1.5% | typical outcome 27.8 against a line of 23.5; chance over: ours 56%, Pinnacle 51%; out: Damian Lillard; listed Questionable (official report); not adjusted (+4% on the projection) | under the minimum edge | `prop|4279888|pra|over|23.5|401910058` |
| Quentin Grimes over 8.5 Points (Pinnacle -130) | Los Angeles Lakers at Memphis Grizzlies | +1.5% | typical outcome 12 against a line of 8.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|4397014|pts|over|8.5|401910051` |
| Terrence Shannon Jr. under 16.5 Points (Pinnacle -123) | Minnesota Timberwolves at Sacramento Kings | +1.5% | typical outcome 13 against a line of 16.5; chance over: ours 43%, Pinnacle 48%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4432847|pts|under|16.5|401910060` |
| Keldon Johnson over 4.5 Rebounds (Pinnacle +122) | Boston Celtics at San Antonio Spurs | +1.4% | typical outcome 5 against a line of 4.5; chance over: ours 46%, Pinnacle 42%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395723|reb|over|4.5|401910052` |
| Stephon Castle over 26.5 Pts & Rebs & Asts (Pinnacle -111) | Boston Celtics at San Antonio Spurs | +1.1% | typical outcome 29.1 against a line of 26.5; chance over: ours 54%, Pinnacle 49% | under the minimum edge | `prop|4845367|pra|over|26.5|401910052` |
| Ja'Kobe Walter under 13.5 Points (Pinnacle -118) | Denver Nuggets at Toronto Raptors | +1.1% | typical outcome 10 against a line of 13.5; chance over: ours 45%, Pinnacle 49%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4684272|pts|under|13.5|401910057` |
| Kevin Huerter under 1.5 Threes Made (Pinnacle +120) | Orlando Magic at Detroit Pistons | +0.7% | typical outcome 1 against a line of 1.5; chance over: ours 54%, Pinnacle 58% | under the minimum edge | `prop|4066372|fg3m|under|1.5|401910055` |
| Zach LaVine over 16.5 Points (Pinnacle -102) | Minnesota Timberwolves at Sacramento Kings | +0.7% | typical outcome 18 against a line of 16.5; chance over: ours 51%, Pinnacle 47%; blowout risk (spread 8.5); listed Questionable (official report); not adjusted (-1% on the projection) | under the minimum edge | `prop|3064440|pts|over|16.5|401910060` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Orlando Magic at Detroit Pistons | Detroit Pistons -3.5: Cade Cunningham (knee) was ruled out for Sunday against Orlando (Eric Vincent, ClutchPoints, feed Nov 28 17:27 MT); Duncan Robinson (quadriceps) is doubtful (fe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| New Orleans Pelicans at Portland Trail Blazers | Portland Trail Blazers -2.5: Damian Lillard (calf) is out for Sunday against the Pelicans (feed Nov 28 18:08 MT) and Yang Hansen (ankle) was ruled out (feed Nov 28 18:16 MT). Ja Morant (ham | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at New York Knicks | Atlanta Hawks -1: Jock Landale (toe) was ruled out for Sunday against the Knicks (feed Nov 28 19:13 MT). Starting-caliber big, sized at the bottom of the starter range; not measu | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at Golden St Warriors | Golden St Warriors -3.5: Stephen Curry (abdomen/oblique) was ruled out for each of the Warriors' next three games (Anthony Slater, ESPN, feed Nov 27 17:47 MT); Sunday against the Clippe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Minnesota Timberwolves at Sacramento Kings | Minnesota Timberwolves -2: LaMelo Ball (ankle) is out for Sunday against the Kings (feed Nov 28 18:13 MT). Rudy Gobert (foot) is questionable and is not counted. Starter out, sized at the | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 215 (Boston Celtics at San Antonio Spurs) | -110 | Wagerhouse 215, Pinnacle 214 |
