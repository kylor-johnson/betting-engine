# 0047: The early-week NFL lane reads the week once it is posted; teaser legs split by underdog and favorite; results by pick timing; lane states hold until their review date (2026-11-30)

Replaces: decision 0036's F1 window (Sunday 5pm to Tuesday 6am Mountain). Adds a drift-guard rule to the charter. No stake, threshold,
weight or lane state changes: what is sent to Telegram is exactly what it was under 0044 and 0045. Decision number 0046 is left for
research 31's proposed fixes, which are not built.

Kylor, Nov 30, on research 32 (`docs/research/32-pro-methods-and-modern-game.md`): "build the F1 fix and the other three".

## What changes

1. **F1 (early-week NFL against public ratings) can fire** (bug fix, `paper_lanes.log_f1`). The Prediction Tracker posts the new week on
   Tuesday or Wednesday (the saved files switch between Nov 24 08:17 and Nov 25 16:55 MT), so the old Sunday-to-Tuesday window only ever saw
   last week's played games: 0 picks since Nov 24. The lane now has no weekday window. On every read it freezes a $0 pick for each game
   in the ratings file that Wagerhouse lists and that is still 48+ hours from kickoff (code default `f1_min_hours`, not in config, so the
   pick-settings fingerprint and readiness clock are unchanged). While the saved file lists no such game, it is fetched again at most every
   3 hours, so a new week is picked up within hours of being posted. Replayed on Nov 25 with that day's file and our stored Wagerhouse lines,
   it would have issued 5 picks. That is research 24's test (ratings against the early number). It is still $0 and off at 150 graded unless
   closing-line value is above zero.
2. **Teaser legs split by kind, at $0** (`teasers.by_kind`). The teaser record (status table, card) now shows underdog legs (+1.5 to +2.5)
   and favorite legs (−7.5 to −8.5) separately, each with its luck range (from 10 graded legs), plus what underdog-only tickets would have
   done with the same pairing. Why: since 2018, underdog legs won 78.6% (250 of 318) and favorite legs 68.9% (102 of 148), and 63% since 2024;
   break-even is 72.4% (research 32 §2, confirmed by two independent counts). Live tickets are unchanged and still use both kinds. Sending
   underdog-only tickets would be a money rule: it needs its own decision note that Kylor asks for, looked at no earlier than Jan 5 2027 (the
   NFL path-back date) under rule 4.
3. **Results by pick timing on the tracker** (`tracker.timing_lines`). There is a new section, "Closing-line value by how early the pick was
   issued": under 6 hours, 6-24 hours, 1-3 days and 3+ days before the start, sent and tracked, all full-game markets, after the price. Why: picks first
   issued in the last 6 hours were at −1.7% on 23, and picks issued 3+ days early were about even (research 32 §3; a lead, not a result).
4. **A lane's state holds until its review date** (CHARTER, drift guard item 7). A lane moves between staked, paper and shown only on its
   written path-back date and test (decision 0044's table), when a stop trips, or to fix a bug. A session may propose a change earlier, but it
   is built only with a decision note Kylor asked for that names this rule and says why the date can't wait. Why: between Nov 23 and Nov 30 the lanes flipped
   between sent and tracked five times (0025, 0026, 0035/0038, 0040, 0044), each time on days of results.

Text fixed in the same commit (decision 0041 removed the one-unit-a-game cap, but three places still stated it; research 31): CHARTER Money,
the playbook card header (now generated from `game_cap_units`), the tracker's "not sent" cell, and a config comment.

Tests: `tests/test_decision_0047.py`; `tests/test_paper_lanes.py::test_f1_side_and_timing`, `::test_f1_matches_only_listed_upcoming_games_far_enough_out`.
