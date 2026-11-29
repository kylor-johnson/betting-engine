# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: staked. Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 11-13-0, -1.56 units at the grade's size (-1.56 staked), closing-line value +0.3% win chance; 14 open.

## Issued (frozen at the number shown; $0 = paper)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Auburn team total over 17.5 (-115) | Auburn at Alabama | B | $12.5 | Auburn team total over 18 | Sat 5:30 PM | our handicap Auburn 21.6, Alabama 29.1 (market Auburn 18.6, Alabama 33.2). Blended at the playbook weight, our team total number is 19.5 against Wagerhouse's 17.5; win chance 56.9% against 53.5% needed. |
| Over 47 (-110) | Pittsburgh at California | B | $12.5 | Over 47.5 | Sat 5:30 PM | our handicap Pittsburgh 28.6, California 22.9 (market Pittsburgh 28.6, California 18.7). Blended at the playbook weight, our total number is 48.8 against Wagerhouse's 47; win chance 55.4% against 52.4% needed. |
| Over 39.5 (-110) | Sacramento St at Hawaii | B | $12.5 | Over 40 | Sat 9:00 PM | our handicap Sacramento St 18.1, Hawaii 26.3 (market Sacramento St 12.9, Hawaii 26.8). Blended at the playbook weight, our total number is 41.4 against Wagerhouse's 39.5; win chance 56.5% against 52.4% needed. |
| Utah -2.5 (-110) | Texas Tech at Utah | B | $12.5 | Utah -3 | Fri 6:00 PM | our handicap Texas Tech 26.4, Utah 32.6 (market Texas Tech 29.0, Utah 31.5). Blended at the playbook weight, our side number is -3.4 against Wagerhouse's -2.5; win chance 57.8% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Vanderbilt team total over 15.5 (-105) | Tennessee at Vanderbilt | +4.9% | 17.3 / 14.8 / 20.9 | CHECK held: Vanderbilt starter Jared Curtis was left off the SEC availability report despite being banged up, so he is expected to play; backup Blaze Berlowitz is out (SEC reports Nov 26 to Nov 27). The market already assumes Curtis plays. I found nothing that says the Vanderbilt team total is wrong. Hold. | `401856765|team_total|home_over` |
| Wake Forest +3 (-120) | Wake Forest at Miami Florida | +2.8% | -0.6 / -3.0 / 6.5 | under the minimum edge | `401858318|side|away` |
| Under 59.5 (-110) | Oregon St at Fresno St | +2.0% | 58.5 / 59.0 / 57.5 | under the minimum edge | `401860927|total|under` |
| Oregon team total under 31.5 (-105) | Washington at Oregon | +2.0% | 30.6 / 31.6 / 29.1 | under the minimum edge | `401858541|team_total|home_under` |
| Buffalo +7 (-110) | Toledo at Buffalo | +1.8% | 6.3 / 7.0 / 4.2 | under the minimum edge | `401869536|side|home` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Paper lanes ($0, not sent; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Oregon -13 (Washington at Oregon) | -110 | Wagerhouse -13, Pinnacle -14 (home spread) |
| Wagerhouse trailing Pinnacle | Under 47.5 (Pittsburgh at California) | -110 | Wagerhouse 47.5, Pinnacle 46.5 |
| Wagerhouse trailing Pinnacle | Arizona St +8.5 (Arizona St at Arizona) | -110 | Wagerhouse -8.5, Pinnacle -7.5 (home spread) |
| Wagerhouse trailing Pinnacle | Under 59.5 (Oregon St at Fresno St) | -110 | Wagerhouse 59.5, Pinnacle 58.5 |
| Wagerhouse trailing Pinnacle | Fresno St -1 (Oregon St at Fresno St) | -110 | Wagerhouse -1, Pinnacle -2.5 (home spread) |
| Wagerhouse trailing Pinnacle | Oregon St pick (Oregon St at Fresno St) | -110 | Wagerhouse -0, Pinnacle +1 (home spread) |
