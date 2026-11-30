# 30. Review of everything changed on Nov 30 (decision 0044) (Mon Nov 30, 2026)

Handoff: `docs/handoffs/2026-11-30-review-of-todays-changes.md`. Review only. Nothing in `src/`, `ops/`, `config.yaml`,
`adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md` changed, and I took no lock. Scripts are in `scripts/research30/`. Data: a copy of
`engine.duckdb` taken at 4:17 pm MT (23:17 UTC). I worked from the code and the database first and read research 26 to 29 only after
that.

## What to do (read this on your phone)

**Keep 0044, but fix two bugs before you judge it.** It is not "too soft" because of a bad call. It is soft because the full-game models
have no edge, and that is true. But two bugs make it quieter than it should be, and they hit exactly the paths 0044 was counting on.

- **Bug 1: a $0 tracked pick blocks the bet that should replace it.** The engine allows one full-game position per game, and once that
  position is taken it is frozen. A $0 tracked pick takes it. So when an NFL game gets a $0 script pick on Tuesday and a QB is ruled out
  on Friday, the news pick (the only NFL full-game bet left) is never issued. The same rule lets a $0 college team total take the slot
  from a staked college side on the same game. I reproduced both (`scripts/research30/news_pick_blocked.py`). Research 29 promised you
  "0 to 2 NFL news picks a week". With this bug it is close to 0.
- **Bug 2: the new college paper lane (T1) writes nothing.** It waits for 100 college team-games this season, and it has 50. It also reads
  the wrong rows: only the team totals that won their game's slot, not all of them. So even when it starts, it is not the test research
  29 ran.
- **Yes, everything else is tracked.** $0 picks are still issued, frozen, graded, counted on the tracker and counted in the 9am recap.
  Nothing that was graded before is ungraded now. But the recap only gives a count ("3 paper picks: …"), not the picks. That is why it
  feels like it vanished. A list would fix that and costs nothing.
- **Was the evidence strong enough to stop sending? Yes, for NFL and NBA.** I re-ran the NFL history and got the same numbers. I also ran
  one new check nobody ran today: on every live candidate since Nov 23, did the market move toward our number? NFL 15 toward, 17 away.
  NBA 20 toward, 43 away. College 61 toward, 64 away. A model with an edge pulls the line its way, and none of these do.
- **The middle ground (smaller stakes, 5%+ edges only, college team totals where Pinnacle posts one, a looser props CHECK):** none of
  them has evidence behind it. If you want some action back anyway, the cheapest is a quarter unit on NFL script picks, about $8 a week
  in expected cost. I would not do it.

What Telegram carries under my recommendation: NFL teasers, NFL news picks (once bug 1 is fixed), college spreads and totals, college
team-total news picks, NFL and NBA props (rare: the CHECK holds them). The recap names every tracked pick.

---

## 1. Is it really tracking everything?

### No read has run under 0044 yet

0044 was committed at 23:11 UTC (4:11 pm MT). The last hourly read before my copy was at 23:02 UTC. So every pick in `playbook_picks`
predates it. There are 75 picks, and only one is $0 (a Nov 24 "already on this game" backfill). The three picks of Nov 30 (Detroit and
Sacramento team totals, college Over 40) went out staked under the old rules.

### Simulated read under the live config

`scripts/research30/simulate_read.py` runs `playbook.run()` for all three sports on a copy, with `send=False`.

- **At 23:05 UTC:** nothing new. Every game that qualified already had its frozen pick.
- **Same time, future picks deleted from the copy so they re-price:** 7 college picks re-issued, all staked ($12.50), all sides and totals.
  NFL and NBA had **no A or B candidate at all** right now (`scripts/research30/grades_now.py`). Today's state can't show a tracked pick
  being written. The NFL week-14 lines are too fresh, and the NBA slate's candidates were C.

So I proved the tracked path from the code, plus the tests and the bug script.

### The tracked path, step by step

| Step | Does a $0 tracked pick get it? | Where |
|---|---|---|
| Issued and frozen | Yes. `run()` inserts it whatever the stake, with `paper_reason` "NFL … tracked, not sent" or "this lane is not staked". | `playbook.py` `run`, `_paper_or_staked` |
| Saved | Yes, in `alerts_sent` as kind `paper`, not delivered. | `_send_and_save` |
| Graded | Yes. `grade()` grades every pick "staked or paper", with `nominal_profit` at the grade's size. | `playbook.grade` |
| 9am recap | **Count only:** "Not sent in the last 24 hours: N paper pick(s): reason …". It doesn't name the picks. | `tracker.not_sent_line` |
| Tracker | Yes. New column "Tracked, not sent: value after the price" per sport and market. | `tracker.clv_lines` |
| Card | Yes. The lane's line says "tracked, not sent (issued and graded at $0; decision 0044)". | `playbook.card` |
| Candidates for the weight re-fit | Unchanged. But note this table holds **only each game's winning candidate per read**, not every A/B/C candidate. | `log_candidates` gets `grade_all`'s output |
| Paper lane T1 | **No rows.** `t1_level` finds 50 team-games, and the gate is 100. | `paper_lanes.log_t1` |

