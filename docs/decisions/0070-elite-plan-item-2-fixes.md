# 0070: Bug fixes from the outside review and the Dec 2 review (elite plan item 2)

Date: 2026-12-16, MT. Replaces: none. Source: `docs/handoffs/2026-12-16-elite-plan/PLAN.md` item 2; Kylor approved the plan Dec 16 and
said go on item 2. Money: none. No pick rule, stake, threshold or lane state changes. Every fix is checked against the code it replaced
on the same database copy.

1. **The suite passes on a fresh clone** (`tests/conftest.py`). The two tests that needed the CollegeFootballData cache, which is not in
   git, get a bell-curve college table when the cache is missing. With the real data present nothing changes. A copy of the repo with no
   `data.nosync` at all: 487 of 487 pass (488 here; one test needs the nflverse files and skips without them).
2. **CHECK clears** (Dec 2 review proposal 4): the "found nothing" phrases now include "do not explain", "no absence", "no injur",
   "nothing explains" and "no clear reason", so the Titans +15 clear ("do not explain the gap; nothing else found") is held. The
   structured field the plan asked for already exists (`market_assumes`, required). All 6 past clears in the current format still pass.
3. **Each game's own season** (`playbook.game_season`). The NBA, college and NFL numbers used the newest season with a finished game,
   which in each sport's first weeks is last season. NBA and college now also apply the minimum games their models were fitted with
   (3 and 2), so an opener gets no number rather than last season's form. Today's 66 games: identical before and after.
4. **NBA box scores** download from the NBA pass itself (`nba_data.refresh`), not only when an NBA prop is open. Seasons after
   2026-27 get a default window (the table stopped at 2027, so next October's read would have failed). `engine check` warns when
   the newest box score is more than 36 hours old in season (a warning, never a failure: off days show as gaps too).
5. **A backup's second and later starts** (Dec 2 review proposal 2, not covered by 0056). Training flags every game the established starter
   (60%+ of the team's earlier starts, 2+ games) misses. Live, only fresh news did, so the model read most backup starts as if the starter
   played. The quarterback table now carries the training rule (`established_out`), and the live script uses it unless a news entry says
   the starter may return this week. On Dec 16 it matched training's flag on every team's latest game: the same 9 teams, sizes within
   0.6 points. It moved 9 of 16 NFL numbers this week by 1.9 to 4.5 points for the team with the backup. NBA and college: no change.
   The NFL full-game lanes are tracked at $0, and teasers do not use the model.
6. **Wording.** STATUS said "at most 0 a game" for caps that 0 turns off (decision 0041); it now says "no cap". The wind model's line
   prints its latest check beside the old result (config `latest_check`; whether to switch wind off stays Kylor's call). Decision
   0052's numbers are corrected in place, with a dated note.

Checked but left alone: `history.py` (feeds the old ratings models, which are off) and `nfl_qb`'s season (last season's starter table
is the best there is until a new season's games exist).

Tests: `tests/test_elite_item2.py`, `tests/test_doc_drift.py`.
