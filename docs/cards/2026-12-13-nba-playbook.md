# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-15-0, +1.72 units at the grade's size (-2.50 staked), closing-line value -1.3% win chance; 1 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Detroit Pistons team total over 108.5 (-115) | Detroit Pistons at Indiana Pacers | B | tracked, not sent | Detroit Pistons team total over 108.5 | Sun 3:00 PM | our handicap Detroit Pistons 112.6, Indiana Pacers 110.5 (market Detroit Pistons 108.3, Indiana Pacers 109.8). Blended at the playbook weight, our team total number is 110.4 against Wagerhouse's 108.5; win chance 56.6% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Brooklyn Nets +8.5 (-110) | Boston Celtics at Brooklyn Nets | +2.2% | 7.1 / 8.4 / 9.0 | under the minimum edge | `401910098|side|home` |
| Toronto Raptors team total over 108 (-115) | Toronto Raptors at Oklahoma City Thunder | +2.0% | 109.7 / 108.2 / 111.9 | under the minimum edge | `401910099|team_total|away_over` |
| Detroit Pistons team total over 108.5 (-115) | Detroit Pistons at Indiana Pacers | +1.8% | 110.0 / 108.2 / 112.6 | under the minimum edge | `401910100|team_total|away_over` |
| Sacramento Kings team total over 113 (-115) | New Orleans Pelicans at Sacramento Kings | +1.0% | 114.2 / 112.8 / 116.4 | under the minimum edge | `401910103|team_total|home_over` |
| Over 227 (-110) | Houston Rockets at Chicago Bulls | +1.0% | 228.4 / 227.1 / 230.8 | under the minimum edge | `401910101|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Luke Kornet under 6.5 Rebounds (Pinnacle -109) | Los Angeles Clippers at San Antonio Spurs | +5.8% | typical outcome 3 against a line of 6.5; chance over: ours 42%, Pinnacle 51% | CHECK held: The market knows something the model does not weigh. Victor Wembanyama is questionable with a left hip contusion (Paul Garcia, ProjectSpurs, via ESPN injury feed, Dec 12 16:27 MT), and Kornet is San Antonio's backup center. If Wembanyama sits, Kornet starts and his minutes and rebounds jump, so Pinnacle's line well above Kornet's usual output looks like it is pricing a real chance Wembanyama is out. The minutes model projects Kornet as a reserve, so the gap is the unresolved status, not a market error. I found no newer report on Wembanyama. | `prop|3064560|reb|under|6.5|401910102` |
| Luke Kornet under 7.5 Points (Pinnacle -111) | Los Angeles Clippers at San Antonio Spurs | +5.4% | typical outcome 3 against a line of 7.5; chance over: ours 42%, Pinnacle 51%; out: Keldon Johnson, De'Aaron Fox (+7% on the projection) | CHECK held: Same reason as the rebounds row. Wembanyama is questionable (hip contusion, Dec 12 16:27 MT) and Fox is out (Dec 12 16:31 MT), and Kornet's points line sits well above his usual output, which fits a market pricing a real chance he starts at center. The model has him on reserve minutes. Finding the news the market is pricing is a hold, not a clear. | `prop|3064560|pts|under|7.5|401910102` |
| Scottie Barnes over 25.5 Points (Pinnacle +105) | Toronto Raptors at Oklahoma City Thunder | +2.3% | typical outcome 28.5 against a line of 25.5; chance over: ours 51%, Pinnacle 46% | under the minimum edge | `prop|4433134|pts|over|25.5|401910099` |
| Tyrese Haliburton over 14.5 Points (Pinnacle -125) | Detroit Pistons at Indiana Pacers | +2.1% | typical outcome 18.1 against a line of 14.5; chance over: ours 58%, Pinnacle 52%; out: Quenton Jackson; listed Questionable (official report); not adjusted (+2% on the projection) | under the minimum edge | `prop|4396993|pts|over|14.5|401910100` |
| Zach LaVine over 14.5 Points (Pinnacle -134) | New Orleans Pelicans at Sacramento Kings | +1.5% | typical outcome 19 against a line of 14.5; chance over: ours 59%, Pinnacle 54% | under the minimum edge | `prop|3064440|pts|over|14.5|401910103` |
| Kenrich Williams over 1.5 Threes Made (Pinnacle +140) | Toronto Raptors at Oklahoma City Thunder | +1.4% | typical outcome 2 against a line of 1.5; chance over: ours 43%, Pinnacle 39% | under the minimum edge | `prop|3133626|fg3m|over|1.5|401910099` |
| Scottie Barnes over 37.5 Pts & Rebs & Asts (Pinnacle -118) | Toronto Raptors at Oklahoma City Thunder | +1.1% | typical outcome 41.5 against a line of 37.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|4433134|pra|over|37.5|401910099` |
| Josh Giddey under 12.5 Points (Pinnacle -100) | Houston Rockets at Chicago Bulls | +1.1% | typical outcome 10 against a line of 12.5; chance over: ours 49%, Pinnacle 53%; out: Norman Powell; blowout risk (spread 10.5) (+1% on the projection) | under the minimum edge | `prop|4871145|pts|under|12.5|401910101` |
| RJ Barrett over 3.5 Assists (Pinnacle +116) | Toronto Raptors at Oklahoma City Thunder | +1.1% | typical outcome 4 against a line of 3.5; chance over: ours 47%, Pinnacle 43% | under the minimum edge | `prop|4395625|ast|over|3.5|401910099` |
| Yves Missi over 5.5 Rebounds (Pinnacle -118) | New Orleans Pelicans at Sacramento Kings | +1.0% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|5061589|reb|over|5.5|401910103` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Boston Celtics at Brooklyn Nets | Boston Celtics -1.5: Payton Pritchard (personal) is listed as out for Sunday's game at Brooklyn (official NBA injury report, via ESPN NBA injury feed, Dec 13 08:25 MT; ESPN player p | yes: unpriced: Pinnacle has not moved since the news |
| Boston Celtics at Brooklyn Nets | total +1: Payton Pritchard (personal) ruled out Sunday (official NBA injury report, via ESPN NBA injury feed, Dec 13 08:25 MT). A regular, not a star, out: about +1 on th | NO: priced: Pinnacle moved +1 since the news |
| Detroit Pistons at Indiana Pacers | Detroit Pistons -1.5: Jalen Duren (ankle) won't play Sunday against the Pacers (ESPN NBA injury feed, Dec 12 14:40 MT). Starting center; measured regular-out 1.5 (research 35). Cade  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Detroit Pistons at Indiana Pacers | total +1: Jalen Duren (ankle) ruled out Sunday (ESPN NBA injury feed, Dec 12 14:40 MT). A regular, not a star, out: about +1 on the total (research 35). Tyrese Haliburton | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Houston Rockets at Chicago Bulls | Chicago Bulls -1.5: Norman Powell (hamstring management) is out Sunday against the Rockets (ESPN NBA injury feed, Dec 12 13:37 MT). Rotation regular; measured regular-out 1.5 (rese | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Houston Rockets at Chicago Bulls | total +1: Norman Powell (hamstring management) ruled out Sunday (ESPN NBA injury feed, Dec 12 13:37 MT). A regular, not a star, out: about +1 on the total (research 35).  | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at San Antonio Spurs | San Antonio Spurs -1.5: De'Aaron Fox (hamstring) is out Sunday against the Clippers (Paul Garcia, ProjectSpurs, via ESPN NBA injury feed, Dec 12 16:31 MT). Starting guard; measured reg | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at San Antonio Spurs | total +1: De'Aaron Fox (hamstring) ruled out Sunday (ESPN NBA injury feed, Dec 12 16:31 MT). A regular, not a star, out: about +1 on the total (research 35). Wembanyama ( | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
