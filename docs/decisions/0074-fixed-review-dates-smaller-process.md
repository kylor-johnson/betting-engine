# 0074: Fixed review dates, one place for verdicts, research only against a gate (elite plan item 7)

Date: 2026-12-16, MT. Replaces:
- the self-review's rolling looks of decision 0057: pick counts, and "28 days on" after each look;
- the first-look dates of decision 0044's table: Jan 12 and Jan 15 move to Feb 15, and "at 25" and "at 300 picks" become dates;
- research 18's yardsticks in the charter's Money section, which now points at decision 0069's bars;
- the "as stored" column of PLAYBOOK-RECORD.

Source: `docs/handoffs/2026-12-16-elite-plan/PLAN.md` item 7, which Kylor approved, and his "keep going with item 7". It names charter
drift guard 7, as that rule asks. Money: none.

## What changed

1. **One calendar** (`gates.REVIEW_DAYS`, `gates.FIRST_LOOK`). A lane's state may change only on **Jan 5, Feb 15, Apr 20 or Sep 1**, every
   year, or when a stop or kill rule trips, or for a bug.

   | Lane | First look | Was |
   |---|---|---|
   | NFL team totals, NFL news desk (timing) | Jan 5 | Jan 5 |
   | NFL spreads and totals | Feb 15 | at 25 staked picks |
   | College spreads and totals, college team totals | Feb 15 | about Jan 12 |
   | NBA full-game | Feb 15 | Jan 15 |
   | NFL props | Feb 15 | at 300 picks |
   | NBA props | Apr 20 | at 300 picks |
   | NFL underdog teasers | Feb 15 | Feb 15 |

   Every first look moved later or stayed put, never earlier, so nothing can reach money sooner than before. The self-review reads this
   calendar. After a look that is not a pass, the next look is the next fixed date: no rolling 28 days and no pick counts. A PASSED lane's
   question to Kylor now says money also needs the five gates of decision 0069. No look had been recorded yet (`self_reviews` was empty),
   so nothing in flight changes.
2. **Verdicts in one place.** Every lane's scorecard line ends with its fixed review dates, props lanes included. PLAYBOOK-RECORD keeps
   its by-market table and the weight re-fit, but drops the "as stored" column: it mixed before-price and after-price numbers (NFL sides read
   +0.4% there and -0.5% on one scale). It now says verdicts are on the scorecard.

   Kept, against the plan's letter: STATUS's record column and PLAYBOOK-RECORD's results table. STATUS has used the one-scale number since
   decision 0069, so the two cannot disagree. The by-market table is the only breakdown finer than the scorecard's lanes. Dropping either
   would remove information without removing drift.
3. **Charter.**
   - Money: units are $50 in every sport once one of that sport's lanes passes decision 0069. Until then NBA and college stay $25 and
     nothing is bet in either.
   - The shadow staking of decision 0073 is named.
   - What it takes to stake a lane now points at the five gates of 0069.
   - The maximum loss is 10 units of a notional 50.
   - Drift guard 7 is rewritten around the fixed dates.
   - A new drift guard 8: new research only as a committed pre-registration against a 0069 gate, no critique or review rounds, and no
     new lanes before Feb 15, 2027 apart from the steam test (research 43) and college basketball's test W (research 42).

Not changed here: the Monday weight learning of decision 0057 (it is on item 8's cut list, decision 0068).

Tests: `tests/test_elite_item7.py`, `tests/test_decision_0057.py` (rolling looks replaced by fixed dates), `tests/test_decision_0047.py`
(the drift-guard wording).
