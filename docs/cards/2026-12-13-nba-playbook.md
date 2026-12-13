# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-15-0, +1.72 units at the grade's size (-2.50 staked), closing-line value -1.3% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 230 (-110) | New Orleans Pelicans at Sacramento Kings | +2.3% | 232.2 / 229.7 / 233.9 | under the minimum edge | `401910103|total|over` |
| San Antonio Spurs team total over 113.5 (-115) | Los Angeles Clippers at San Antonio Spurs | +1.0% | 114.8 / 113.6 / 116.6 | under the minimum edge | `401910102|team_total|home_over` |
| Over 227.5 (-110) | Houston Rockets at Chicago Bulls | +0.4% | 228.6 / 227.4 / 230.8 | under the minimum edge | `401910101|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Luke Kornet under 7.5 Points (Pinnacle -111) | Los Angeles Clippers at San Antonio Spurs | +5.3% | typical outcome 3 against a line of 7.5; chance over: ours 42%, Pinnacle 51%; out: De'Aaron Fox, Keldon Johnson (+7% on the projection) | CHECK held: Same reason as the rebounds row. Wembanyama is questionable (hip contusion, Dec 12 16:27 MT) and Fox is out (Dec 12 16:31 MT), and Kornet's points line sits well above his usual output, which fits a market pricing a real chance he starts at center. The model has him on reserve minutes. Finding the news the market is pricing is a hold, not a clear. | `prop|3064560|pts|under|7.5|401910102` |
| Luke Kornet under 6.5 Rebounds (Pinnacle -124) | Los Angeles Clippers at San Antonio Spurs | +4.8% | typical outcome 3 against a line of 6.5; chance over: ours 40%, Pinnacle 48% | CHECK held: The market knows something the model does not weigh. Victor Wembanyama is questionable with a left hip contusion (Paul Garcia, ProjectSpurs, via ESPN injury feed, Dec 12 16:27 MT), and Kornet is San Antonio's backup center. If Wembanyama sits, Kornet starts and his minutes and rebounds jump, so Pinnacle's line well above Kornet's usual output looks like it is pricing a real chance Wembanyama is out. The minutes model projects Kornet as a reserve, so the gap is the unresolved status, not a market error. I found no newer report on Wembanyama. | `prop|3064560|reb|under|6.5|401910102` |
| Zach LaVine over 14.5 Points (Pinnacle -130) | New Orleans Pelicans at Sacramento Kings | +2.1% | typical outcome 19.1 against a line of 14.5; chance over: ours 59%, Pinnacle 53%; out: Keegan Murray (+4% on the projection) | under the minimum edge | `prop|3064440|pts|over|14.5|401910103` |
| Yves Missi over 5.5 Rebounds (Pinnacle -118) | New Orleans Pelicans at Sacramento Kings | +1.1% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|5061589|reb|over|5.5|401910103` |
| Stephon Castle under 37.5 Pts & Rebs & Asts (Pinnacle -106) | Los Angeles Clippers at San Antonio Spurs | +1.0% | typical outcome 33.9 against a line of 37.5; chance over: ours 48%, Pinnacle 52%; out: De'Aaron Fox, Keldon Johnson (+7% on the projection) | under the minimum edge | `prop|4845367|pra|under|37.5|401910102` |
| Josh Giddey under 12.5 Points (Pinnacle -100) | Houston Rockets at Chicago Bulls | +0.9% | typical outcome 11 against a line of 12.5; chance over: ours 49%, Pinnacle 53%; out: Norman Powell; blowout risk (spread 10.5) (+1% on the projection) | under the minimum edge | `prop|4871145|pts|under|12.5|401910101` |
| Brook Lopez over 9.5 Points (Pinnacle -130) | Los Angeles Clippers at San Antonio Spurs | +0.6% | typical outcome 13 against a line of 9.5; chance over: ours 57%, Pinnacle 53% | under the minimum edge | `prop|3448|pts|over|9.5|401910102` |
| Stephon Castle under 22.5 Points (Pinnacle -122) | Los Angeles Clippers at San Antonio Spurs | +0.1% | typical outcome 19 against a line of 22.5; chance over: ours 45%, Pinnacle 49%; out: De'Aaron Fox, Keldon Johnson (+7% on the projection) | under the minimum edge | `prop|4845367|pts|under|22.5|401910102` |
| Isaiah Jackson under 5.5 Rebounds (Pinnacle -174) | Los Angeles Clippers at San Antonio Spurs | +0.1% | typical outcome 4 against a line of 5.5; chance over: ours 36%, Pinnacle 41% | under the minimum edge | `prop|4432170|reb|under|5.5|401910102` |
| Brandon Ingram under 5.5 Rebounds (Pinnacle -106) | Los Angeles Clippers at San Antonio Spurs | -0.1% | typical outcome 5 against a line of 5.5; chance over: ours 49%, Pinnacle 52% | under the minimum edge | `prop|3913176|reb|under|5.5|401910102` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Houston Rockets at Chicago Bulls | Chicago Bulls -1.5: Norman Powell (hamstring management) is out Sunday against the Rockets (ESPN NBA injury feed, Dec 12 13:37 MT). Rotation regular; measured regular-out 1.5 (rese | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Houston Rockets at Chicago Bulls | total +1: Norman Powell (hamstring management) ruled out Sunday (ESPN NBA injury feed, Dec 12 13:37 MT). A regular, not a star, out: about +1 on the total (research 35).  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at San Antonio Spurs | San Antonio Spurs -1.5: De'Aaron Fox (hamstring) is out Sunday against the Clippers (Paul Garcia, ProjectSpurs, via ESPN NBA injury feed, Dec 12 16:31 MT). Starting guard; measured reg | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at San Antonio Spurs | total +1: De'Aaron Fox (hamstring) ruled out Sunday (ESPN NBA injury feed, Dec 12 16:31 MT). A regular, not a star, out: about +1 on the total (research 35). Wembanyama ( | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| New Orleans Pelicans at Sacramento Kings | Sacramento Kings -1.5: Keegan Murray (ankle), questionable since Dec 12, is listed as out for Sunday's game versus New Orleans (ESPN NBA injury feed, Dec 13 14:29 MT; ESPN player page | yes: unpriced: Pinnacle has not moved since the news |
| New Orleans Pelicans at Sacramento Kings | total +1: Keegan Murray (ankle) ruled out Sunday (ESPN NBA injury feed, Dec 13 14:29 MT). A regular, not a star, out: about +1 on the total (research 35). [https://www.es | yes: unpriced: Pinnacle has not moved since the news |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | San Antonio Spurs -6.5 (Los Angeles Clippers at San Antonio Spurs) | -110 | Wagerhouse -6.5, Pinnacle -7.5 (home spread) |
