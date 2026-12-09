# 0057: The weekly self-review: weights learn on tracked markets, lanes are judged on their dates (2026-12-08)

Replaces: decision 0041's "no tuning" for the playbook weights on tracked ($0) markets only, and the playbook's "a weight is changed only by
a session" (PLAYBOOK step 6). Everything else in 0041 stands (no caps; no threshold tuning). Money states are unchanged: teasers sent,
everything else tracked (decisions 0054, 0055).

Kylor, Dec 8, after asking for the review dates to be written into the engine: "yes i want this model to learn from itself and get better
without me having to do this over and over again".

## What it does (`src/engine/reports/self_review.py`, `engine review`, Mondays after the scorecard)

- **Weights learn.** For each sport and market, the weight on our own number against the market's is re-fitted on every graded candidate
  (not only the picks issued). It moves only when the fit is outside the current weight's luck range (two standard errors) and there are
  40+ graded candidates, so a hot or cold week cannot move it. On a tracked market it moves by itself (`data.nosync/learned_weights.json`,
  read by `playbook.settings` while `playbook.learned_weights` is on). On a sent market it only asks.
- **Lanes are judged on their dates,** with rules fixed here before the data. Closing-line value after Wagerhouse's price:
  - beating the close beyond luck and above the lane's bar = PASSED: Kylor is asked, with an example stake;
  - losing beyond luck = FAILED: stays tracked, looked at again 28 days later (or after the same count);
  - inside luck = extended once; inside luck again = FAILED.

| Lane | First look | Bar |
|---|---|---|
| NFL spreads and totals | 25 picks since Dec 2 | 0% |
| NFL team totals | Jan 5 | +0.5% |
| College spreads and totals, team totals | Jan 12 | 0% |
| NBA full-game | Jan 15 | 0% |
| NFL props, NBA props | 300 picks | 0% |
| NFL news desk (timing) | Jan 5 | first on QB news more often than behind, 10+ events |
| NFL underdog teasers (sent) | Feb 15, each season | asked to stop only if below break-even beyond luck |

- **Never by code:** switching any lane to or from money, changing a sent market's weight, thresholds, units.
- Telegram: one `recap` message, only when a weight moved or a lane was judged. Page: `docs/lanes/SELF-REVIEW.md` (auto-committed).

## First run (Dec 8)

Nothing moved. Every fitted weight is inside the luck range of the one in force. The live sample is still small: NBA full-game fits are
below 0 (−0.16 to −0.23) but with ranges of ±0.6 to ±1.3. NBA props on 3,715 graded fit 0.07 against 0.25 in force, just inside the range.
This is the rule working: it waits until the data, not a week, says so.

## Not covered

Inputs inside the game script (wind, QB value, schedule-adjusted form) are learned only through the script's overall weight, not one by
one. Their own tests stay in research notes.
