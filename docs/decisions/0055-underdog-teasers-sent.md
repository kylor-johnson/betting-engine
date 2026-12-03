# 0055: Underdog-only NFL teaser tickets sent again (2026-12-02)

Replaces: decision 0054 for teasers only (`teasers.real_money: false`). Everything else in 0054 stands: every other lane is tracked, not sent.
Names CHARTER drift guard rule 7: the lane changes state before a review date because Kylor asked, on evidence that is already a passed
test, and because the NFL regular season ends Jan 3, so waiting means no live record until next September.

Kylor, Dec 2 (after `docs/handoffs/2026-12-02-direction/POV.md`, question 1, example ticket Jaguars +2.5 to +8.5 with Giants +1.5 to
+7.5, 1 unit ($50) at −110): "yes send teasers".

## Why this lane and no other

- It is the one lane whose test is already passed on history: underdog legs (+1.5 to +2.5, total ≤ 49) won 266-70 (79.2%) since 2018,
  luck range 74.7-83.6%, above the 72.4% break-even in every era (research 33). No model is involved: the legs are a rule on Wagerhouse's line.
- The model critiques that led to 0054 did not cover teasers (`_review.md` section 5).

## What changes

- `teasers.real_money: true`. Tickets stay underdog legs only (decision 0048); favorite legs stay tracked at $0.
- Stake: 1 NFL unit ($50) a ticket, Wagerhouse's 2-team 6-point at −110 (unchanged money rules).
- Kill rules unchanged: 100 graded underdog legs since Dec 1 below 72.4% = a Telegram review line; Wagerhouse's price worse than −110 =
  stop sending.
