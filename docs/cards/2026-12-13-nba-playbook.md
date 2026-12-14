# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 20-15-0, +1.72 units at the grade's size (-2.50 staked), closing-line value -1.3% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Sacramento Kings team total over 112.5 (-115) | New Orleans Pelicans at Sacramento Kings | B | tracked, not sent | Sacramento Kings team total over 113.5 | Sun 7:00 PM | our handicap New Orleans Pelicans 117.5, Sacramento Kings 116.4 (market New Orleans Pelicans 117.8, Sacramento Kings 113.0). Blended at the playbook weight, our team total number is 115.0 against Wagerhouse's 112.5; win chance 58.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 219.5 (-110) | Los Angeles Clippers at San Antonio Spurs | +0.5% | 220.7 / 219.2 / 223.4 | under the minimum edge | `401910102|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Victor Wembanyama over 47.5 Pts & Rebs & Asts (Pinnacle -113) | Los Angeles Clippers at San Antonio Spurs | +3.3% | typical outcome 54.4 against a line of 47.5; chance over: ours 56%, Pinnacle 50%; out: De'Aaron Fox, Dylan Harper, Keldon Johnson (+13% on the projection) | under the minimum edge | `prop|5104157|pra|over|47.5|401910102` |
| Zach LaVine over 14.5 Points (Pinnacle -130) | New Orleans Pelicans at Sacramento Kings | +2.3% | typical outcome 19.2 against a line of 14.5; chance over: ours 59%, Pinnacle 53%; out: Keegan Murray (+4% on the projection) | under the minimum edge | `prop|3064440|pts|over|14.5|401910103` |
| Victor Wembanyama over 31.5 Points (Pinnacle -115) | Los Angeles Clippers at San Antonio Spurs | +1.3% | typical outcome 35.8 against a line of 31.5; chance over: ours 55%, Pinnacle 50%; out: De'Aaron Fox, Dylan Harper, Keldon Johnson (+13% on the projection) | under the minimum edge | `prop|5104157|pts|over|31.5|401910102` |
| Yves Missi over 5.5 Rebounds (Pinnacle -118) | New Orleans Pelicans at Sacramento Kings | +1.1% | typical outcome 7 against a line of 5.5; chance over: ours 55%, Pinnacle 51% | under the minimum edge | `prop|5061589|reb|over|5.5|401910103` |
| Rui Hachimura over 5.5 Rebounds (Pinnacle +123) | Los Angeles Clippers at San Antonio Spurs | +0.7% | typical outcome 6 against a line of 5.5; chance over: ours 46%, Pinnacle 42% | under the minimum edge | `prop|4066648|reb|over|5.5|401910102` |
| Brandon Ingram under 5.5 Rebounds (Pinnacle -106) | Los Angeles Clippers at San Antonio Spurs | +0.1% | typical outcome 5 against a line of 5.5; chance over: ours 48%, Pinnacle 52% | under the minimum edge | `prop|3913176|reb|under|5.5|401910102` |
| Stephon Castle over 2.5 Threes Made (Pinnacle +137) | Los Angeles Clippers at San Antonio Spurs | -0.1% | typical outcome 2 against a line of 2.5; chance over: ours 42%, Pinnacle 39% | under the minimum edge | `prop|4845367|fg3m|over|2.5|401910102` |
| Brandon Ingram under 20.5 Points (Pinnacle -126) | Los Angeles Clippers at San Antonio Spurs | -0.2% | typical outcome 17.1 against a line of 20.5; chance over: ours 44%, Pinnacle 48% | under the minimum edge | `prop|3913176|pts|under|20.5|401910102` |
| Brook Lopez over 9.5 Points (Pinnacle -130) | Los Angeles Clippers at San Antonio Spurs | -0.2% | typical outcome 12 against a line of 9.5; chance over: ours 56%, Pinnacle 53% | under the minimum edge | `prop|3448|pts|over|9.5|401910102` |
| Brook Lopez over 1.5 Threes Made (Pinnacle +126) | Los Angeles Clippers at San Antonio Spurs | -0.3% | typical outcome 1 against a line of 1.5; chance over: ours 44%, Pinnacle 41% | under the minimum edge | `prop|3448|fg3m|over|1.5|401910102` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Los Angeles Clippers at San Antonio Spurs | San Antonio Spurs -1.5: De'Aaron Fox (hamstring) is out Sunday against the Clippers (Paul Garcia, ProjectSpurs, via ESPN NBA injury feed, Dec 12 16:31 MT). Starting guard; measured reg | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Los Angeles Clippers at San Antonio Spurs | total +1: De'Aaron Fox (hamstring) ruled out Sunday (ESPN NBA injury feed, Dec 12 16:31 MT). A regular, not a star, out: about +1 on the total (research 35). Wembanyama ( | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| New Orleans Pelicans at Sacramento Kings | total +1: Keegan Murray (ankle) ruled out Sunday (ESPN NBA injury feed, Dec 13 14:29 MT). A regular, not a star, out: about +1 on the total (research 35). [https://www.es | yes: unpriced: Pinnacle has not moved since the news |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | San Antonio Spurs -6.5 (Los Angeles Clippers at San Antonio Spurs) | -110 | Wagerhouse -6.5, Pinnacle -7.5 (home spread) |
