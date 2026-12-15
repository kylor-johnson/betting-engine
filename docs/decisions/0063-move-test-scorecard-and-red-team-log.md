# 0063: The move test joins the Monday scorecard and becomes step one of the path back to money; outside picks get a red-team log

Date: 2026-12-14. Kylor, after research 40's questions (move test as the scorecard and gate; log the Sharp picks he forwards): "you tell me
what's most elite". The pro call is yes to both. Evidence: research 40, addendum and addendum 2.

What changes (reports only: no pick, stake, lane state, weight or threshold changes):

1. **The move test in the Monday scorecard** (`src/engine/reports/move_test.py`). For every game and market the engine priced, and every
   prop, the share of our disagreement with the market that Pinnacle's close later agreed with, its luck range, and a plain verdict. It is
   100-500x less noisy than the final score, so it answers in weeks. Today: no full-game market shows anything; NBA totals point the wrong
   way, beyond luck; NFL and NBA props see a little first (+0.02, +0.05), far below the bar.
2. **The bar and the path back to money.** A tracked lane comes back to money only in this order: (1) its market passes the move test: the
   close agrees with at least 0.2 of our disagreement, the low end of the luck range above 0, on 100+ games; (2) its tracked picks beat
   Pinnacle's close after Wagerhouse's price; (3) Kylor's yes, in a new decision note. This adds step 1 in front of decision 0054's path; it
   replaces nothing else. 0.2 is about what it takes to beat a -110 price (research 40 addendum).
3. **The red-team log** (`src/engine/reports/redteam.py`, `engine redteam add ...`, `engine redteam`). Outside picks Kylor forwards
   (Sharp today) are logged with the time he got them and graded against Pinnacle's close: the tipster's number, and the line Kylor could
   get at Wagerhouse when the pick arrived. One line in the Monday scorecard once anything is logged. It never feeds a pick, a weight or a
   lane (charter: outside picks are a red team only). Props are logged, not graded.

Not changed: teaser tickets stay 1 NFL unit (decision 0062: 1.5 units needs a betting bankroll of $3,600 or more on record, and there is
none; Kylor said on Nov 23 to stick to units).

Next (not built here): the props model hands a missing back's carries only to backs who already played for the team, so a just-signed
back (J.K. Dobbins at Jacksonville, Dec 14) is invisible and the starter gets all of it. Handoff: `docs/handoffs/2026-12-14-props-newcomers.md`.
