# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-13-0, +1.38 units at the grade's size (-2.50 staked), closing-line value -2.2% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| New York Knicks +2.5 (-110) | New York Knicks at Miami Heat | B | tracked, not sent | New York Knicks +2 | Sat 6:30 PM | our handicap New York Knicks 114.3, Miami Heat 114.7 (market New York Knicks 109.5, Miami Heat 112.0). Blended at the playbook weight, our side number is -0.4 against Wagerhouse's -2.5; win chance 56.8% against 52.4% needed. |
| Utah Jazz team total over 111.5 (-115) | Denver Nuggets at Utah Jazz | B | tracked, not sent | Utah Jazz team total over 114 | Sat 7:30 PM | our handicap Denver Nuggets 119.3, Utah Jazz 118.5 (market Denver Nuggets 119.6, Utah Jazz 113.8). Blended at the playbook weight, our team total number is 115.8 against Wagerhouse's 111.5; win chance 64.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 215.5 (-110) | Minnesota Timberwolves at Phoenix Suns | +5.4% | 219.0 / 215.6 / 225.3 | CHECK held: The total fell from a DraftKings open of 219.5 to 216 (Pinnacle 216), and the news explains it. LaMelo Ball will stay out Saturday (Dane Moore, Dec 11 16:40 MT), Anthony Edwards is out after knee surgery, Jaylen Clark is now listed out, Joan Beringer is questionable, Terrence Shannon Jr. (wrist) was ruled out (ESPN feed, Dec 12 16:45 MT), and Luke Kennard is doubtful for Phoenix (Dec 12 12:01 MT). Shannon and Clark are bench guards; by research 35 a role player out nudges a total up, not enough to call a 3-point gap a market error. The market has moved for absences the box-score model does not weight, so there is no positive reason to say the over is mispriced. | `401910095|total|over` |
| Over 221 (-110) | New York Knicks at Miami Heat | +3.8% | 223.8 / 221.0 / 228.9 | CHECK held: I found nothing that says the market is wrong. The total fell from a DraftKings open of 224.5 to 221.5 (Pinnacle 222). The known news is New York's Jordan Clarkson and Miles McBride out (Stefan Bondy, Dec 11 14:56-14:58 MT), OG Anunoby questionable, and Miami's Pelle Larsson out (Dec 12 10:58 MT, on the official report since Dec 11). By research 35, role players out push a total up, so this news does not explain the drop. I cannot explain the move, and I have no sourced reason the over is mispriced. | `401910094|total|over` |
| Atlanta Hawks team total under 113.5 (-115) | Atlanta Hawks at Portland Trail Blazers | +2.3% | 111.8 / 113.4 / 109.5 | under the minimum edge | `401910097|team_total|away_under` |
| Utah Jazz team total over 115 (-115) | Denver Nuggets at Utah Jazz | +1.8% | 116.5 / 115.1 / 118.5 | under the minimum edge | `401910096|team_total|home_over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Keyonte George over 19.5 Points (Pinnacle +107) | Denver Nuggets at Utah Jazz | +2.9% | typical outcome 22.9 against a line of 19.5; chance over: ours 51%, Pinnacle 45% | under the minimum edge | `prop|4433627|pts|over|19.5|401910096` |
| Nikola Jokic under 46.5 Pts & Rebs & Asts (Pinnacle -116) | Denver Nuggets at Utah Jazz | +1.0% | typical outcome 41.7 against a line of 46.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|3112335|pra|under|46.5|401910096` |
| Karl-Anthony Towns over 20.5 Points (Pinnacle -101) | New York Knicks at Miami Heat | +0.7% | typical outcome 22.9 against a line of 20.5; chance over: ours 51%, Pinnacle 47%; out: Miles McBride (+2% on the projection) | under the minimum edge | `prop|3136195|pts|over|20.5|401910094` |
| Collin Gillespie over 3.5 Assists (Pinnacle +130) | Minnesota Timberwolves at Phoenix Suns | +0.7% | typical outcome 4 against a line of 3.5; chance over: ours 44%, Pinnacle 41%; out: Luke Kennard (+1% on the projection) | under the minimum edge | `prop|4278585|ast|over|3.5|401910095` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -106) | Denver Nuggets at Utah Jazz | +0.6% | typical outcome 33 against a line of 30.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|4433627|pra|over|30.5|401910096` |
| Landry Shamet over 9.5 Points (Pinnacle -115) | New York Knicks at Miami Heat | +0.5% | typical outcome 12 against a line of 9.5; chance over: ours 54%, Pinnacle 50%; out: Miles McBride (+2% on the projection) | under the minimum edge | `prop|3914044|pts|over|9.5|401910094` |
| Dillon Brooks over 16.5 Points (Pinnacle -106) | Minnesota Timberwolves at Phoenix Suns | +0.1% | typical outcome 18.1 against a line of 16.5; chance over: ours 52%, Pinnacle 48%; out: Luke Kennard (+2% on the projection) | under the minimum edge | `prop|3155526|pts|over|16.5|401910095` |
| Scoot Henderson under 1.5 Threes Made (Pinnacle +126) | Atlanta Hawks at Portland Trail Blazers | +0.1% | typical outcome 1 against a line of 1.5; chance over: ours 56%, Pinnacle 59% | under the minimum edge | `prop|4683678|fg3m|under|1.5|401910097` |
| Rudy Gobert under 10.5 Rebounds (Pinnacle +117) | Minnesota Timberwolves at Phoenix Suns | +0.0% | typical outcome 9.9 against a line of 10.5; chance over: ours 54%, Pinnacle 57% | under the minimum edge | `prop|3032976|reb|under|10.5|401910095` |
| Julian Strawther over 7.5 Points (Pinnacle -118) | Denver Nuggets at Utah Jazz | +0.0% | typical outcome 9 against a line of 7.5; chance over: ours 54%, Pinnacle 51% | under the minimum edge | `prop|4432181|pts|over|7.5|401910096` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Atlanta Hawks at Portland Trail Blazers | Portland Trail Blazers -1.5: Jrue Holiday (shoulder) won't play Saturday against Atlanta (ESPN NBA injury feed, Dec 11 18:18 MT). Starting guard; measured regular-out 1.5 (research 35). Dam | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at Portland Trail Blazers | total +1: Jrue Holiday (shoulder) ruled out Saturday (ESPN NBA injury feed, Dec 11 18:18 MT). A regular, not a star, out: about +1 on the total (research 35). Lillard (do | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Under 226 (Atlanta Hawks at Portland Trail Blazers) | -110 | Wagerhouse 226, Pinnacle 225 |
| Wagerhouse trailing Pinnacle | Over 227 (Atlanta Hawks at Portland Trail Blazers) | -110 | Wagerhouse 227, Pinnacle 228 |
