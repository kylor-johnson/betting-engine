# Betting engine: verify the outside review, define "safe to bet", and a priority plan

## Context

Kylor asked for a concrete plan that gets the engine to where real money is justified. An outside reviewer read the repo and listed
strengths, seven gaps and five priorities. My job: verify each claim against code, data and commits; write a pre-registered go/no-go bar
per lane; then a priority plan and a one-page bottom line. Ground rules: plan mode only. No code, lane-state, commit or push until
approved. Never suggest a specific bet. After approval, this plan is copied to `docs/handoffs/2026-12-16-elite-plan/PLAN.md` as the
first step.

**The honest answer up front:** the model core does not beat the market. The tests show it adds nothing over Pinnacle's own line (Pinnacle
is the sharpest bookmaker; its last line before kickoff, "the close", is the best free estimate of the true odds). Only one lane has an
edge with real evidence behind it: underdog-only NFL 2-team 6-point teasers at Wagerhouse's flat −110. That edge comes from how
Wagerhouse prices teasers, not from handicapping. Everything else is a $0 benchmark until it clears a written bar. The bars below are set
so that most lanes will never clear them, and that is the point.

Kylor's money answers (Dec 16):
- No bankroll figure.
- A unit is $50 in every sport, but NBA and college get $50 only once one of their lanes is proven.
- Hard stop at a 20% loss.

Because there is no bankroll, every stop and cap below is in units. The notional bankroll is 50 units, so 1 unit = 2%, which matches
decision 0062's teaser math. 20% of that is a **10-unit ($500) hard stop.**

---

## 1. Verification of the outside review

Method:
- A fresh clone of local `main` (a60d8f5).
- A copy of `engine.duckdb` taken Dec 16 ~1:50 PM MT.
- Re-runs of `scripts/research40/luck.py` and `movetest.py`, plus my own recount of the teaser legs from `nflverse_games.csv`.
- The NFL spread and total walk-forwards (`critique-nfl-spread/wf.py`, `critique-nfl-total/01`, `15`) re-run through
  `critique-review/run_patched.py`. Both reproduced: NFL spread 2023-26 weight −0.416 ± 0.14 on 871 games (2019-22: +0.025 ± 0.124);
  NFL totals weight 0 in 6 of 8 seasons.
- Everything ran in scratch. Nothing in the repo or in `data.nosync` was written.

