# 0045: Fix 0044's two bugs; name tracked picks in the recap (2026-11-30)

Kylor, Nov 30 evening, on research 30 (`docs/research/30-review-of-nov-30-changes.md`): "yes, build 0045".

Replaces: none. It fixes code that disagreed with decision 0044, and changes what Kylor reads. No lane state, stake, weight, threshold or
read time changes (decision 0041's no-tuning rule stands).

1. **A $0 tracked pick no longer takes a game's one full-game slot from a pick that can be staked** (research 30 §1, bug 1). Each game
   has two slots:
   - a staked slot, for a pick in a staked market, or a news pick in a tracked market;
   - a tracked slot, for a $0 pick in a tracked market.

   Each slot is frozen at first qualification, as before. So an NFL news pick on Friday is still issued and staked when the game got a
   $0 script pick on Tuesday. It is saved as a second row, with `|staked` added to its key when the market and side are the same. A
   college side or total keeps the slot over a bigger college team total, and that team total is still tracked beside it.

   A pick that is stakeable but comes out $0 because of a stop still holds the staked slot. `playbook.stakeable`, `playbook.is_tracked_row`,
   `grade_all`, `run`.
2. **Paper lane T1 prices every college team total**, inside the College playbook pass (`paper_lanes.log_t1_games`), as research 29
   tested it (research 30 §1, bug 2):
   - our number comes from the college script fitted on earlier seasons, moved by this season's average (market − that script) over
     every team-game already played (`playbook._t1_prior`);
   - it starts after 400 team-games of the season, research 29's warm-up. On Nov 30 that was 2,236 team-games, with a level of −0.39 points.

   It no longer reads `playbook_candidates`, which holds only each game's winning candidate.
3. **The 9am recap names each tracked pick of the last 24 hours** (up to 10) and gives yesterday's tracked results: record, units at the
   grade's size, and closing-line value after the price. `tracker.not_sent_line`.
4. **Lane lines say "sent" and "tracked, not sent"**, not "staked" and "paper" (`lanes.say_state`). A lane moved to tracked says its picks
   are still made, graded and named in the recap. The stored structure is unchanged, so this rewording is not itself a lane change.

Tests: `tests/test_decision_0045.py`; `tests/test_decision_0044.py` (one position per game now keeps the tracked pick beside the news pick);
`tests/test_lanes.py` (wording).
