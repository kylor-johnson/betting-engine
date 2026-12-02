# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 8-11-0, -1.61 units at the grade's size (-2.50 staked), closing-line value -2.9% win chance; 1 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Minnesota Timberwolves team total over 106.5 (-115) | Minnesota Timberwolves at Portland Trail Blazers | B | paper | Minnesota Timberwolves team total over 107 | Tue 9:00 PM | our handicap Minnesota Timberwolves 111.0, Portland Trail Blazers 114.0 (market Minnesota Timberwolves 106.4, Portland Trail Blazers 109.4). Blended at the playbook weight, our team total number is 108.5 against Wagerhouse's 106.5; win chance 56.9% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Minnesota Timberwolves team total over 108 (-115) | Minnesota Timberwolves at Portland Trail Blazers | +1.3% | 109.4 / 108.4 / 111.0 | under the minimum edge | `401910074|team_total|away_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Ja Morant over 6.5 Assists (Pinnacle +130) | Minnesota Timberwolves at Portland Trail Blazers | +1.8% | typical outcome 7 against a line of 6.5; chance over: ours 45%, Pinnacle 41%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|4279888|ast|over|6.5|401910074` |
| Jrue Holiday over 14.5 Points (Pinnacle +116) | Minnesota Timberwolves at Portland Trail Blazers | +1.1% | typical outcome 15.9 against a line of 14.5; chance over: ours 47%, Pinnacle 43%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|3995|pts|over|14.5|401910074` |
| Jrue Holiday over 4.5 Assists (Pinnacle +114) | Minnesota Timberwolves at Portland Trail Blazers | +0.9% | typical outcome 5 against a line of 4.5; chance over: ours 48%, Pinnacle 44%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|3995|ast|over|4.5|401910074` |
| Sidy Cissoko over 8.5 Points (Pinnacle +103) | Minnesota Timberwolves at Portland Trail Blazers | +0.7% | typical outcome 9.9 against a line of 8.5; chance over: ours 50%, Pinnacle 46%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|5081727|pts|over|8.5|401910074` |
| Jrue Holiday over 22.5 Pts & Rebs & Asts (Pinnacle -101) | Minnesota Timberwolves at Portland Trail Blazers | +0.6% | typical outcome 25 against a line of 22.5; chance over: ours 51%, Pinnacle 47%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|3995|pra|over|22.5|401910074` |
| Ja Morant over 29.5 Pts & Rebs & Asts (Pinnacle +146) | Minnesota Timberwolves at Portland Trail Blazers | +0.2% | typical outcome 28.1 against a line of 29.5; chance over: ours 41%, Pinnacle 38%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|4279888|pra|over|29.5|401910074` |
| Sidy Cissoko over 4.5 Rebounds (Pinnacle +169) | Minnesota Timberwolves at Portland Trail Blazers | +0.0% | typical outcome 4 against a line of 4.5; chance over: ours 37%, Pinnacle 35% | under the minimum edge | `prop|5081727|reb|over|4.5|401910074` |
| Donovan Clingan over 2.5 Assists (Pinnacle +149) | Minnesota Timberwolves at Portland Trail Blazers | +0.0% | typical outcome 2 against a line of 2.5; chance over: ours 40%, Pinnacle 38%; out: Robert Williams III, Damian Lillard (+6% on the projection) | under the minimum edge | `prop|5105565|ast|over|2.5|401910074` |
| Terrence Shannon Jr. under 14.5 Points (Pinnacle -101) | Minnesota Timberwolves at Portland Trail Blazers | -0.7% | typical outcome 13 against a line of 14.5; chance over: ours 50%, Pinnacle 53%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4432847|pts|under|14.5|401910074` |
| Ayo Dosunmu over 19.5 Points (Pinnacle -100) | Minnesota Timberwolves at Portland Trail Blazers | -0.7% | typical outcome 20.1 against a line of 19.5; chance over: ours 49%, Pinnacle 47%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4397002|pts|over|19.5|401910074` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Portland Trail Blazers -2.5 (Minnesota Timberwolves at Portland Trail Blazers) | -110 | Wagerhouse -2.5, Pinnacle -3.5 (home spread) |
