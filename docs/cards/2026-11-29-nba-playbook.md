# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 4-9-0, -2.39 units at the grade's size (-2.82 staked), closing-line value -3.9% win chance; 3 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Miami Heat +1 (-110) | Miami Heat at Cleveland Cavaliers | B | $12.5 | Miami Heat +0.5 | Sun 1:30 PM | our handicap Miami Heat 119.7, Cleveland Cavaliers 118.0 (market Miami Heat 120.5, Cleveland Cavaliers 120.0). Blended at the playbook weight, our side number is 0.8 against Wagerhouse's -1; win chance 56.0% against 52.4% needed. |
| Phoenix Suns team total over 113 (-115) | Phoenix Suns at Utah Jazz | B | $12.5 | Phoenix Suns team total over 113 | Sun 3:00 PM | our handicap Phoenix Suns 117.5, Utah Jazz 114.4 (market Phoenix Suns 112.9, Utah Jazz 108.4). Blended at the playbook weight, our team total number is 114.9 against Wagerhouse's 113; win chance 56.8% against 53.5% needed. |
| Toronto Raptors team total over 110.5 (-115) | Denver Nuggets at Toronto Raptors | B | $12.5 | Toronto Raptors team total over 111 | Sun 4:00 PM | our handicap Denver Nuggets 113.5, Toronto Raptors 115.4 (market Denver Nuggets 113.4, Toronto Raptors 110.4). Blended at the playbook weight, our team total number is 112.6 against Wagerhouse's 110.5; win chance 57.2% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Los Angeles Clippers at Golden St Warriors | +6.6% | 219.7 / 216.3 / 226.0 | CHECK held: Stephen Curry (abdomen/oblique) was ruled out for the Warriors' next three games, including tonight (Anthony Slater, ESPN, feed Nov 27 17:47 MT), and Golden State is also without Butler, Porzingis and Moody; Gui Santos and the Clippers' Niederhauser are questionable. The total was posted after the Curry news, so it already assumes he sits; our box-score script likely counts his scoring. I found nothing saying the market has this wrong. | `401910059|total|over` |
| Over 222 (-110) | Phoenix Suns at Utah Jazz | +6.1% | 225.8 / 222.5 / 231.9 | CHECK held: Utah is without Lauri Markkanen (hand, out since Nov 11) and Jaren Jackson Jr. (knee), and Mo Bamba and Svi Mykhailiuk are questionable (feed Nov 28 about 17:00 MT); Phoenix is without Mark Williams. These are long-known absences the market has had for weeks. I found no fresh news, minutes limit or return that the market has missed, so the gap looks like our script, not the market. | `401910053|total|over` |
| Over 205 (-110) | Orlando Magic at Detroit Pistons | +5.6% | 208.4 / 205.1 / 214.6 | CHECK held: Cade Cunningham (knee) was ruled out for tonight (Eric Vincent, ClutchPoints, feed Nov 28 17:27 MT) and Duncan Robinson is doubtful; Orlando is on the second night of a back-to-back without Banchero and Isaac, and Anthony Black and Kevin Porter Jr. sat Saturday. The total of 207 is low because the market has these. Our pace-and-efficiency script does not see who is out; I found nothing saying the market is wrong. | `401910055|total|over` |
| Over 220.5 (-110) | Minnesota Timberwolves at Sacramento Kings | +2.9% | 223.0 / 220.7 / 227.3 | under the minimum edge | `401910060|total|over` |
| Cleveland Cavaliers team total under 121 (-115) | Miami Heat at Cleveland Cavaliers | +1.7% | 119.6 / 120.6 / 118.0 | under the minimum edge | `401910054|team_total|home_under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ja Morant over 23.5 Pts & Rebs & Asts (Pinnacle +115) | New Orleans Pelicans at Portland Trail Blazers | +4.1% | typical outcome 27.9 against a line of 23.5; chance over: ours 51%, Pinnacle 43%; out: Damian Lillard; listed Questionable (official report); not adjusted (+4% on the projection) | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4279888|pra|over|23.5|401910058` |
| Ja Morant over 5.5 Assists (Pinnacle -110) | New Orleans Pelicans at Portland Trail Blazers | +2.5% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 49%; out: Damian Lillard; listed Questionable (official report); not adjusted (+6% on the projection) | under the minimum edge | `prop|4279888|ast|over|5.5|401910058` |
| Ja Morant over 15.5 Points (Pinnacle +125) | New Orleans Pelicans at Portland Trail Blazers | +2.2% | typical outcome 17.1 against a line of 15.5; chance over: ours 47%, Pinnacle 42%; out: Damian Lillard; listed Questionable (official report); not adjusted (+4% on the projection) | under the minimum edge | `prop|4279888|pts|over|15.5|401910058` |
| Jordan Poole over 9.5 Points (Pinnacle -123) | New Orleans Pelicans at Portland Trail Blazers | +1.6% | typical outcome 13 against a line of 9.5; chance over: ours 57%, Pinnacle 52% | under the minimum edge | `prop|4277956|pts|over|9.5|401910058` |
| Keldon Johnson over 4.5 Rebounds (Pinnacle +122) | Boston Celtics at San Antonio Spurs | +1.5% | typical outcome 5 against a line of 4.5; chance over: ours 47%, Pinnacle 42%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395723|reb|over|4.5|401910052` |
| Terrence Shannon Jr. under 16.5 Points (Pinnacle -123) | Minnesota Timberwolves at Sacramento Kings | +1.5% | typical outcome 13 against a line of 16.5; chance over: ours 43%, Pinnacle 48%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4432847|pts|under|16.5|401910060` |
| Quentin Grimes over 8.5 Points (Pinnacle -130) | Los Angeles Lakers at Memphis Grizzlies | +1.3% | typical outcome 12.1 against a line of 8.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|4397014|pts|over|8.5|401910051` |
| Stephon Castle over 26.5 Pts & Rebs & Asts (Pinnacle -112) | Boston Celtics at San Antonio Spurs | +1.1% | typical outcome 29.1 against a line of 26.5; chance over: ours 54%, Pinnacle 49% | under the minimum edge | `prop|4845367|pra|over|26.5|401910052` |
| Ja'Kobe Walter under 13.5 Points (Pinnacle -118) | Denver Nuggets at Toronto Raptors | +1.1% | typical outcome 10 against a line of 13.5; chance over: ours 45%, Pinnacle 49%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4684272|pts|under|13.5|401910057` |
| De'Aaron Fox under 12.5 Points (Pinnacle -112) | Boston Celtics at San Antonio Spurs | +0.6% | typical outcome 10 against a line of 12.5; chance over: ours 47%, Pinnacle 51% | under the minimum edge | `prop|4066259|pts|under|12.5|401910052` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Orlando Magic at Detroit Pistons | Detroit Pistons -3.5: Cade Cunningham (knee) was ruled out for Sunday against Orlando (Eric Vincent, ClutchPoints, feed Nov 28 17:27 MT); Duncan Robinson (quadriceps) is doubtful (fe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Orlando Magic at Detroit Pistons | Orlando Magic +2.5: Paolo Banchero (right high ankle sprain, out since late October) and Anthony Black (back soreness, sat Saturday at Washington) came off the official NBA injury  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| New Orleans Pelicans at Portland Trail Blazers | Portland Trail Blazers -2.5: Damian Lillard (calf) is out for Sunday against the Pelicans (feed Nov 28 18:08 MT) and Yang Hansen (ankle) was ruled out (feed Nov 28 18:16 MT). Ja Morant (ham | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at New York Knicks | Atlanta Hawks -1: Jock Landale (toe) was ruled out for Sunday against the Knicks (feed Nov 28 19:13 MT). Starting-caliber big, sized at the bottom of the starter range; not measu | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at Golden St Warriors | Golden St Warriors -3.5: Stephen Curry (abdomen/oblique) was ruled out for each of the Warriors' next three games (Anthony Slater, ESPN, feed Nov 27 17:47 MT); Sunday against the Clippe | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Minnesota Timberwolves at Sacramento Kings | Minnesota Timberwolves -2: LaMelo Ball (ankle) is out for Sunday against the Kings (feed Nov 28 18:13 MT). Rudy Gobert (foot) is questionable and is not counted. Starter out, sized at the | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Miami Heat +1 (Miami Heat at Cleveland Cavaliers) | -110 | Wagerhouse -1, Pinnacle +1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 240.5 (Miami Heat at Cleveland Cavaliers) | -110 | Wagerhouse 240.5, Pinnacle 241.5 |
| Wagerhouse trailing Pinnacle | Under 215 (Boston Celtics at San Antonio Spurs) | -110 | Wagerhouse 215, Pinnacle 214 |
| Wagerhouse trailing Pinnacle | Over 215.5 (Los Angeles Clippers at Golden St Warriors) | -110 | Wagerhouse 215.5, Pinnacle 216.5 |
