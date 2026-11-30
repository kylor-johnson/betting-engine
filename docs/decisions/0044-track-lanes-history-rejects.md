# 0044: Track, don't send, the lanes history rejects; news picks for the NFL; the agent's Pass vetoes its own news (2026-11-30)

Replaces: decision 0040 for NFL and NBA spreads, totals and team totals; decision 0035 for college team totals (college spreads and totals
stay staked); decision 0026 for NFL full-game. Every other money rule in the charter is unchanged: units, A = 1 unit, B = half, the
10-unit stops, the review line.

Kylor, Nov 30, on research 29 (`docs/research/29-proposal-review.md`): "yes to your version, build decision 0044". This is his call on lane
states, not tuning: no weight, threshold or read time changes (decision 0041's no-tuning rule stands).

## What changes

1. **NFL spreads, totals and team totals: tracked, not sent, except news picks.** `playbook.sports.NFL: full_game: paper, news_picks: true`.
   Every NFL full-game pick is still issued, frozen and graded at $0. A pick is staked and sent only when sourced news Pinnacle has not
   priced is what takes it over the minimum edge (the college "news pick" rule of decision 0029, now in a paper lane too). In one game,
   a news pick is kept ahead of a bigger script-only pick, because only the news pick can be staked. Why: the script's weight against
   the close is below 0 on 2023-2026 in all six variants research 29 tried, including games where both teams started their usual
   quarterback. QB-out sizes are measured (2.5 to 2.7 points, research 14).
2. **College team totals: tracked, not sent** (`College: paper_markets: [team_total]`). A college team-total news pick is still staked.
   Why: at Wagerhouse's real price (-115 to -125) the live rule breaks even on 2023-2026 (333-289 at -115), and 7 of 18 live picks had
   no Pinnacle close to grade against. **Beside it, paper lane T1** (`picks/paper_lanes.py`, `models.paper_lanes.t1`): the same market
   with the script's scoring level for the season corrected from games already played. It was 336-261 at -115 on 2023-2026 in research 29,
   inside its luck range, so it is tracked, not staked.
3. **NBA spreads, totals and team totals: tracked, not sent** (`NBA: full_game: paper`, news_picks stays off). Why: 0 of 14 live picks
   beat the close. The script sits about 2 points a team above the market this season, and once that is corrected there is no edge left
   (weight −0.35 ± 0.26). A 2-point cap leaves no pick. No NBA news picks: NBA news sizes are the agent's own estimates, not measured. NBA
   props stay staked.
4. **The research agent's Pass vetoes its own news number.** An `adjustments.yaml` entry counts for nothing on a game and market (spread or
   total) where the agent's latest verdict, in a decisions file dated on or after the entry's `added` day, is Pass
   (`playbook.agent_passed`). The card says so. The pick may still go out on the script alone if it clears without the news. Why:
   Oklahoma City −13 (research 28 §1).
5. **Closing-line value after the price, on one scale**, on the tracker (sent and tracked, per sport and market) and in
   `PLAYBOOK-RECORD.md` (`playbook.clv_after_price`, `clv_one_scale`). Every path back below uses this number.
6. **Daily check 11** (charter item 10): a lane marked staked whose last 2 picks or teaser tickets were both $0, for a reason other than
   the lane or market being tracked or a stop, fails `engine check` and sends one system line. No picks at all is not a failure. Picks
   and tickets from before the teaser cap fix (84e2e95, Nov 30 21:57 UTC) are not counted.

Still sent to Telegram: NFL Wong teasers, NFL props, NFL news picks, college spreads and totals (and college news picks in team totals),
NBA props. Research 29 §3: expect it to be quiet. NBA props and NFL props have sent nothing since Nov 24 (the 15-point CHECK holds them),
so NBA will rarely send anything.

## The path back (research 29 §4; a session may not shorten or swap these)

A tracked lane comes back only with Kylor's yes in a new decision note, and only on this test. "CLV after the price" = item 5.

| Lane | When to look | Comes back if | Retired (tracking stops) if |
|---|---|---|---|
| NFL full-game (script picks) | 40 graded tracked picks or Jan 5 2027, whichever is later | CLV after the price above +0.5% on them **and** `scripts/research29/fixes.py NFL` gives the 2026 season a weight ≥ 0 | the 2027 season's weight is also below 0 |
| NFL news picks (sent) | 20 graded or Jan 5 2027 | kept while CLV after the price ≥ 0 | CLV after the price below −1% at 20, or the stop trips: back to tracked |
| College team totals: live rule and T1 | 60 graded with a Pinnacle team-total close, about Jan 12 2027 | either one's CLV after the price above 0 **and** ≥ 53.5% at the price taken; if both qualify, T1 (needs code and Kylor's yes) | T1 replayed on 2027 weeks 5+ below break-even at -115 |
| NBA full-game | Jan 15 2027, then every 4 weeks | `fixes.py NBA` level variant gives 2026-27 a weight above 0 on 1,000+ team-games **and** 50 tracked picks with CLV after the price above 0 | season end with both still failing |

College spreads and totals (staked): looked at again at 60 graded (research 28). Kept if CLV after the price is above 0. Tracked if it is
below −1%.

Tests: `tests/test_decision_0044.py`; `tests/test_tuning_check.py::test_lane_states_decision_0044`.
