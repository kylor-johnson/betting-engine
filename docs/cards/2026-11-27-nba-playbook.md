# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 3-5-0, -0.83 units at the grade's size (-1.26 staked), closing-line value -3.9% win chance; 2 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Memphis Grizzlies team total over 109 (-115) | Memphis Grizzlies at Minnesota Timberwolves | B | $12.5 | Memphis Grizzlies team total over 109.5 | Fri 6:30 PM | our handicap Memphis Grizzlies 113.6, Minnesota Timberwolves 118.8 (market Memphis Grizzlies 109.2, Minnesota Timberwolves 113.9). Blended at the playbook weight, our team total number is 111.2 against Wagerhouse's 109; win chance 57.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 220 (-110) | Memphis Grizzlies at Minnesota Timberwolves | +7.0% | 224.2 / 219.8 / 232.4 | CHECK held: Minnesota ruled out LaMelo Ball (ankle) at 11:52 MT today and is already without Anthony Edwards (knee surgery, Oct 29); Memphis centers Zach Edey (ankle, Nov 26 16:24 MT) and Isaiah Stewart (hip, Nov 26 16:27 MT) are still questionable, and Jerami Grant and Cameron Boozer are out. Our script works from box scores and cannot see that Minnesota loses its lead guard tonight; a low total with these absences is what the market should post, and I found no source saying it is wrong. | `401909331|total|over` |
| Over 225 (-110) | Dallas Mavericks at Phoenix Suns | +4.3% | 228.0 / 225.6 / 232.5 | CHECK held: Dallas has Dereck Lively II (foot, Nov 26 16:56 MT), Tobi Lawal, Tarik Biberovic and Sergio de Larrea out, and Kyrie Irving was listed questionable for knee management at 12:07 MT today; DraftKings opened this total 227.5 and it sits near Pinnacle's 226. A possible Irving absence is a reason the market sits below our script, not a sign it is wrong, and I found no report that Irving will play. | `401909332|total|over` |
| Over 216.5 (-110) | Golden St Warriors at Portland Trail Blazers | +2.9% | 219.0 / 216.6 / 223.4 | under the minimum edge | `401909336|total|over` |
| Utah Jazz team total over 111.5 (-115) | Denver Nuggets at Utah Jazz | +2.6% | 113.4 / 111.5 / 116.1 | under the minimum edge | `401909334|team_total|home_over` |
| Over 230 (-110) | New Orleans Pelicans at Los Angeles Clippers | +1.1% | 231.7 / 229.8 / 235.1 | under the minimum edge | `401909335|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Austin Reaves over 23.5 Pts & Rebs & Asts (Pinnacle -122) | Los Angeles Lakers at San Antonio Spurs | +3.1% | typical outcome 29 against a line of 23.5; chance over: ours 58%, Pinnacle 51% | under the minimum edge | `prop|4066457|pra|over|23.5|401909333` |
| Austin Reaves over 17.5 Points (Pinnacle -102) | Los Angeles Lakers at San Antonio Spurs | +3.0% | typical outcome 21.9 against a line of 17.5; chance over: ours 53%, Pinnacle 47% | under the minimum edge | `prop|4066457|pts|over|17.5|401909333` |
| Collin Sexton over 9.5 Points (Pinnacle +137) | Los Angeles Lakers at San Antonio Spurs | +2.9% | typical outcome 11 against a line of 9.5; chance over: ours 45%, Pinnacle 39% | under the minimum edge | `prop|4277811|pts|over|9.5|401909333` |
| Quentin Grimes over 10.5 Points (Pinnacle +108) | Los Angeles Lakers at San Antonio Spurs | +2.0% | typical outcome 13 against a line of 10.5; chance over: ours 50%, Pinnacle 45% | under the minimum edge | `prop|4397014|pts|over|10.5|401909333` |
| Brook Lopez over 9.5 Points (Pinnacle -130) | New Orleans Pelicans at Los Angeles Clippers | +1.9% | typical outcome 13.1 against a line of 9.5; chance over: ours 58%, Pinnacle 53% | under the minimum edge | `prop|3448|pts|over|9.5|401909335` |
| Cam Spencer over 9.5 Points (Pinnacle -128) | Memphis Grizzlies at Minnesota Timberwolves | +1.5% | typical outcome 13 against a line of 9.5; chance over: ours 58%, Pinnacle 52%; out: Isaiah Stewart (+2% on the projection) | under the minimum edge | `prop|4433083|pts|over|9.5|401909331` |
| Saddiq Bey over 22.5 Pts & Rebs & Asts (Pinnacle -114) | New Orleans Pelicans at Los Angeles Clippers | +1.3% | typical outcome 25 against a line of 22.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|4397136|pra|over|22.5|401909335` |
| Austin Reaves over 3.5 Assists (Pinnacle -114) | Los Angeles Lakers at San Antonio Spurs | +1.3% | typical outcome 4 against a line of 3.5; chance over: ours 55%, Pinnacle 50% | under the minimum edge | `prop|4066457|ast|over|3.5|401909333` |
| Ace Bailey under 1.5 Threes Made (Pinnacle +141) | Denver Nuggets at Utah Jazz | +1.1% | typical outcome 1 against a line of 1.5; chance over: ours 57%, Pinnacle 61%; blowout risk (spread 9.5) (-2% on the projection) | under the minimum edge | `prop|4873138|fg3m|under|1.5|401909334` |
| Brook Lopez over 1.5 Threes Made (Pinnacle +130) | New Orleans Pelicans at Los Angeles Clippers | +1.1% | typical outcome 2 against a line of 1.5; chance over: ours 45%, Pinnacle 41% | under the minimum edge | `prop|3448|fg3m|over|1.5|401909335` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Memphis Grizzlies at Minnesota Timberwolves | Minnesota Timberwolves -3: LaMelo Ball (left ankle sprain from Wednesday) moved from questionable to out for Friday's game against the Grizzlies (official report via ESPN feed, Nov 27 11: | yes: partly priced: Pinnacle moved +1.5 of the +3 expected, -1.5 points still applied |
| Dallas Mavericks at Phoenix Suns | Dallas Mavericks -1.5: Dereck Lively II (foot) is out for Friday's game against the Suns (official report via ESPN feed, Nov 26 16:56 MT). Starting center out, sized 1.5 (not measured | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Golden St Warriors at Portland Trail Blazers | Portland Trail Blazers -2: Damian Lillard (right calf tightness) was ruled out for Friday's game against the Warriors (official report via ESPN feed, Nov 27 11:38 MT); he was not on the r | yes: partly priced: Pinnacle moved +1.5 of the +2 expected, -0.5 points still applied |

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Over 222.5 (Memphis Grizzlies at Minnesota Timberwolves) | -110 | Wagerhouse 222.5, Pinnacle 223.5 |
| Wagerhouse trailing Pinnacle | Over 225 (Dallas Mavericks at Phoenix Suns) | -110 | Wagerhouse 225, Pinnacle 226 |
| Wagerhouse trailing Pinnacle | Under 232 (Denver Nuggets at Utah Jazz) | -110 | Wagerhouse 232, Pinnacle 231 |
| Wagerhouse trailing Pinnacle | Over 217.5 (Golden St Warriors at Portland Trail Blazers) | -110 | Wagerhouse 217.5, Pinnacle 218.5 |