Is anything that used to be scored now not scored at all? Not for the lanes 0044 paused. But two things are new and never scored:
NFL news picks on games that already carry a $0 pick (bug 1), and T1 (bug 2).

### Bug 1 in detail (code disagrees with decision 0044)

`run()` skips any game that already has a full-game row:
`if con.execute("SELECT 1 FROM playbook_picks WHERE event_id=? AND market <> 'prop'", ...): continue`.

0044 says "in one game, a news pick is kept ahead of a bigger script-only pick". `grade_all` does that **within one read only**. Across
reads, the first $0 pick wins forever.

`scripts/research30/news_pick_blocked.py` drives the real `run()` twice with the live config:
1. Tuesday: a script-only B side is issued at $0.
2. Friday: a QB-out news pick clears the bar on the same game. **It is never issued:** "news pick issued on Friday: False".

The same script shows the college case. In one read, a college team total at 6% and a college side at 4.5% on the same game: the slot goes
to the **team total at $0**, and the staked side is dropped. Before 0044 both markets were staked, so the slot didn't matter.

How much it costs: last week 8 NFL full-game picks were issued on about 14 games, mostly days before kickoff. Most NFL news lands later
(Wed-Sat practice reports, Sunday inactives). So most NFL games will be locked before their news arrives. In college, 18 of 44 picks
last week were team totals, and every one of those games now gives up its slot to a $0 pick.

### Bug 2 in detail

- **T1 never starts.** `log_t1` returns 0 when `t1_level` has fewer than 100 college team-games. It has 50 (one week of candidates since
  Nov 24). Championship week adds about 10, and bowls add more. My guess is late December before it writes anything, and by then the T1
  test at 60 graded can't be met by Jan 12.
- **It reads a filtered sample.** It reads `playbook_candidates`, which only holds each game's winning candidate per read. So:
  - its level is averaged over team totals that were picked *because* the script was far from the market;
  - it only sees a team total when that team total was its game's best market.

  Research 29's T1 used every team total. So the live T1 isn't the lane 0044 described.

## 2. Was the evidence strong enough to stop sending?

What I re-ran or added. Every result has its luck range, and each item says how many variants I tried.

- `scripts/research29/fixes.py NFL`: research 29's six variants. Same numbers exactly. The live rule went 133-145 (47.8%, luck ±5.9%,
  −8.5% a bet). Not one variant reaches break-even. I didn't add variants.
- `fixes.py College` stopped in my session with an environment error before printing anything, so I haven't re-checked the college
  history. I take research 29's college numbers as theirs, not mine.
- `scripts/research30/live_clv.py`: closing-line value after the price, on one scale, per lane. My own computation from
  `playbook_picks` + `playbook_grades`.
- `scripts/research30/move_toward_us.py` (new, one pre-set test with 12 cells): on every live A/B/C candidate of a game already started,
  did the market move from its first read toward our own number by the last read? This is the test of the charter's promise ("early
  enough that I'm the one holding the good number"), and it doesn't depend on any history replay.

**Live, closing-line value after the price (one scale), Nov 23-30**

| Sport | Market | Graded | W-L | Units | CLV after the price (±2 s.e.), picks | Beat the close |
|---|---|---|---|---|---|---|
| NFL | sides + totals | 4 | 2-2 | −0.09 | +1.1% (±3.6), 4 | 3/4 |
| NFL | team totals | 4 | 3-1 | +0.91 | +2.6% (±1.5), 4 | 4/4 |
| NFL | props | 4 | 2-2 | +0.04 | −2.1%, 2 | 0/2 |
| NBA | sides + totals | 3 | 1-2 | −0.55 | −3.4% (±2.0), 3 | 0/3 |
| NBA | team totals | 8 | 2-6 | −2.13 | −4.9% (±1.7), 7 | 0/7 |
| NBA | props | 5 | 3-2 | +0.24 | −3.0% (±0.4), 5 | 0/5 |
| College | sides + totals | 20 | 10-10 | −0.45 | −0.3% (±1.6), 20 | 9/20 |
| College | team totals | 18 | 9-9 | −0.16 | −1.8% (±1.5), 11 | 2/11 |

