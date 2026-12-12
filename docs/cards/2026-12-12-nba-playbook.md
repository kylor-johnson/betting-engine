# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-13-0, +1.38 units at the grade's size (-2.50 staked), closing-line value -2.2% win chance; 4 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Charlotte Hornets +1 (-110) | Charlotte Hornets at Washington Wizards | B | tracked, not sent | Charlotte Hornets -0.5 | Sat 5:00 PM | our handicap Charlotte Hornets 113.8, Washington Wizards 109.7 (market Charlotte Hornets 108.9, Washington Wizards 107.9). Blended at the playbook weight, our side number is 1.8 against Wagerhouse's -1; win chance 59.5% against 52.4% needed. |
| Orlando Magic +3 (-110) | Orlando Magic at Philadelphia 76ers | B | tracked, not sent | Orlando Magic +3 | Sat 5:30 PM | our handicap Orlando Magic 107.8, Philadelphia 76ers 106.6 (market Orlando Magic 105.5, Philadelphia 76ers 107.9). Blended at the playbook weight, our side number is -1.5 against Wagerhouse's -3; win chance 55.4% against 52.4% needed. |
| New York Knicks +2.5 (-110) | New York Knicks at Miami Heat | B | tracked, not sent | New York Knicks +2 | Sat 6:30 PM | our handicap New York Knicks 114.3, Miami Heat 114.7 (market New York Knicks 109.5, Miami Heat 112.0). Blended at the playbook weight, our side number is -0.4 against Wagerhouse's -2.5; win chance 56.8% against 52.4% needed. |
| Utah Jazz team total over 111.5 (-115) | Denver Nuggets at Utah Jazz | B | tracked, not sent | Utah Jazz team total over 114 | Sat 7:30 PM | our handicap Denver Nuggets 119.3, Utah Jazz 118.5 (market Denver Nuggets 119.6, Utah Jazz 113.8). Blended at the playbook weight, our team total number is 115.8 against Wagerhouse's 111.5; win chance 64.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Under 234 (-110) | Golden St Warriors at Cleveland Cavaliers | +3.3% | 231.6 / 234.0 / 227.1 | CHECK held: The market knows something the model does not: Draymond Green moved from questionable to out for Golden State (ESPN injury feed, Dec 12 10:43 MT), and Pinnacle's total has risen about 2 points since that news, which matches a regular out pushing the total up. The box-score model does not see tonight's absence, so its low total is the gap, not a market error. | `401910093|total|under` |
| Over 216.5 (-110) | Minnesota Timberwolves at Phoenix Suns | +3.0% | 219.1 / 215.7 / 225.3 | CHECK held: The total fell from a DraftKings open of 219.5 to 216.5-217, and the news explains it. LaMelo Ball will stay out Saturday (Dane Moore, Dec 11 16:40 MT), Anthony Edwards is out after knee surgery, Jaylen Clark, Joan Beringer and Terrence Shannon Jr. (Dec 12 11:10 MT) are questionable, and Luke Kennard is doubtful for Phoenix (Dec 12 12:01 MT). The market has moved for absences the box-score model does not weight, so there is no positive reason to say the over is mispriced. | `401910095|total|over` |
| Atlanta Hawks team total under 113.5 (-115) | Atlanta Hawks at Portland Trail Blazers | +2.7% | 111.8 / 113.3 / 109.5 | under the minimum edge | `401910097|team_total|away_under` |
| Utah Jazz team total over 115 (-115) | Denver Nuggets at Utah Jazz | +1.8% | 116.4 / 115.1 / 118.5 | under the minimum edge | `401910096|team_total|home_over` |
| Orlando Magic +2 (-110) | Orlando Magic at Philadelphia 76ers | +0.7% | -1.1 / -1.9 / 1.2 | under the minimum edge | `401910092|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Keyonte George over 19.5 Points (Pinnacle +105) | Denver Nuggets at Utah Jazz | +2.7% | typical outcome 22.9 against a line of 19.5; chance over: ours 52%, Pinnacle 46% | under the minimum edge | `prop|4433627|pts|over|19.5|401910096` |
| Anthony Black over 3.5 Assists (Pinnacle +109) | Orlando Magic at Philadelphia 76ers | +2.6% | typical outcome 4 against a line of 3.5; chance over: ours 50%, Pinnacle 45% | under the minimum edge | `prop|4712849|ast|over|3.5|401910092` |
| Tristan Da Silva over 2.5 Threes Made (Pinnacle +120) | Orlando Magic at Philadelphia 76ers | +1.4% | typical outcome 3 against a line of 2.5; chance over: ours 47%, Pinnacle 42% | under the minimum edge | `prop|4702382|fg3m|over|2.5|401910092` |
| Nikola Jokic under 46.5 Pts & Rebs & Asts (Pinnacle -117) | Denver Nuggets at Utah Jazz | +0.9% | typical outcome 41.7 against a line of 46.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|3112335|pra|under|46.5|401910096` |
| Anthony Davis over 10.5 Rebounds (Pinnacle +106) | Charlotte Hornets at Washington Wizards | +0.7% | typical outcome 11.1 against a line of 10.5; chance over: ours 49%, Pinnacle 45% | under the minimum edge | `prop|6583|reb|over|10.5|401910091` |
| Collin Gillespie over 3.5 Assists (Pinnacle +129) | Minnesota Timberwolves at Phoenix Suns | +0.6% | typical outcome 4 against a line of 3.5; chance over: ours 44%, Pinnacle 41%; out: Luke Kennard (+1% on the projection) | under the minimum edge | `prop|4278585|ast|over|3.5|401910095` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -106) | Denver Nuggets at Utah Jazz | +0.6% | typical outcome 33 against a line of 30.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|4433627|pra|over|30.5|401910096` |
| OG Anunoby over 5.5 Rebounds (Pinnacle +140) | New York Knicks at Miami Heat | +0.4% | typical outcome 5 against a line of 5.5; chance over: ours 42%, Pinnacle 39%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|3934719|reb|over|5.5|401910094` |
| Jalen Suggs under 9.5 Points (Pinnacle +100) | Orlando Magic at Philadelphia 76ers | +0.4% | typical outcome 8 against a line of 9.5; chance over: ours 50%, Pinnacle 53% | under the minimum edge | `prop|4432165|pts|under|9.5|401910092` |
| Jalen Suggs over 4.5 Rebounds (Pinnacle +133) | Orlando Magic at Philadelphia 76ers | +0.3% | typical outcome 4 against a line of 4.5; chance over: ours 43%, Pinnacle 40% | under the minimum edge | `prop|4432165|reb|over|4.5|401910092` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Orlando Magic at Philadelphia 76ers | Philadelphia 76ers -1.5: Jaylen Brown (hamstring) won't play Saturday against Orlando, Kyle Neubeck of AllPHLY.com (ESPN NBA injury feed, Dec 11 15:06 MT). Starter well above 25 minutes | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Golden St Warriors at Cleveland Cavaliers | Golden State Warriors -1.5: Draymond Green (shoulder) listed as out for Saturday's game in Cleveland (ESPN NBA injury feed, Dec 12 10:43 MT); he was questionable on Dec 11. Starting forwar | yes: unpriced: Pinnacle has not moved since the news |
| Golden St Warriors at Cleveland Cavaliers | total +1: Draymond Green (shoulder) listed as out Saturday (ESPN NBA injury feed, Dec 12 10:43 MT). A regular, not a star, out: about +1 on the total (research 35). [http | NO: priced: Pinnacle moved +2 since the news |
| New York Knicks at Miami Heat | Miami Heat -1.5: Pelle Larsson (ankle) listed as out for Saturday's game versus the Knicks (ESPN NBA injury feed, Dec 12 10:58 MT). He averages 27.8 minutes in 20 games and has  | yes: unpriced: Pinnacle has not moved since the news |
| New York Knicks at Miami Heat | total +1: Pelle Larsson (ankle) listed as out Saturday versus the Knicks (ESPN NBA injury feed, Dec 12 10:58 MT). A regular, not a star, out: about +1 on the total (resea | yes: unpriced: Pinnacle has not moved since the news |
| Atlanta Hawks at Portland Trail Blazers | Portland Trail Blazers -1.5: Jrue Holiday (shoulder) won't play Saturday against Atlanta (ESPN NBA injury feed, Dec 11 18:18 MT). Starting guard; measured regular-out 1.5 (research 35). Dam | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at Portland Trail Blazers | total +1: Jrue Holiday (shoulder) ruled out Saturday (ESPN NBA injury feed, Dec 11 18:18 MT). A regular, not a star, out: about +1 on the total (research 35). Lillard (do | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Charlotte Hornets +1 (Charlotte Hornets at Washington Wizards) | -110 | Wagerhouse -1, Pinnacle +1.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 226 (Atlanta Hawks at Portland Trail Blazers) | -110 | Wagerhouse 226, Pinnacle 225 |
| Wagerhouse trailing Pinnacle | Over 227 (Atlanta Hawks at Portland Trail Blazers) | -110 | Wagerhouse 227, Pinnacle 228 |
