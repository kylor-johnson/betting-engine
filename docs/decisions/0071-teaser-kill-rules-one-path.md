# 0071: Every teaser kill rule on one review path (elite plan item 3)

Date: 2026-12-16, MT. Replaces: none (adds to decisions 0014, 0048, 0069). Source: `docs/handoffs/2026-12-16-elite-plan/PLAN.md` §2 and
item 3; Kylor said go on item 3. Money: none. The lane is never switched by code (decision 0057): every rule is a Telegram line with a
stable key, sent once, and teasers stay staked until Kylor decides.

| Rule | What fires it | Line |
|---|---|---|
| (a) price | One of Kylor's graded 2-team 6-point tickets since Nov 23 paid other than -110 (within 1.5 price points of rounding) | STOP TEASER TICKETS |
| (b) pooled | History at closing lines (2015-2025 underdog legs, total 49 or less) plus live underdog legs: the low end of the luck range below 72.4% | REVIEW |
| (c) 100 legs | Decision 0048: 100 graded underdog legs since Dec 1 below 72.4% | REVIEW (unchanged) |
| (d) bet time | Decision 0069: lines held worse than the closing lines beyond luck by 1+ point, on 30+ legs | REVIEW (unchanged) |

Not built here, said plainly:
- **(e) Wagerhouse limiting the account.** Nothing read-only shows it: the sign-in returns no limit fields (checked Dec 16), and the
  history report has no rejected bets. Kylor sees it first.
- **(f) The 10-unit hard stop.** The NFL stop already counts tickets. The cross-lane hard stop is elite plan item 6.

(a) reads Kylor's account history. The history report does not return open bets, so a price change is caught when the first ticket at the
new price is graded, usually the day after the games. Today: -110 on all 8 graded tickets since Nov 23. The scorecard's teaser line says so.

(b) is slow by design. Today's 10-2 live adds nothing. A 70-30 live run still leaves the low end above 72.4%. A 40-60 run trips it.

Each new rule runs in its own guard: a failed read of the account history never stops (c) or (d). Tests: `tests/test_elite_item3.py`.