**Did the market move toward our number? (all live candidates, first read to last read before the start)**

| Sport | Candidates | Toward ours | Away | Average move toward ours (points, ±2 s.e.) |
|---|---|---|---|---|
| NFL | 33 | 15 | 17 | −0.31 (±0.49) |
| NBA | 68 | 20 | 43 | −0.66 (±0.33) |
| College | 150 | 61 | 64 | −0.14 (±0.17) |

### Lane by lane: the best case for staking it, then my verdict

**NFL spreads, totals and team totals (now tracked except news picks).**

The best case for staking:
- It's the only full-game lane whose live close is positive: 7 of 8 beat it, team totals +2.6%.
- PLAYBOOK §4 waits 4 weeks and 40 picks before cutting a principle, and this has had one week.
- The history replay bets at the close. That gives no credit for being early, which is the charter's whole idea.

**Verdict: keep it tracked.**
- The live positives are 8 picks. The biggest came from Wagerhouse's price (Cowboys team total: price part +4.2%), and a price gap
  alone is never a reason (charter).
- The 4-weeks-and-40-picks rule exists for principles with no history. This one has 2,826 team-games, negative on 2023-26 in every
  variant.
- My early-number test answers the timing objection directly: the NFL market doesn't drift toward our number (15-17).

**NBA spreads, totals and team totals (now tracked, no news path).**

The best case for staking: last season's replay team totals went 54.3%, and one week is 15 picks.

**Verdict: keep it tracked.** This is the clearest of the three:
- live, 0 of 10 beat the close;
- the money agrees (−2.7 units);
- the market moved away from our number 43 times to 20;
- the level problem (+2 points a team) explains it.

**College team totals (now tracked).**

The best case for staking:
- They are a third of college volume.
- The replay beat −110 (53.2% on 976).
- It's the busiest college month.

**Verdict: keep them tracked.**
- They have to beat −115 to −125.
- Live, 2 of 11 beat the close.
- Live team totals barely moved either way (12 toward, 11 away).

**College spreads and totals (still staked, your choice in 0035).** 0044 left these alone, and I'm not recommending a change. But you
should know that by the yardstick used on the NFL, they would be tracked too:
- live CLV after the price is −0.3% (±1.6);
- college sides went 26 toward our number and 27 away;
- research 29's history shows sides 56-59.

Research 28's "8 of 9 college sides moved our way" counted issued picks only. On every candidate it is a coin flip. The look at 60
graded picks (about Jan 12) is a real test.

### Did the sessions over-read, mix scales or anchor?

- **Scales:** fixed. Research 28 caught the mix, and 0044's `clv_after_price` is right. I checked its arithmetic against the test and
  against my own table.
- **Over-reading:** the stops rest on history, not on the one live week. That is the right way round. The one over-read went the other
  way: research 28's "college sides 8 of 9" was quoted in research 29 and in 0044's path-back table as support for keeping college staked.
- **Anchoring:** yes, in one place that matters. Research 28 proposed the NFL news path. Research 29 checked that the code "already
  supports it" by reading `grade_all` and `_paper_or_staked`. Nobody followed a pick across two reads, so bug 1 passed through three
  sessions and the tests. The tests check `grade_all` one read at a time (`tests/test_decision_0044.py`).
- **"Fix instead of stop":** research 29 tested level, results-level, a 2-point cap, recent seasons and usual-QB games. I don't see a fix
  it missed that the data supports. The one test it didn't run is the early-number test above, and it points the same way.

## 3. Did it go against what you asked for?

- **Charter purpose and decision 0040 ("every model pick is a real bet").** 0044 replaces 0040 for these lanes, with your yes, and says so.
  That's allowed: newest decision wins (charter). It's still in the spirit of the charter, because the model's picks are still made and
  graded. Only the money stopped.
- **Decision 0041 (no tuning).** No weight, threshold or read time changed. I checked the config diff: only lane states, `paper_markets`,
  `news_picks` and T1. That's a lane decision you made, not tuning.
- **Were you told how quiet it would get?** Mostly yes. Research 29's phone page had the table ("NBA about 0", "College about 4"). Two
  things were wrong or unclear:
  1. the NFL estimate (0 to 2 news picks) didn't account for bug 1;
  2. the Telegram lane line uses the word "PAPER", which you said you don't use (see §5).
