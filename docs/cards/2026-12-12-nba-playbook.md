# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 17-13-0, +1.38 units at the grade's size (-2.50 staked), closing-line value -2.2% win chance; 3 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Charlotte Hornets +1 (-110) | Charlotte Hornets at Washington Wizards | B | tracked, not sent | Charlotte Hornets -0.5 | Sat 5:00 PM | our handicap Charlotte Hornets 113.8, Washington Wizards 109.7 (market Charlotte Hornets 108.9, Washington Wizards 107.9). Blended at the playbook weight, our side number is 1.8 against Wagerhouse's -1; win chance 59.5% against 52.4% needed. |
| Orlando Magic +3 (-110) | Orlando Magic at Philadelphia 76ers | B | tracked, not sent | Orlando Magic +3 | Sat 5:30 PM | our handicap Orlando Magic 107.8, Philadelphia 76ers 106.6 (market Orlando Magic 105.5, Philadelphia 76ers 107.9). Blended at the playbook weight, our side number is -1.5 against Wagerhouse's -3; win chance 55.4% against 52.4% needed. |
| Utah Jazz team total over 111.5 (-115) | Denver Nuggets at Utah Jazz | B | tracked, not sent | Utah Jazz team total over 114 | Sat 7:30 PM | our handicap Denver Nuggets 119.3, Utah Jazz 118.5 (market Denver Nuggets 119.6, Utah Jazz 113.8). Blended at the playbook weight, our team total number is 115.8 against Wagerhouse's 111.5; win chance 64.5% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 216.5 (-110) | Minnesota Timberwolves at Phoenix Suns | +5.1% | 219.8 / 216.9 / 225.3 | CHECK held: The total fell from a DraftKings open of 219.5 to 215.5-216, and the news explains it. LaMelo Ball will stay out Saturday (Dane Moore, Dec 11 16:40 MT), Anthony Edwards is out after knee surgery, Jaylen Clark and Joan Beringer are questionable, and Luke Kennard is doubtful for Phoenix (Dec 12 07:46 MT). The market has moved for absences the box-score model does not weight, so there is no positive reason to say the over is mispriced. | `401910095|total|over` |
| Cleveland Cavaliers team total under 118.5 (-115) | Golden St Warriors at Cleveland Cavaliers | +4.6% | 116.2 / 118.5 / 112.7 | CHECK held: I checked Cleveland and Golden State availability. Cleveland has only Craig Porter Jr. and Meleek Thomas questionable with illness (Dec 11 12:47-12:49 MT), both fringe guards. Golden State has Draymond Green, De'Anthony Melton and Charles Bassey questionable (Dec 11 11:33-11:39 MT), and Butler, Moody and Porzingis out. Questionable Golden State defenders, if anything, support Cleveland scoring, and the game total has stayed in the 232s from a 234.5 open. I found nothing the market has wrong; the model's low Cleveland number looks like noise. | `401910093|team_total|home_under` |
| New York Knicks team total over 109.5 (-115) | New York Knicks at Miami Heat | +3.1% | 111.5 / 109.7 / 114.3 | Not issued: Pinnacle's team total moved 1 against this side (111.5 to 110.5). | `401910094|team_total|away_over` |
| Utah Jazz team total over 115 (-115) | Denver Nuggets at Utah Jazz | +2.0% | 116.5 / 115.2 / 118.5 | under the minimum edge | `401910096|team_total|home_over` |
| Orlando Magic +2.5 (-110) | Orlando Magic at Philadelphia 76ers | +1.6% | -1.4 / -2.2 / 1.2 | under the minimum edge | `401910092|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Keyonte George over 19.5 Points (Pinnacle +106) | Denver Nuggets at Utah Jazz | +2.9% | typical outcome 22.9 against a line of 19.5; chance over: ours 51%, Pinnacle 45% | under the minimum edge | `prop|4433627|pts|over|19.5|401910096` |
| Anthony Black over 3.5 Assists (Pinnacle +111) | Orlando Magic at Philadelphia 76ers | +2.8% | typical outcome 4 against a line of 3.5; chance over: ours 50%, Pinnacle 44% | under the minimum edge | `prop|4712849|ast|over|3.5|401910092` |
| Tristan Da Silva over 2.5 Threes Made (Pinnacle +120) | Orlando Magic at Philadelphia 76ers | +1.1% | typical outcome 3 against a line of 2.5; chance over: ours 47%, Pinnacle 42% | under the minimum edge | `prop|4702382|fg3m|over|2.5|401910092` |
| Nikola Jokic under 46.5 Pts & Rebs & Asts (Pinnacle -117) | Denver Nuggets at Utah Jazz | +0.9% | typical outcome 41.7 against a line of 46.5; chance over: ours 45%, Pinnacle 50% | under the minimum edge | `prop|3112335|pra|under|46.5|401910096` |
| Keyonte George over 30.5 Pts & Rebs & Asts (Pinnacle -106) | Denver Nuggets at Utah Jazz | +0.6% | typical outcome 33 against a line of 30.5; chance over: ours 52%, Pinnacle 48% | under the minimum edge | `prop|4433627|pra|over|30.5|401910096` |
| Jalen Suggs under 9.5 Points (Pinnacle +100) | Orlando Magic at Philadelphia 76ers | +0.6% | typical outcome 8 against a line of 9.5; chance over: ours 49%, Pinnacle 53% | under the minimum edge | `prop|4432165|pts|under|9.5|401910092` |
| Kyshawn George over 15.5 Points (Pinnacle -114) | Charlotte Hornets at Washington Wizards | +0.6% | typical outcome 18.1 against a line of 15.5; chance over: ours 54%, Pinnacle 50% | under the minimum edge | `prop|5174563|pts|over|15.5|401910091` |
| Tristan Da Silva over 10.5 Points (Pinnacle -109) | Orlando Magic at Philadelphia 76ers | +0.5% | typical outcome 12 against a line of 10.5; chance over: ours 53%, Pinnacle 49% | under the minimum edge | `prop|4702382|pts|over|10.5|401910092` |
| OG Anunoby over 5.5 Rebounds (Pinnacle +140) | New York Knicks at Miami Heat | +0.5% | typical outcome 5 against a line of 5.5; chance over: ours 42%, Pinnacle 39%; listed Questionable (official report); not adjusted | under the minimum edge | `prop|3934719|reb|over|5.5|401910094` |
| Joel Embiid under 22.5 Points (Pinnacle -142) | Orlando Magic at Philadelphia 76ers | +0.4% | typical outcome 18 against a line of 22.5; chance over: ours 41%, Pinnacle 45% | under the minimum edge | `prop|3059318|pts|under|22.5|401910092` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Orlando Magic at Philadelphia 76ers | Philadelphia 76ers -1.5: Jaylen Brown (hamstring) won't play Saturday against Orlando, Kyle Neubeck of AllPHLY.com (ESPN NBA injury feed, Dec 11 15:06 MT). Starter well above 25 minutes | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at Portland Trail Blazers | Portland Trail Blazers -1.5: Jrue Holiday (shoulder) won't play Saturday against Atlanta (ESPN NBA injury feed, Dec 11 18:18 MT). Starting guard; measured regular-out 1.5 (research 35). Dam | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Atlanta Hawks at Portland Trail Blazers | total +1: Jrue Holiday (shoulder) ruled out Saturday (ESPN NBA injury feed, Dec 11 18:18 MT). A regular, not a star, out: about +1 on the total (research 35). Lillard (do | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Charlotte Hornets +1 (Charlotte Hornets at Washington Wizards) | -110 | Wagerhouse -1, Pinnacle +1.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 226 (Atlanta Hawks at Portland Trail Blazers) | -110 | Wagerhouse 226, Pinnacle 225 |
