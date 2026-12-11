# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-12-0, +0.10 units at the grade's size (-2.50 staked), closing-line value -2.7% win chance; 5 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Brooklyn Nets +1.5 (-110) | New Orleans Pelicans at Brooklyn Nets | B | tracked, not sent | Brooklyn Nets +1 | Thu 5:30 PM | our handicap New Orleans Pelicans 115.6, Brooklyn Nets 116.8 (market New Orleans Pelicans 114.3, Brooklyn Nets 114.6). Blended at the playbook weight, our side number is -0.6 against Wagerhouse's 1.5; win chance 57.2% against 52.4% needed. |
| Utah Jazz team total over 106 (-115) | Utah Jazz at Los Angeles Lakers | B | tracked, not sent | Utah Jazz team total over 108.5 | Thu 8:00 PM | our handicap Utah Jazz 112.1, Los Angeles Lakers 118.9 (market Utah Jazz 108.4, Los Angeles Lakers 114.7). Blended at the playbook weight, our team total number is 110.1 against Wagerhouse's 106; win chance 64.5% against 53.5% needed. |
| Boston Celtics team total over 105 (-115) | San Antonio Spurs at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 105.5 | Fri 6:00 PM | our handicap San Antonio Spurs 107.4, Boston Celtics 108.8 (market San Antonio Spurs 106.7, Boston Celtics 105.2). Blended at the playbook weight, our team total number is 106.9 against Wagerhouse's 105; win chance 57.1% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 217 (-110) | Minnesota Timberwolves at Sacramento Kings | +5.4% | 220.3 / 217.2 / 226.1 | CHECK held: Minnesota is thin tonight: LaMelo Ball (ankle, Dec 9 18:21 MT) and Jaylen Clark (hamstring, Dec 9 18:23 MT) are out, Joan Beringer was listed out today (Dec 10 12:51 MT), and Anthony Edwards is still out after knee surgery; Sacramento is without Zach LaVine and Ben Simmons. The market total carries those absences, and I found nothing saying it is wrong. | `401937116|total|over` |
| Over 223 (-110) | Utah Jazz at Los Angeles Lakers | +3.2% | 225.6 / 222.7 / 230.9 | CHECK held: The market knows Luka Doncic is out for the Lakers (calf, ESPN feed Dec 9 18:16 MT), Svi Mykhailiuk is out for Utah and Lauri Markkanen is questionable (hand, Dec 9 18:57 MT); the model is above a total that already prices Doncic out and Markkanen uncertain, and I found nothing saying the market is wrong. | `401937115|total|over` |
| Boston Celtics team total over 105 (-115) | San Antonio Spurs at Boston Celtics | +2.8% | 106.7 / 105.4 / 108.8 | under the minimum edge | `401909456|team_total|home_over` |
| Brooklyn Nets team total over 113 (-115) | New Orleans Pelicans at Brooklyn Nets | +2.7% | 114.7 / 113.4 / 116.8 | under the minimum edge | `401937110|team_total|home_over` |
| Dallas Mavericks team total under 115 (-115) | Portland Trail Blazers at Dallas Mavericks | +1.8% | 113.5 / 114.5 / 112.1 | under the minimum edge | `401938765|team_total|home_under` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| RJ Barrett over 15.5 Points (Pinnacle -115) | Toronto Raptors at Milwaukee Bucks | +4.5% | typical outcome 22 against a line of 15.5; chance over: ours 58%, Pinnacle 50% | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4395625|pts|over|15.5|401937112` |
| Brayden Burries over 4.5 Rebounds (Pinnacle +118) | Toronto Raptors at Milwaukee Bucks | +3.9% | typical outcome 6 against a line of 4.5; chance over: ours 50%, Pinnacle 43% | under the minimum edge | `prop|5082206|reb|over|4.5|401937112` |
| Collin Sexton under 13.5 Points (Pinnacle -127) | Utah Jazz at Los Angeles Lakers | +3.7% | typical outcome 7 against a line of 13.5; chance over: ours 40%, Pinnacle 48%; out: Luka Doncic (+5% on the projection) | under the minimum edge | `prop|4277811|pts|under|13.5|401937115` |
| RJ Barrett over 4.5 Rebounds (Pinnacle -120) | Toronto Raptors at Milwaukee Bucks | +3.1% | typical outcome 7 against a line of 4.5; chance over: ours 58%, Pinnacle 51% | under the minimum edge | `prop|4395625|reb|over|4.5|401937112` |
| Austin Reaves under 40.5 Pts & Rebs & Asts (Pinnacle -129) | Utah Jazz at Los Angeles Lakers | +2.7% | typical outcome 33 against a line of 40.5; chance over: ours 41%, Pinnacle 47%; out: Luka Doncic (+5% on the projection) | under the minimum edge | `prop|4066457|pra|under|40.5|401937115` |
| Quentin Grimes under 14.5 Points (Pinnacle +104) | Utah Jazz at Los Angeles Lakers | +2.2% | typical outcome 11 against a line of 14.5; chance over: ours 49%, Pinnacle 54%; out: Luka Doncic (+5% on the projection) | under the minimum edge | `prop|4397014|pts|under|14.5|401937115` |
| Evan Mobley over 12.5 Points (Pinnacle -105) | Cleveland Cavaliers at Miami Heat | +2.2% | typical outcome 16 against a line of 12.5; chance over: ours 53%, Pinnacle 48%; out: Meleek Thomas (+3% on the projection) | under the minimum edge | `prop|4432158|pts|over|12.5|401937111` |
| Keyonte George over 29.5 Pts & Rebs & Asts (Pinnacle +103) | Utah Jazz at Los Angeles Lakers | +1.7% | typical outcome 32.8 against a line of 29.5; chance over: ours 51%, Pinnacle 46%; out: Josh Green (+2% on the projection) | under the minimum edge | `prop|4433627|pra|over|29.5|401937115` |
| Zaccharie Risacher over 7.5 Points (Pinnacle +111) | Portland Trail Blazers at Dallas Mavericks | +1.6% | typical outcome 9 against a line of 7.5; chance over: ours 49%, Pinnacle 44% | under the minimum edge | `prop|5211175|pts|over|7.5|401938765` |
| Brook Lopez over 9.5 Points (Pinnacle -125) | Houston Rockets at Los Angeles Clippers | +1.5% | typical outcome 12 against a line of 9.5; chance over: ours 57%, Pinnacle 52% | under the minimum edge | `prop|3448|pts|over|9.5|401937117` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Toronto Raptors at Milwaukee Bucks | Toronto Raptors +1: RJ Barrett (hamstring) returns Thursday at Milwaukee after an eight-game absence, on a minutes limit with no range given (CBS Sports/RotoWire citing Justin Garc | yes: partly priced: Pinnacle moved +0.5 of the +1 expected, +0.5 points still applied |
| San Antonio Spurs at Boston Celtics | San Antonio Spurs -1.5: Tobias Harris (calf) ruled out for Friday's NBA Cup final against Boston (ESPN NBA injury feed, Dec 10 10:28 MT). Sized at the measured regular-out 1.5 (researc | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| San Antonio Spurs at Boston Celtics | total +1: Tobias Harris (calf) ruled out Friday (ESPN NBA injury feed, Dec 10 10:28 MT). A regular, not a star, out: about +1 on the total (research 35). Wembanyama (ques | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Brooklyn Nets pick (New Orleans Pelicans at Brooklyn Nets) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Over 233 (Cleveland Cavaliers at Miami Heat) | -110 | Wagerhouse 233, Pinnacle 234 |
| Wagerhouse trailing Pinnacle | Under 226.5 (Portland Trail Blazers at Dallas Mavericks) | -110 | Wagerhouse 226.5, Pinnacle 225.5 |
| Wagerhouse trailing Pinnacle | Golden St Warriors +1 (Denver Nuggets at Golden St Warriors) | -110 | Wagerhouse +1, Pinnacle -1 (home spread) |