- **"CANNOT START DRIFTING."** The status table, cards, charter and playbook all agree with the config (I diffed them). Drift guard item 3
  (switching off is an event, with a note) was followed. The drift is in the two bugs: the documents describe an NFL news path and a T1
  lane that don't work as written.

## 4. Too soft? The middle-ground options

All of these are money rules: each one needs a decision note you ask for. Costs are average expected cost. Week-to-week swings are several
times larger.

| Option | What it costs a week | Evidence for it | My view |
|---|---|---|---|
| Send the paused lanes at a quarter unit | NFL about 8 picks × $12.50 × −8.5% ≈ **$8**; NBA about 13 × $6.25 × −4.9% ≈ **$4**; college team totals about 18 × $6.25 × −1.8% ≈ **$2** | None: every lane is negative by history or by the close | Only if you want action for its own sake. NFL is the one I'd pick then, because its live close is the least bad. |
| Keep CHECK-free picks with 5%+ edge only | Live: 11 picks, 7-4, +1.30 units, CLV after the price +1.0% (±3.1) on 9. At 3-5%: 46 picks, −1.6% (±1.0) | One split, tried after the fact: inside luck | No. It's a threshold change the data can't support yet. Track it: it's a column away on the record. |
| College team totals only where Pinnacle posts one | Live: those 11 went 2 of 11 beating the close, −1.8% | Against | No |
| Loosen the props CHECK | All 9 held props since Nov 24 were 16 to 35 points of chance from Pinnacle. Live props: 0 of 7 beat the close | Against: the props model is the thing that's off, not the CHECK | No |
| **Name every tracked pick in the 9am recap** (with yesterday's results) | $0 | It's what you asked: "is it tracking everything?" | **Yes.** A reporting change, not a money rule. |

My pick: none of the money options. Fix bugs 1 and 2, and make the recap list tracked picks by name. Then the quiet you see is the
model's real state, and you can watch the tracked lanes earn their way back on their written tests.

## 5. Bugs and drift in 8bbd7a0

| # | Finding | Proof | Severity |
|---|---|---|---|
| 1 | A $0 tracked pick freezes the game's slot. It blocks later NFL news picks, and same-read and later staked college sides and totals. | `scripts/research30/news_pick_blocked.py`; `playbook.py` `run` (the `SELECT 1 … market <> 'prop'` guard) and `grade_all` ranking by edge | **High:** it disables 0044's main NFL path |
| 2 | T1 writes nothing (`n_games` 50 < 100), and it reads only per-game-winning candidates. | `paper_lanes.t1_level` on the copy: (−1.38, 50) | Medium: the college path back can't be measured by Jan 12 |
| 3 | The lane-change line says "now PAPER (was staked)" and "model playbook script is now paper (was staked by choice)". It doesn't say "tracked, not sent", why, or that team totals are in "spreads and totals". | `lanes.check_changed` on a copy (text below) | Low, but it's the one message you'll read |
| 4 | `playbook_candidates` holds only each game's winning candidate per read. Research 29 handoff and `log_candidates`' docstring say "every A/B/C candidate". The weight re-fit in `PLAYBOOK-RECORD.md` is fitted on that filtered set. | `count(*)` per event ≤ 5, one market per read | Low today (the paths back use `fixes.py`, not the re-fit). Worth knowing before any re-fit. |
| 5 | The recap counts tracked picks but doesn't name them. | `tracker.not_sent_line` | Low: it's the cause of "is it tracking everything?" |
| 6 | Tests miss multi-read behaviour (bug 1). | `tests/test_decision_0044.py` calls `grade_all` once | — |

Everything else checked out:
- `tracked_market`, `_paper_or_staked`, `agent_passed` (with its date rule), `clv_after_price`, check 11's `EXPECTED_ZERO` strings
  against the real `paper_reason` texts, and the recap regex against `units_text(0, 0)` = "0 units ($0)" all do what the note says.
- The charter, playbook, agent prompts, config comments and status table agree with each other.
- 355 tests pass.

The lane-change line the next read will send (simulated on a copy, `lanes.check_changed`):

```
LANE CHANGED (not a bet)
- College football spreads and totals: now STAKED (TEAM TOTALS PAPER; NEWS PICKS STAKED) (was staked).
- NBA spreads and totals: now PAPER (was staked).
- NBA spreads and totals: model playbook script is now paper (was staked by choice).
- NFL spreads and totals: now PAPER (NEWS PICKS STAKED) (was staked).
- NFL spreads and totals: model playbook script is now paper (was staked by choice).
Table: docs/lanes/STATUS.md and the board.
```

## 6. The build, in one commit (a plain-bug fix under 0041, plus one reporting change)

None of this changes a lane state, a stake, a weight or a threshold. Bugs 1 and 2 are code that disagrees with decision 0044. Item 4 is
wording. Item 5 is reporting. It needs a short decision note (0045) because it changes what you see, not what you bet.

1. **Separate slots for staked and tracked picks** (`playbook.py`):
   - `grade_all`: one-per-game keeps the best *stakeable* candidate, ranked by (grade, news pick, edge). A stakeable candidate is
     `not tracked_market(st, market) or (news_pick and st["news_picks"])`. It also keeps, separately, the best tracked candidate when that
     is a different market and side.
   - `run`: the freeze guard becomes "skip if this game already has a staked full-game pick; skip a tracked candidate if the game already
     has a tracked one". A $0 row never blocks a stakeable one.
   - The one-unit-a-game rule isn't affected: it counts dollars, and the $0 row has none.
   - Test: the two cases in `scripts/research30/news_pick_blocked.py`, as `tests/test_research30.py`. Two reads for the NFL case, one read
     for the college case. Expected: the Friday news pick is staked; the college side is staked and the team total tracked.
2. **T1 reads every college team total.**
   - In the College playbook run, pass the full `candidates(...)` list (before `grade_all`) to a new `paper_lanes.log_t1_from(con, cfg,
     now, cands)`.
   - Compute `t1_level` from every college team total already played that season. Do it from `line_snapshots` / team-total snapshots and
     `playbook`'s own numbers saved per read in a new `t1_seen` table, the same no-look-ahead rule as research 29's `level`.
   - Lower the start gate to research 29's warm-up (400 team-games over the season, counted from every team total, not winners).
   - Test: a slate where the team total loses its game's slot still produces a T1 row.
3. **Check 11 is unchanged.**
4. **Lane-change wording** (`lanes.diff_text`, `lane_state` display only, not the stored structure): show "tracked, not sent" for
   `paper`, and add the reason note from config. Proposed line for 0044 (send it by hand once if the auto line has gone out already):

   > LANE CHANGED (not a bet, decision 0044). Still sent: NFL teasers, NFL and NBA props, NFL news picks (a QB or starter out that
   > Pinnacle hasn't priced), college spreads and totals, college team-total news picks. Now tracked, not sent (made and graded at $0,
   > listed in the 9am recap): NFL spreads, totals and team totals; NBA spreads, totals and team totals; college team totals. Each comes
   > back only on its written test (research 29 §4) and your yes.

5. **Recap names tracked picks** (`tracker.not_sent_line`): up to 10 lines "Tracked: <sport> <pick> (<price>), <reason>", then
   "Yesterday's tracked results: W-L, units at the grade's size, CLV after the price".

Decision note text (0045):

> 0045: Fix 0044's two bugs; name tracked picks in the recap (2026-12-0X). Replaces: none (fixes code that disagreed with 0044). A $0
> tracked pick no longer takes a game's one full-game slot from a stakeable pick: a news pick in the NFL, or a college side or total, is
> issued and staked even when the game already carries a tracked pick (research 30 §1, bug 1). Paper lane T1 reads every college team
> total and starts after research 29's warm-up (bug 2). The lane-change line says "tracked, not sent". The 9am recap names each tracked
> pick. No lane state, stake, weight, threshold or read time changes (decision 0041).

## How to re-run

```
cp data.nosync/engine.duckdb <scratch>/r30.duckdb
export UV_PROJECT_ENVIRONMENT=.venv.nosync
uv run python scripts/research30/news_pick_blocked.py                    # bug 1, in-memory, sends nothing
uv run python scripts/research30/grades_now.py <scratch>/r30.duckdb       # what qualifies right now, per sport
uv run python scripts/research30/simulate_read.py <scratch>/r30.duckdb    # one playbook pass per sport on the copy, send=False
uv run python scripts/research30/live_clv.py <scratch>/r30.duckdb         # live CLV after the price per lane
uv run python scripts/research30/move_toward_us.py <scratch>/r30.duckdb   # did the market move toward our number
uv run python scripts/research30/edge_buckets.py <scratch>/r30.duckdb     # 3-5% vs 5%+ edges
uv run python scripts/research30/college_crowding.py <scratch>/r30.duckdb # college slot winner per game on the current slate
```

Tests tried: the early-number test (1 test, 12 cells), the edge split (2 buckets, chosen from the handoff before I looked), and research
29's six NFL variants re-run unchanged. Nothing tuned. Nothing changed live.
