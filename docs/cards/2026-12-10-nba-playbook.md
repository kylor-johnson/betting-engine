# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 16-12-0, +1.44 units at the grade's size (-2.50 staked), closing-line value -2.5% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Boston Celtics team total over 105 (-115) | San Antonio Spurs at Boston Celtics | B | tracked, not sent | Boston Celtics team total over 105.5 | Fri 6:00 PM | our handicap San Antonio Spurs 107.4, Boston Celtics 108.8 (market San Antonio Spurs 106.7, Boston Celtics 105.2). Blended at the playbook weight, our team total number is 106.9 against Wagerhouse's 105; win chance 57.1% against 53.5% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

None.

## Props: best of the rest (C: shown, not staked)

None (props are priced on each hourly read).

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| San Antonio Spurs at Boston Celtics | San Antonio Spurs -1.5: Tobias Harris (calf) ruled out for Friday's NBA Cup final against Boston (ESPN NBA injury feed, Dec 10 10:28 MT). Sized at the measured regular-out 1.5 (researc | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| San Antonio Spurs at Boston Celtics | total +1: Tobias Harris (calf) ruled out Friday (ESPN NBA injury feed, Dec 10 10:28 MT). A regular, not a star, out: about +1 on the total (research 35). Wembanyama (ques | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
