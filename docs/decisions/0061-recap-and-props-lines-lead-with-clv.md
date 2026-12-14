# 0061: The recap and the props suggestion lines lead with closing-line value (2026-12-14)

Replaces: none (display only). Kylor, Dec 14, answering research 40's questions 2 and 3: "yes", "yes".

Why (research 40): a win-loss record inside its luck range reads like an edge. The tracked picks went 28-13-1 since Dec 2 while they were
worth −1.1% each against Pinnacle's close after the price. The NBA props line showed "59-47, +5.8 units": two days of one model version,
graded at Pinnacle's price, while every version together is 940-918, −82.5 units, −2.7% against the close.

- **The 9am recap.** The two model lines ("Model" for staked picks, "Model, tracked, not sent") now start with the average closing-line
  value after the price (the one scale of decision 0044), the number of picks with a close, its luck range and the words "inside luck",
  "above zero beyond luck" or "below zero beyond luck". The record, units and counts follow. Kylor's own lines are unchanged
  (`tracker.clv_lead`).
- **The props paper suggestions** (agent log, props cards, the lane line in `engine status`) count every model version together, not only
  the current one. They lead with closing-line value after Pinnacle's price (its last no-vig read before the start at the same line), say
  that the price is Pinnacle's and that Wagerhouse does not offer it, and give the units' luck range (`props.paper_record`, `paper_text`).
- Nothing about what is issued, staked, sent or graded changes.

Tests: `tests/test_decision_0061.py`.
