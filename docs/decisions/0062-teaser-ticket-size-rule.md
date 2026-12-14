# 0062: Teaser ticket size follows a written rule (2026-12-14)

Replaces: the charter's "a teaser ticket = 1 NFL unit" (decision 0055) with a rule. The size today is still 1 NFL unit.

Kylor, Dec 14: "i am willing to do 1.5 unit plays, but only if there evidence and your projections are enough to warrant (there needs to
be some kind of way to mathematically figure that out)".

## The rule (research 40 addendum, `scripts/research40/teaser_stake.py`)

1. **The leg rate, at its pessimistic end.** Underdog legs (+1.5 to +2.5, total ≤ 49) won 362 of 459 (78.9%: nflverse 2015-2026 plus
   live since Nov 23). Two standard errors below that is 75.1%. Using only 2023-26, two standard errors below is 74.2%.
2. **Kelly at that rate.** Kelly is the stake that grows a bankroll fastest for a known edge. A ticket wins 56.3% at a 75.1% leg rate
   and pays 0.909, so full Kelly is 8.3% of the bankroll. A quarter of that, the usual margin for an edge that is estimated rather than
   known, is **2.1%** (1.4% on the 2023-26-only figure).
3. **The ticket** is 2% of Kylor's betting bankroll, rounded down to a half NFL unit, at most 1.5 NFL units (his ceiling), never below 1.
   - Bankroll under $3,600: 1 unit ($50).
   - $3,600 or more: 1.5 units ($75).
4. **The stop still holds.** At 1.5 units, the chance the NFL 10-unit stop trips over the rest of this season (about 12 tickets) is
   0.5% at the historical rate, 1.5% at the pessimistic rate and 2.8% if there were no edge at all.
5. **Re-derived** at the 100-live-leg review (`teasers.underdog_review_legs`) with the live legs added. Live legs below 72.4% at that
   review end the lane, as before.

## State

`config.yaml` `teasers.ticket_units: 1.0`. Kylor has not given a bankroll figure (`bankroll: 2500` in the config is a placeholder that
nothing reads; at $2,500 the rule gives 1 unit). It moves to 1.5 when he gives a figure of $3,600 or more. That is a one-line config
change under this note.

Code: `teasers.tickets_to_send` multiplies an A pick's stake by `ticket_units`. The NFL stop already counts each ticket's own units
(`playbook.teaser_profit_units`). Test: `tests/test_decision_0061.py::test_teaser_ticket_carries_ticket_units_decision_0062`.
