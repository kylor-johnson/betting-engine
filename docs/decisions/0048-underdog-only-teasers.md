# 0048: Teaser tickets from underdog legs only, now (2026-12-01)

Replaces: decision 0047 item 2's "not before Jan 5 2027" for underdog-only tickets, and decision 0014/0019's pairing of both leg kinds into
live tickets. Names CHARTER drift guard rule 7 (a lane's state holds until its review date) and decision 0047 rule 4.

Kylor, Dec 1, on research 33's recommendation (`docs/research/33-is-it-worth-running.md` §6): "that is fine as long as these updates are
made for the macbook to run automated as it has been doing". Built on the MacBook, which runs the engine again (the Mac mini move is off for
the betting engine).

## Why the date can't wait

The NFL regular season ends Jan 3 2027. Waiting for Jan 5 means the only lane with evidence above luck can't be bet or tested live until
September 2027. The evidence isn't a few days of results: underdog legs (+1.5 to +2.5, total ≤ 49) won 78.3% (2015-17, 83-23), 78.7%
(2018-22, 107-29) and 79.5% (2023-26, 159-41) on closing lines, each above the 72.4% break-even at −110; 266-70 (79.2%, luck 74.7-83.6%)
since 2018. Favorite legs fell to 63.6% in 2023-26 (research 33 §2).

## What changes

1. **Tickets pair underdog legs only.** `teasers.ticket_legs: underdog` (values `both` / `underdog`). `teasers.tickets_to_send` pairs only
   legs with a positive line, first seen first, from different games, as before. Favorite legs (−7.5 to −8.5) are still frozen in
   `teaser_legs` and graded: tracked, not sent; `teasers.by_kind` reports them, and the record now names them as the $0 comparison.
   A ticket is still 1 NFL unit at −110, A grade. The NFL stop still counts tickets. The per-game and weekly caps stay off.
2. **The ticket text is generated from the switch.** "Only if each leg is still..." names only the underdog range; the "Why" line quotes
   research 33: underdog legs 266-70 (79.2%) since 2018 against 72.4% needed.
3. **Kill rules.**
   - At 100 graded underdog legs first seen on or after `teasers.underdog_since` (2026-12-01), a win rate below 72.4% sends one Telegram
     `system` line (`REVIEW (not a bet)`) through `playbook.lane_events`, the existing review-line path, and calls for a session review.
     The lane stays staked until Kylor decides.
   - Wagerhouse's 2-team 6-point price worse than −110: each ticket already tells Kylor to check the price before placing; stop sending
     until a session re-prices it (`teasers.price`).
4. **Already-sent tickets stand.** The Rams +1.5 / Bengals −7.5 ticket from Nov 30 is not cancelled or resent.

Nothing else changes: no other lane, weight, threshold or read time (decisions 0041, 0047). College spreads and totals and props stay as
they are until their review dates.

Documents updated in the same commit: CHARTER lanes and staked list, PLAYBOOK §4 stakes line, §6 primary method sources (text only), §9 teaser row and built row, the `config.yaml`
lane note and `teasers:` block. Tests: `tests/test_decision_0048.py`.
