# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 13-12-0, +0.10 units at the grade's size (-2.50 staked), closing-line value -2.7% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Over 207.5 (-110) | New York Knicks at Charlotte Hornets | B | tracked, not sent | Over 208 | Thu 5:00 PM | our handicap New York Knicks 107.9, Charlotte Hornets 105.6 (market New York Knicks 106.6, Charlotte Hornets 101.8). Blended at the playbook weight, our total number is 210.2 against Wagerhouse's 207.5; win chance 55.8% against 52.4% needed. |
| Detroit Pistons team total over 104.5 (-115) | Detroit Pistons at Philadelphia 76ers | B | tracked, not sent | Detroit Pistons team total over 105 | Thu 5:00 PM | our handicap Detroit Pistons 109.6, Philadelphia 76ers 107.7 (market Detroit Pistons 104.5, Philadelphia 76ers 109.2). Blended at the playbook weight, our team total number is 106.7 against Wagerhouse's 104.5; win chance 57.5% against 53.5% needed. |
| Utah Jazz team total over 106 (-115) | Utah Jazz at Los Angeles Lakers | B | tracked, not sent | Utah Jazz team total over 108.5 | Thu 8:00 PM | our handicap Utah Jazz 112.1, Los Angeles Lakers 118.9 (market Utah Jazz 108.4, Los Angeles Lakers 114.7). Blended at the playbook weight, our team total number is 110.1 against Wagerhouse's 106; win chance 64.5% against 53.5% needed. |
| Boston Celtics team total over 105 (-115) | San Antonio Spurs at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 105.5 | Fri 6:00 PM | our handicap San Antonio Spurs 107.4, Boston Celtics 108.8 (market San Antonio Spurs 106.7, Boston Celtics 105.2). Blended at the playbook weight, our team total number is 106.9 against Wagerhouse's 105; win chance 57.1% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 216.5 (-110) | Minnesota Timberwolves at Sacramento Kings | +5.9% | 220.2 / 217.0 / 226.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937116|total|over` |
| Over 223 (-110) | Utah Jazz at Los Angeles Lakers | +3.4% | 225.7 / 222.8 / 230.9 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401937115|total|over` |
| Phoenix Suns +4 (-110) | Oklahoma City Thunder at Phoenix Suns | +1.9% | 2.7 / 3.6 / 0.1 | under the minimum edge | `401937113|side|home` |
| Under 233 (-110) | Denver Nuggets at Golden St Warriors | +1.5% | 231.4 / 233.1 / 228.2 | under the minimum edge | `401937114|total|under` |
| Over 208 (-110) | New York Knicks at Charlotte Hornets | +1.1% | 209.7 / 207.5 / 213.6 | under the minimum edge | `401937107|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| RJ Barrett over 24.5 Pts & Rebs & Asts (Pinnacle -110) | Toronto Raptors at Milwaukee Bucks | +6.3% | typical outcome 33 against a line of 24.5; chance over: ours 59%, Pinnacle 49%; listed Questionable (official report); not adjusted | CHECK: the model and Pinnacle disagree by 15+ points of chance; held until researched | `prop|4395625|pra|over|24.5|401937112` |
| Collin Sexton under 13.5 Points (Pinnacle -127) | Utah Jazz at Los Angeles Lakers | +3.6% | typical outcome 7 against a line of 13.5; chance over: ours 40%, Pinnacle 48%; out: Luka Doncic (+5% on the projection) | under the minimum edge | `prop|4277811|pts|under|13.5|401937115` |
| Brayden Burries over 4.5 Rebounds (Pinnacle +118) | Toronto Raptors at Milwaukee Bucks | +3.5% | typical outcome 5 against a line of 4.5; chance over: ours 49%, Pinnacle 43% | under the minimum edge | `prop|5082206|reb|over|4.5|401937112` |
| RJ Barrett over 15.5 Points (Pinnacle -130) | Toronto Raptors at Milwaukee Bucks | +3.4% | typical outcome 21.9 against a line of 15.5; chance over: ours 60%, Pinnacle 53%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395625|pts|over|15.5|401937112` |
| RJ Barrett over 3.5 Assists (Pinnacle +132) | Toronto Raptors at Milwaukee Bucks | +3.1% | typical outcome 4 against a line of 3.5; chance over: ours 46%, Pinnacle 40%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|4395625|ast|over|3.5|401937112` |
| Tyrese Haliburton over 15.5 Points (Pinnacle -129) | Indiana Pacers at Washington Wizards | +2.8% | typical outcome 20.2 against a line of 15.5; chance over: ours 59%, Pinnacle 53%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|pts|over|15.5|401937109` |
| Tyrese Haliburton over 26.5 Pts & Rebs & Asts (Pinnacle -126) | Indiana Pacers at Washington Wizards | +2.6% | typical outcome 32 against a line of 26.5; chance over: ours 58%, Pinnacle 52%; out: Quenton Jackson (+2% on the projection) | under the minimum edge | `prop|4396993|pra|over|26.5|401937109` |
| Austin Reaves under 40.5 Pts & Rebs & Asts (Pinnacle -129) | Utah Jazz at Los Angeles Lakers | +2.5% | typical outcome 33.1 against a line of 40.5; chance over: ours 41%, Pinnacle 47%; out: Luka Doncic (+5% on the projection) | under the minimum edge | `prop|4066457|pra|under|40.5|401937115` |
| Quentin Grimes under 14.5 Points (Pinnacle -100) | Utah Jazz at Los Angeles Lakers | +2.1% | typical outcome 11 against a line of 14.5; chance over: ours 48%, Pinnacle 53%; out: Luka Doncic (+5% on the projection) | under the minimum edge | `prop|4397014|pts|under|14.5|401937115` |
| Evan Mobley over 22.5 Pts & Rebs & Asts (Pinnacle -118) | Cleveland Cavaliers at Miami Heat | +2.1% | typical outcome 27 against a line of 22.5; chance over: ours 56%, Pinnacle 51%; out: Meleek Thomas (+3% on the projection) | under the minimum edge | `prop|4432158|pra|over|22.5|401937111` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Detroit Pistons at Philadelphia 76ers | Detroit Pistons -3: Two Detroit starters out for Thursday against the 76ers: Cade Cunningham (knee), Hunter Patterson of The Athletic (ESPN NBA injury feed, Dec 9 15:08 MT), and Ja | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Detroit Pistons at Philadelphia 76ers | Philadelphia 76ers -1.5: Jaylen Brown (hamstring) ruled out for Thursday against the Pistons, Derek Bodner of AllPHLY (ESPN NBA injury feed, Dec 9 15:11 MT). Starting wing out, sized at | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Detroit Pistons at Philadelphia 76ers | total -2: Three starters out Thursday (ESPN NBA injury feed, Dec 9 15:08 to 15:35 MT): Cade Cunningham and Jaylen Brown, each his team's lead scorer (star out, about -1.5 | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Brooklyn Nets pick (New Orleans Pelicans at Brooklyn Nets) | -110 | Wagerhouse -0, Pinnacle -1 (home spread) |
| Wagerhouse trailing Pinnacle | Golden St Warriors +1 (Denver Nuggets at Golden St Warriors) | -110 | Wagerhouse +1, Pinnacle -1 (home spread) |