**The biggest thing the reviewer missed: they read a stale copy.** GitHub `origin/main` stops at Dec 14 8:18 AM (76b3d95). Local `main` is
40 commits ahead: 15 of those are work, 25 are scheduled output. So the review never saw:
- research 40 (luck or edge; Wagerhouse's line against its price; other books);
- research 41 (Sharp props);
- research 42 (college basketball, pre-registered);
- decisions 0061-0067: the CLV-first recap; **0062, quarter-Kelly teaser sizing**; **0063, the move test as step one of the path back to
  money**; 0064; 0065; **0066, a build freeze to about Jan 4**; 0067.

That is why the review says 341 commits, 60 decisions and 39 research notes (local: 381 commits, 67 decisions, research through 42), and
why it calls staking "no Kelly".

### What's strong

| Claim | Verdict | Evidence |
|---|---|---|
| Walk-forward, held-out and pre-registered tests; leakage caught | **Confirmed** | Research 42 pre-registered (55f1ced) before its results (7e66dbd). Leakage notes: `_review.md` §2 (Bovada close `college_script.py:33`, DraftKings opener look-ahead). CHARTER locked rule "tests never look ahead" |
| CLV against Pinnacle's close is the scorecard; picks frozen with "don't bet past"; weekly pipeline built | **Confirmed, with a flaw** | `playbook_picks.dont_bet_past`, `reports/scorecard.py`, decision 0057 self-review, launchd jobs. Flaw: side and total CLV ignores Pinnacle's closing *price* (gap 2) |
| Lead 1: underdog teaser legs 79.2% since 2018 against 72.4% | **Confirmed, reproduced independently** | My recount (+1.5 to +2.5 dogs, 6 points, total ≤ 49): 2018-now 269/339 = **79.4%** (±4.4); 2015-now 352/447 = **78.7%** (±3.9); 2023-now 162/203 = 79.8%. Above 72.4% in every era. Live underdog legs 10-2 |
| Lead 2: the NFL QB news desk | **Overstated** | The evidence is base rates plus 3 hand-picked "we were first" cases (POV §3). Live: 9 QB news events Dec 3-15 (`news_events`), and **0 news picks issued** (no `playbook_picks.why` mentions news since Dec 2). It is a hypothesis with plumbing, not a lead with results |

### Gaps

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1a | NFL spreads weight −0.43 ± 0.14 on 842 games; staked picks would have gone 6-23 | **Confirmed, re-run today** | `critique-nfl-spread/wf.py`: 2023-26 **−0.416 ± 0.14 on 871** (the extra games are 2026's); 2019-22 +0.025 ± 0.124. The 6-23 is from `_review.md` §2 (`rule.py`), not re-run |
| 1b | NFL totals weight 0 in 6 of 8 seasons | **Confirmed, re-run today** | `critique-nfl-total/01_walk_forward.py`: the total weight is 0.0 in 2019, 2020, 2021, 2024, 2025 and 2026; 0.21 in 2022; 0.057 in 2023 |
| 1c | NBA sides 0.02, NBA totals 0, college sides 0.08 | **Right direction; exact figures depend on the source** | Dec 2 review: NBA spread −0.115 ± 0.059, college spread +0.027. Move test today: NBA side +0.069 ± 0.088, NBA total **−0.080 ± 0.064** (wrong way), college side −0.005 ± 0.047. None is anywhere near the 0.2 needed |
| 1d | 78 live picks 40-38, +0.28u, luck ±9.1 | **Confirmed, and understated** | `TRACKER.md:9`. It includes 3 teaser tickets. Playbook picks alone (staked Nov 23-Dec 2): 75 picks, 38-37, **−0.28u**, CLV after the price **−1.3% ± 0.8 on 65**: worse than zero beyond luck, not "inside luck" |
| 1e | Some lanes stayed staked after failing their own tests | **Confirmed** | Decision 0049 (Dec 2) re-staked NFL sides and totals while stating the weight was "below 0 on 2023-2026 in every variant". Reversed the same day by 0054. NBA full-game stayed staked through Nov 30 with 0 of 14 beating the close (research 28) |
| 2a | NFL totals: +0.79 of CLV from the opener while going 65-65 | **Confirmed** | `_review.md` §2 NFL total F2: +0.79 ± 0.31 points of CLV, 65-65, −0.24 ± 0.22 against the score |
| 2b | Sides and totals not graded on Pinnacle's closing price | **Confirmed, still open** | `playbook.py:1912-1917` reads only `home_spread`/`total` at the close. `clv_after_price` (`:1808-1816`) treats the close as 50/50 at its line. A bet into a −125 close is credited as if it were −110 |
| 2c | No results check beside CLV | **Mostly confirmed** | The move test (0063) is a better luck-free check than results, and research 40 has "wins the close expected". But `reports/scorecard.py` prints only the record + CLV + move test. No results-against-expectation line |
| 3a | `season = max(...)` at ~821, 851, 931 | **Confirmed at exactly 821 (NBA), 851 (College), 931 (NFL); latent** | Live rows use the newest *finished* season and skip the training filters: college `_usable` needs ≥2 games (`college_script.py:157`), NBA ≥3 (`nba_script.py:120`). It misfires in each sport's opening weeks (Aug-Oct 2027), not now. Same pattern in `history.py:31` and `nfl_qb.py:137` (check those too) |
| 3b | CHECK clear relies on a word list, `valid_clear` ~425 | **Confirmed** | `playbook.py:422-433`. `NOTHING_FOUND` lacks "nothing explains", "no absence", "no injury". Proposal 4 from Dec 2 (the Titans +15 test) was never built. Low stakes today (every lane is $0) |
| 3c | NBA box scores refresh only when props are graded | **Confirmed, latent** | The only automatic download is `nba_props.py:497` inside `grade()`, and it returns early when no NBA prop is open. Otherwise it's the manual `engine nba-history` (`cli.py:923`). It works today only because NBA props are still evaluated |
| 4 | Clean clone: 440 pass, 2 fail | **Confirmed in kind** | On local `main`: **457 pass, 2 fail**, the same two tests. Cause: `ValueError: too few past games near a line` from `pricing.py:41`, because `stale.landings()` reads `data.nosync/raw/nflverse_games.csv` and the CFBD cache, which aren't in git |
| 5 | Process outgrew the edge: lanes flipped 5 times in a week; ~2,000-line playbook; doc drift | **Confirmed, plus more drift** | CHARTER drift guard 7 records the 5 flips itself. `playbook.py` is 1,997 lines. STATUS still says wind "passed a test, weaker lately" (`config.yaml:146`) after 0058's held-out +0.19 ± 0.80. It still says props "at most 0 a game and 0 a week" (`lanes.py:71` renders the "off" value 0). **New:** STATUS's per-lane CLV (`playbook.py:1750-1769`, `avg(clv_chance)`) mixes before-price and after-price scales. NFL shows "+2.7% on 9" while the one-scale after-price figure is negative |
| 6 | Data limits | **Confirmed** | One book (CHARTER, locked). Other books are *read* since Dec 3 (Action Network: FanDuel, BetMGM, bet365, BetRivers, consensus, opener), about 45 NFL, 46 college and 72 NBA events so far. No Circa. No college injury feed (STATUS parity table). 9 NFL news events in two weeks |
| 7 | Flat staking, no Kelly, no caps, no correlation haircut | **Partly wrong** | Teasers already use quarter Kelly: 0062, 2% a ticket at the pessimistic leg rate. Model lanes are flat A = 1u, B = 0.5u. No per-game, day or shared-cause caps: 0041 turned them all off. No correlation haircut: confirmed |

### What else the reviewer missed (still open from the Dec 2 review)

- **Props CLV still drops moved closing lines.** `prop_close` returns no chance when `cl != line` (`playbook.py:1975`). So losing props
  whose line moved are missing from CLV. Dec 2 proposal 3, never built.
- **Dec 2 proposals 2, 5, 6, 7 and 11 are still open.** Proposal 2: live `qb_pts` for a backup's 2nd+ start; I need to confirm whether
  0056 covered it. Only proposals 1, F6 and F6b were built (0056).
- **The news-pick path may not be able to fire.** Research 31 found it never fired in 65 alerts. Now: 9 events, 0 picks. A gate of "30
  news picks" is unreachable if the path is blocked. It has to be diagnosed before Jan 5.
- **The Dec 3-16 multi-book data is already partly looked at** (research 40 compared books on our 64 picks). A clean steam test must use
  only data after its pre-registration commit.

### Numbers reproduced (Dec 16 copy)

- **Move test** (share of our disagreement Pinnacle's close later moved toward, ±2 standard errors), with research 40's Dec 14 figure in
  brackets:
  - NFL: side −0.015 ± 0.074 [−0.01]; total +0.039 ± 0.144 [+0.01].
  - College: side −0.005 ± 0.047.
  - NBA: side +0.069 ± 0.088 [+0.10: it has faded]; total −0.080 ± 0.064.
  - Props: NFL +0.021 ± 0.014, NBA +0.051 ± 0.008.
  - **The bar is 0.2. Nothing is within reach.**
- **Every playbook pick:** 125 graded, 72-52-1, +7.7u, CLV after the price −1.3% ± 0.7 on 115. The close expected 58.2 wins and we got 69.5
  (±10.7): a totals-overs streak, research 40.
- **Line against price** (sides and totals): +0.80% on the number, −2.18% for the price, **−1.38% after it** (±0.89, 64 picks).
- **The handicap alone:** Pinnacle's number at the minute we picked, against its own close: −0.16% ± 1.01. The model sees nothing the
  market doesn't.
- **How long an edge takes to show:** CLV per pick has a spread of 3.49 points. A true +1% shows on CLV in about 49 picks; on wins and
  losses alone it takes about 10,000.

---

## 2. "Safe to bet": the pre-registered bars

These are signed by Kylor and committed as decision 0069, with a test on the scorecard's wording, **before** any new data is read against
them. Every lane that isn't money today faces all of them. A lane state changes only on a fixed review date (§3, item 7), when a stop
trips, or for a bug.

**The common gate (all five must hold, on picks issued after the bars are committed):**

1. **Scoring is honest.**
   - CLV after Wagerhouse's actual price is graded on Pinnacle's no-vig closing chance, using its closing line *and price* (item 1).
   - The lane's code path has a test.
   - The lane has no open bug.
2. **Signal, free of luck.** Where the lane has a model:
   - the move test share is ≥ 0.20, with its 2-standard-error low end ≥ 0.05;
   - on ≥ 100 games the model priced, all after the bars were committed.
3. **Money.**
   - Average CLV after the price is above the lane's bar, with its 2-standard-error low end **above 0**.
   - It must hold on the lane's minimum sample (table).
4. **Results check.**
   - Wins got minus the wins the close expected must not sit below −2 standard errors.
   - Units got minus the units the close expected likewise.
   - This catches grading bugs and the "CLV up, results flat" trap. It can veto money; it can never grant it.
5. **Drawdown.**
   - Simulated at the proposed stake, using the low end of the measured CLV: the chance of a 10-unit drawdown within a season is ≤ 5%.
   - Live: the lane pauses at −5 units in its first 50 picks; the hard stop is −10 units ($500) across all lanes.

| Lane | Money today? | Minimum sample | CLV-after-price bar | Lane-specific bar | What kills it |
|---|---|---|---|---|---|
| **NFL underdog teasers** (2-team, 6 points, −110) | **Yes, 1u ($50)/ticket** | Cleared on history: 447 legs since 2015, 78.7%, low end 74.9% > 72.4%. **But that is at nflverse closing spreads; Kylor bets earlier at Wagerhouse's number** (note 4) | Leg CLV (item 1c) isn't a gate. The edge is the pricing grid | Every ticket confirms the price is −110 (exists) | (a) The 2-team 6-point price isn't −110 → stop that day. (b) History plus live legs, low end < 72.4%. (c) 100 live underdog legs < 72.4% (0048). (d) **Bet-time legs meaningfully worse than closing-line legs → review** (defined in item 1c). (e) Wagerhouse limits the account. (f) The 10u hard stop |
| **NFL QB news desk** | No ($0) | max(30, ⌈(2.84·sd/2.4)²⌉), with sd from the first 30 picks | Mean ≥ +1.0%, low end > 0 (see the power note below) | Timing look (Jan 5): first ahead of Pinnacle more often than behind, on ≥ 10 events. The close confirms ≥ 0.5 of our news adjustment on average | Behind ≥ first at the Jan 5 look → park it as a log only, no session time. 30 picks at CLV ≤ 0 → drop. The path still can't issue after the diagnosis fix → drop |
| **Multi-book steam** (new, item 5) | No | 150 triggers (pre-registered) | > 0, low end > 0, graded at Wagerhouse's number on the *next read* after the trigger | Trigger rate ≥ 2 a week across sports | Fails at 150, or fewer than 60 triggers by Feb 15 → drop. No re-cuts of the thresholds |
| **NFL, college and NBA sides and totals** (box-score model) | No ($0 benchmark) | 100 picks after the move test passes | ≥ +1.0%, low end > 0 | Move test ≥ 0.20 (gate 2) on 100+ fresh games | Expected never to pass. It is a benchmark only |
| **Team totals** (NFL, college, NBA) | No | 100 | ≥ +1.0%, low end > 0 | Move test ≥ 0.20 | College team totals: cut (they lose at −115/−125) |
| **NFL and NBA props** | No | 300 suggestions plus readable Wagerhouse prices | > 0 after Wagerhouse's price (unreadable today) | Move test ≥ 0.20 (today 0.02 / 0.05) | 0066's post-freeze Wagerhouse prop-gap question answers "no" → drop |
| **College basketball** | No | Research 42's test W: 100+ gaps per tier | > 0 beyond luck | Tracked $0 lane only if it passes | Fails W → drop |

**How the sample sizes were set (corrected after Kylor's note 3).**

Pass probability = P(the observed mean clears max(floor, 2·SE)), where SE = sd/√n.

**My first draft was wrong twice:**
- At sd 3.5 and n = 30, "low end above 0" alone passes a true +2.4% edge **96%** of the time (SE 0.64; the cut is 1.28). Kylor's figure is
  right. My "~80%" was wrong.
- The written bar (0056 and the POV) also required an *observed* mean of at least +2.4% after the price. That passes a true +2.4% lane only
  **50%** of the time. It also counts Wagerhouse's margin twice: after the price, break-even is 0, not +2.4.

**Fixed news bar:** low end > 0 **and** mean ≥ +1.0%, after the price, on the priced close.
- The +1.0 floor stops a lucky +0.5% lane from passing on its luck band alone.
- A lane with no real edge passes 2.3% of the time.

**Why news picks get their own sample size.** News picks are the games whose close moves the most (1 to 4.5 points in the POV cases), so
their CLV per pick will likely spread wider than the 3.5 points measured on model picks. The pass chance at a true +2.4% falls fast as the
spread grows:

| sd (points) | n = 30 | n = 50 |
|---|---|---|
| 3.5 | 96% | 100% |
| 5 | 74% | 92% |
| 6 | 58% | 80% |

So the sample is fixed now as a formula, not a guess:
- n = max(30, ⌈((2 + 0.84) · sd / 2.4)²⌉), with sd measured on the first 30 news picks;
- that is 30 at sd 3.5, 36 at sd 5, and 51 at sd 6;
- it gives at least 80% power at a true +2.4%.

**Full-game lanes** (mean ≥ +1.0%, low end > 0, n = 100, sd 3.5) pass:
- a true +1.0% edge 50% of the time;
- a true +1.5% edge 92%;
- a true +2.0% edge about 100%.

That is deliberately strict: a lane must *show* at least +1%.

---

## 3. Action plan, in priority order

Before any `src/`, `ops/` or `config.yaml` edit: `uv run engine lock take "..."`. Each item ends with its decision note, the tests passing
on a fresh clone, a commit, and releasing the lock. Decision 0066's freeze covers new lanes and tuning. Kylor's approval of this plan is
the "yes" that lets items 1-7 go ahead during the freeze, because none of them changes what is bet. The decision notes say so.

### Execution order and stops (Kylor's notes 1, 2 and 5)

- **Order:** item 0, then items 1 → 8, in order.
- **Two hard stops for Kylor's review:**
  - **after item 1**, because grading is where a bug misstates every gate;
  - **after item 6**, because staking is where a bug costs money.
- At each stop I show:
  - the diff summary;
  - the tests;
  - the re-stated numbers next to the old ones;
  - anything that surprised me.
- Nothing after a stop starts until he says go.
- **No push** to GitHub until he says so in this session.
- **Decision numbers:**
  - **0068 is the cuts (item 8)**, in its own commit with nothing else, so `git revert <that commit>` undoes all of them;
  - **0069 is the §2 bars and the scoring change**, committed in item 1.
  - The numbers follow his note, not the order of work.

### Item 0: one source of truth (S, today)

- **Goal:** outside readers see what the engine actually is.
- **Change:** add a line to the end-of-session check: "local is N commits ahead of origin". **No push until Kylor says so in this
  session** (his note 2).
- **Done when:** the check line exists. The push waits for Kylor's word.
- **Unblocks:** any future outside review.

### Item 1: honest scoring and one scorecard per lane (M, ~2 sessions)

**1a. Sides and totals graded on Pinnacle's closing price.**
- In `playbook.grade()` (`src/engine/picks/playbook.py:1909-1917`), read the closing prices (`home_spread_price`/`away_spread_price`,
  `over_price`/`under_price`) along with the line.
- Get the no-vig closing chance at *our* line by moving the close along the landing table. Reuse the method of `team_total_close`
  (`:1981-1997`: `fair = cl + (nv-0.5)/land.slope(cl)`, then `land.probs`), with `stale.landings(sport, cfg)`.
- Store it in a new column `clv_priced`, already after the price, and keep `clv_chance` for history.
- `clv_after_price` (`:1808`) reads `clv_priced` when it is present.
- Backfill every graded pick from `line_snapshots` (the prices are stored).

**1b. Props carry a moved close to our line** (Dec 2 proposal 3).
- `prop_close` (`:1965-1979`): instead of returning `None`, solve the props model's stat distribution (`models/props.py`) for the mean
  that matches Pinnacle's no-vig close, then read our line.
- Re-grade the props.

**1c. Teaser legs graded at the bet-time line (Kylor's note 4).**

The 78.7% base rate is for legs chosen and graded at nflverse *closing* spreads. Kylor bets earlier, at Wagerhouse's number when the
ticket is sent. So each live underdog leg gets two expected cover chances, both from the NFL landing table at Pinnacle's no-vig close
(line and price):
- **E_bet:** the chance the teased *bet-time* line covers (Wagerhouse's line at send + 6). This is what he actually holds.
- **E_close:** the chance the teased *closing* line covers (Pinnacle's closing spread + 6). This is what the history's legs held.
- **Leg CLV = E_bet − E_close.**

Stored in `teaser_grades`, next to the result (`src/engine/picks/teasers.py`).

**The scorecard teaser line reports four rates side by side:**
- live legs won (at bet-time lines);
- average E_bet, the rate the close expected for what he holds;
- average E_close;
- the 78.7% history base, each with its luck range.

**Selection note.** Live legs are chosen at the bet-time range (+1.5 to +2.5) and history at the closing range. A +2.5 that closes +3.5
is in the live set but would never have been in history. The report counts those legs separately.

**New review trigger (kill rule d):** on 30 or more live underdog legs, review if either:
- the average leg CLV is below 0 beyond luck *and* worse than −1 point of cover chance;
- or the average E_bet is below 72.4%.

That is the "bet-time legs meaningfully worse than closing-line legs" test. It sends one Telegram line and the lane stays staked until a
review session, like 0048's rule.

**Test:** a leg sent at +2.5 that closes +1.5 has a positive leg CLV; one that closes +3.5 has a negative one; and the trigger fires on 30
synthetic legs averaging −2 points.

**1d. One scorecard per lane** (`src/engine/reports/scorecard.py`).
- Fixed columns:
  - picks;
  - CLV after the price on the priced close (±2 SE);
  - the move-test share (±2 SE);
  - **results check:** wins got against wins the close expected (±2 SE), and the same for units;
  - drawdown from the peak;
  - each §2 gate: passed or failed;
  - the next review date.
- `lane_record` (`playbook.py:1750-1769`) switches to the same one-scale number, so STATUS stops showing before-price CLV.

**Done when:**
- New tests pass:
  - a side bet at −110 into a −125 close grades about 2.5 points lower than into a −110 close;
  - the Allen and Smith props get negative chances;
  - the item 1c teaser-leg tests pass (E_bet, E_close, leg CLV and the trigger).
- `luck.py` and the scorecard agree to 0.1 points on the Dec 16 copy.
- The tracker is re-stated, and decision 0069 records the bars and the scoring change.

**Effort and what it unblocks:** M. Every money gate depends on it.

### Item 2: bugs, fixtures and drift (S-M, 1 session)

**Fixtures (S).**
- `tests/conftest.py` gets a fixture that points `config.DATA` at a temp folder holding small landing tables:
  - `tests/fixtures/landing_nfl.csv`: season, spread_line, result, total_line, total, derived from public nflverse 2015-2025, about 3k
    rows;
  - a synthetic college table, because CFBD's cache stays out of git.
- The tests that truly need full history get `@pytest.mark.needs_data` and skip with a reason.
- **Done when:** a fresh clone runs **459 pass, 0 fail**, and the two current failures pass on the fixtures.

**`valid_clear` (S).**
- Replace the free-text check with a required structured field, `market_missing`: what the market has not priced, with a source.
- Extend `NOTHING_FOUND` to "nothing explains", "no absence", "no injur", "no clear reason".
- **Done when:** the Titans +15 clear fails (Dec 2 proposal 4).

**`season = max` (S).**
- In `_live_nba`, `_live_college` and `_live_nfl` (`:821`, `:851`, `:931`), use the game's own season and apply the training filters
  (college ≥ 2 games, NBA ≥ 3). If there are no current-season rows, return "no number" with a problem line.
- Check `history.py:31` and `nfl_qb.py:137` the same way.
- **Done when:** fake rows from last season only give no number.

**NBA box scores (S).**
- The NBA pass calls `nba_data.download([current_season])` itself, whatever the props state.
- `engine check` warns when the newest box score is more than 36 hours old in season.
- **Done when:** with props off, yesterday's game is still read.

**Open Dec 2 items.**
- Confirm whether proposal 2 (live `qb_pts` for a backup's 2nd+ start) is covered by 0056. If not, fix it, testing it against
  `nfl_qb.game_values()`.
- Correct decision 0052's numbers.

**Doc drift (S).**
- `lanes.py:71`: a cap of 0 renders as "no cap (decision 0041)".
- `config.yaml:146` wind note gets "held-out check 0058: adds nothing beyond the close (+0.19 ± 0.80)". This is wording only. Switching wind
  off stays Kylor's call.
- New `tests/test_doc_drift.py`:
  - the generated STATUS has no "at most 0";
  - every model marked passed cites its latest check;
  - STATUS's CLV is the one-scale number.

**Effort and what it unblocks:** S-M. Clean-clone CI, and trustworthy grades for the gates.

### Item 3: the teaser path (S, mostly already built)

- **Today:** staked at 1 NFL unit ($50) a ticket. With no bankroll figure, 0062's rule stays at 1 unit; no change.
- **Change:**
  - one `teasers.review_events` path covering all six kill rules from §2 (a, b, d are new);
  - the leg-expectation line from 1c on the scorecard.
- **Measure:** live underdog leg rate against the close-expected rate and the 78.7% base rate.
  - About 3 underdog legs a week, so 100 live legs is about mid-2027.
- **Done when:** a test feeds a −120 price and fewer than 72.4% of 100 legs, and each kill rule fires.
- **What would kill it:**
  - Wagerhouse moving the 2-team 6-point price off −110;
  - limiting the account;
  - live legs below break-even beyond luck.
  - The edge is in Wong's book (2001), and most books price this ticket at −120 or worse because of it. Wagerhouse can close it any day.

### Item 4: the news desk path (S to diagnose, then waiting)

- **Diagnose before Jan 5, read only.** The 9 QB news events since Dec 3 produced 0 news picks. Is it:
  - Pinnacle already moved;
  - the 2.5-point model floor;
  - the slot rule (`:989-993`, research 30);
  - or a path that can never fire, as with props at weight 0.15?
  - Write each event's outcome to the scorecard's news line. If the code can't issue a news pick, that's a bug: fix it with a test.
- **Jan 5 look**, as written in SELF-REVIEW: first or behind, on `engine news-timing`.
- **Money bar** (§2): max(30, ⌈(2.84·sd/2.4)²⌉) news picks with mean CLV after the price ≥ +1.0% and low end > 0. This replaces 0056's
  "+2.4% after the price", which counted the margin twice; the note says so, and it needs Kylor's yes since it changes a money gate. Also the close confirming ≥ 0.5 of our adjustment, and the
  results check not contradicting.
  - Realistically 1-2 picks a week, so the earliest is the 2027 regular season.
- **Kill:** see §2.
- **Effort and what it unblocks:** S, then calendar time. It unblocks the only handicap-style lane with a plausible mechanism (Pinnacle
  takes hours to days on Wednesday-to-Friday NFL news).

### Item 5: the multi-book leading-indicator ("steam") test, pre-registered (M)

**Write `docs/research/43-multibook-steam-prereg.md` and commit it before any outcome is computed.**

**Question.** When FanDuel, BetMGM, bet365 and BetRivers move a spread or total and Wagerhouse hasn't, is Wagerhouse's stale number worth
money after its price against Pinnacle's close? Wagerhouse stays the only place we bet.

**Prior, said up front.**
- US retail books usually *follow* Pinnacle and market makers.
- Research 40's "fresh gap" result (+2.1% on the line, −0.4% after the price, 75 gaps) is the nearest evidence, and it is break-even at
  best.
- My expectation is a fail. The test is cheap because the data is already being logged.

**Trigger** (fixed; a script, `scripts/research43/steam.py`).
- At read t, for each game and market (spread, total):
  - US median M = the median of the four books, needing ≥ 3 quoting;
  - fires when |M_t − M_{t−1}| ≥ 0.5, Wagerhouse's line is unchanged since t−1, Wagerhouse is ≥ 0.5 better than M_t for a bet in the
    move's direction, and the start is ≥ 30 minutes away;
  - first trigger per game and market only.
- **Subtypes, reported but not separately tested:**
  - S1, Pinnacle didn't move in that direction between t−1 and t (retail led);
  - S2, Pinnacle moved too.

**Primary outcome.** CLV after Wagerhouse's price, graded on Pinnacle's priced close (1a), at **Wagerhouse's number and price on the next
read after t.** That allows for Kylor placing by hand; if it moved, the moved number counts.

**Secondary outcomes.** The move-test share of M_t − W the close confirms, and the results check.

**Data.**
- Test set: reads from the pre-registration commit onward.
- The Dec 3-16 reads are used only with `--count-only`: trigger counts per sport per week, no closes, to debug the code and size the window.

**Sample and stop.** 150 triggers pooled, or Feb 15, 2027, whichever comes first. One look at outcomes, at the end; no interim peeks.

**Pass and fail.**
- **Pass:** average > 0 with the 2-standard-error low end > 0 on ≥ 150. That earns a tracked $0 lane, then money only through §2.
- **Fail:** anything else.
- **Too rare:** fewer than 60 triggers by Feb 15, with no re-cut thresholds.

**Done when:** the pre-registration is committed (its hash is cited in the result note), the count-only run is logged, and the final run is
reproducible from the database copy.

**Effort and what it unblocks:** M. It unblocks the only untested free-data source of timing.

### Item 6: fractional Kelly staking with caps, built at $0 first (M)

**New file: `src/engine/picks/staking.py`.**

**Stake.**
- stake = min(grade cap, ¼ × Kelly(edge, price) × 50 units), rounded *down* to a half unit; below a half unit it's $0.
- The edge is the lane's **low end** of CLV after the price, from the scorecard, not the pick's own claimed edge.
- Grade caps: A = 1u, B = 0.5u, today's sizes, never higher.
- Example: a +2.4% edge at −110 gives full Kelly about 5.1% and a quarter about 1.3% of 50u, which is 0.63u, so 0.5u.
- Teasers keep 0062's 2% rule, which is the same math.

**Caps.**
- **Per game:** 1u across every market, including teaser legs. This brings back a game cap, so the decision note supersedes 0041's
  removal of it.
- **Per day:** 3u.
- **Per week:** 8u.
- **Shared cause:** bets that cite the same `news_events.key`, or the same game's script driver, are one exposure: 1u combined, and a
  second bet on the same cause goes at half size (the correlation haircut).

**Stops.**
- **Hard stop:** −10u ($500) since the start date, across all lanes. Every lane goes to $0, and a review session is required before
  anything restarts.
- **Pause:** a lane promoted to money pauses at −5u in its first 50 picks.
- The existing per-sport 10u stops stay, under the hard stop.

**Units.** $50 in every sport *once a lane in that sport passes §2*. Until then the NBA and college units stay $25 in config; nothing is
bet in either.

**Shadow first.** Every tracked pick logs the stake it *would* get under these rules, so the caps are exercised before any money moves.

**Done when:**
- unit tests pass for each cap, the shared-cause merge and the hard stop at −10u;
- a 20,000-season simulation of teasers under the caps shows a hard-stop chance ≤ 2%, matching the 0062 figures.

**Effort and what it unblocks:** M. Required before *any* lane besides teasers can go to money.

### Item 7: a smaller process (S)

- **Fixed review dates (the only days a lane state can change):** Jan 5, 2027 (news timing, NFL team totals), Feb 15 (season end:
  teasers, the steam verdict), Apr 20 (NBA season end), Sept 1 (2027 preseason). CHARTER drift guard 7 is rewritten around these.
- **One scorecard per lane** (item 1d). STATUS.md keeps only inputs and models. PLAYBOOK-RECORD's results table is dropped in favour of the
  scorecard; it keeps the weight re-fit only while weights still matter.
- **New research only when it is pre-registered against a §2 gate.** No critique or review rounds. No new lanes until Feb 15, apart from
  the steam test and college basketball's test W, which are already queued.
- **CHARTER:** the Lanes and Money sections point at the §2 table instead of restating rules (in decision 0069's commit).

### Item 8: cuts (S; config switches plus one decision note; history kept)

All of these are $0 lanes, so no money changes. They do change lane states before a review date, so approving this plan is the "yes"
CHARTER drift guard 7 asks for, and the decision note says so.

**Commit shape:** one commit holding only decision 0068, the config switches, and the STATUS and test updates these cuts need. No other
item's work goes in it. The note names the commit to revert and what each cut's path back is.

| Cut | Why |
|---|---|
| L1 "Wagerhouse trailing Pinnacle" paper lane | −2.2% on 177, worse than zero beyond luck (research 40). Fresh gaps are covered by item 5 |
| D1b NFL halves and team totals paper lane | −2.0% after the price, range −3.0 to −1.0, below zero beyond luck |
| NBA news-timed props paper lane | Pinnacle moves within about 10 minutes (research 35). 17-20, +0.1 against a +4 bar |
| College team totals | They lose at Wagerhouse's −115/−125 (research 27, 40) |
| Automatic weight learning on tracked lanes (0057) | A benchmark that keeps moving isn't a benchmark. Weights freeze. The move test is the gate |
| Research-agent CHECK runs on $0 lanes | CHECK neither protects nor selects (let through 26-35 against held 113-104, Dec 2 §2). It costs agent runs for no money decision. It stays for the news desk |
| Props as pick sources | Kept only as logs, for the move test and 0066's post-freeze Wagerhouse prop-gap question |

---

## 4. Bottom line (one page)

**Can I bet today?** Yes, one thing: underdog-only NFL 2-team 6-point teaser tickets as the engine sends them.
- **Size:** 1 unit ($50) a ticket, at Wagerhouse's −110 only.
- **What it's worth:** the historical expectation is about +18% a ticket, about +$9. The luck over the rest of this season (about 12
  tickets) is about ±6 units.
- **Nothing else is worth money.** The model lanes lose to the close after Wagerhouse's price (−1.3% ± 0.7 on 115 picks), and the model
  sees nothing Pinnacle's own line doesn't (−0.16% ± 1.0).

**Two weeks out (by Jan 5):**
- Honest scoring on the priced close, and one scorecard per lane with a results check.
- Tests green on a fresh clone.
- Bugs and doc drift fixed; cuts made.
- Kelly caps built and running in shadow.
- The steam test registered and collecting.
- The news-desk path diagnosed, and its timing look done.
- **Money is still teasers only.** The two-week goal is to trust the scoreboard, not to add bets.

**A season out (Feb 15 to the end of the 2027 NFL season):**
- **Steam test verdict** by about Feb 15. If it passes, a $0 lane; money no earlier than spring, and only via §2.
- **NFL news desk:** if the timing look passes, its money gate (30-51 picks, depending on the spread) realistically lands in Oct-Dec 2027.
- **Teasers:** re-derived at 100 live legs, about mid-2027, with the leg-expectation check.
- **The $50 NBA unit** happens only if an NBA lane clears §2. I don't expect one to.

**Probably never has an edge here:**
- box-score sides, totals and team totals in any sport at Wagerhouse's −110 (move test ≤ 0.07 everywhere against 0.2 needed);
- props models against Pinnacle (a real but tiny 2-5% sliver, and Wagerhouse's prop prices can't be read);
- betting standing Wagerhouse-against-Pinnacle gaps;
- NBA news speed;
- the public college basketball angles (research 42: 0 of 8 passed).

**The cheapest way to find out whether anything else is real:**
- the steam test, which is already logging;
- the news-desk timing look, Jan 5.

Both cost only waiting time, with no money at risk.

---

## Verification (when executing)

1. A fresh clone into scratch, then `uv run pytest -q`: 459 pass, 0 fail.
2. Re-run `scripts/research40/luck.py` and `movetest.py` on a fresh database copy. The new scorecard matches CLV and the move test within
   0.1. The priced-close re-grade shifts side and total CLV by the closing-price effect only.
3. `uv run engine scorecard`, `engine status` and `engine check` on a database copy (`R40_DB`-style), with every lane showing its §2 gate.
4. `steam.py --count-only` on Dec 3-16; then the pre-registration is committed before any outcome run.
5. The staking simulation and cap unit tests.
6. No push happens unless Kylor says so in this session.
7. After approval, the first action is writing this plan to `docs/handoffs/2026-12-16-elite-plan/PLAN.md`. Decision 0069 holds the §2
   bars; decision 0068 holds the cuts.
