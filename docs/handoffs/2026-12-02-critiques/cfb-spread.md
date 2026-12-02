# Critique: college football spread model (`cfb-spread`), Dec 2, 2026

One outside reviewer, one model. I formed my view from the code and my own re-runs first, then read research 16, 21-24, 28, 29 and
decisions 0031, 0034, 0035, 0044. Nothing live was changed. Scripts: `scripts/critique-cfb-spread/`.

## 1. Verdict

- **Edge over the market: no.** On 2,525 FBS games it never saw (2023-2026), the college script's side number adds nothing to the closing
  line: its weight against the close is +0.03, with a luck range of ±0.10. The edge each pick message shows (4.3% on average) comes almost
  entirely from the 0.25 blend weight on that number; at the weight the history supports, the average pick has about −1.4%.
- **Lane: track sides, don't send them.** That is my advice; staking them is Kylor's choice (decision 0035), and the written review date is
  the 60-graded-sides look (about Jan 12). The money cost of keeping them staked is small, about −0.01 units a pick, so the choice is not urgent.
- **How sure: fairly sure.** The history is large and agrees in every season. The live record (7-8, −0.82 units) is far too small to say anything either way.

## 2. Findings, worst first

### F1. The side number has no information beyond the close, so the edge each pick claims is mostly made up (method)

- **What is wrong.** A side pick's edge comes from pulling our number 25% of the way from Pinnacle toward the college script
  (`config.yaml:246` `weights.side: 0.25`; `playbook.py:169`). The script deserves about 0% of the pull.
- **Evidence.**
  - Walk-forward, fitted on earlier seasons only, judged on FBS-vs-FBS games 2023-2026 (`wf_side.py`). I regressed (result − close) on (our number − close):
    slope **+0.027 ± 0.053** (n 2,525). By season: 2023 −0.02 ± 0.10, 2024 +0.15 ± 0.10, 2025 −0.02 ± 0.10, 2026 −0.02 ± 0.12.
    A weight of 0.25 is more than 4 standard errors above the estimate.
  - Betting our side at the close when we differ by 3+ points: 669-653 (50.6%; luck range ±2.7%). By 6+: 289-291. By 10+: 97-101.
  - The live pick rule at the close (blend 0.25, edge 3%+ at −110, CHECK at 6 points): 78-65, 54.5%, ±8.4% (two standard errors).
    It is inside luck: 69%, 51%, 47% and 52% by season.
  - Live: all 20 staked side picks claim an average edge of **+4.3%**. Of that, the price is **−1.4%**: Wagerhouse's number against
    Pinnacle's fair line. The other 5.7% is the script. Example: Washington St −2.5 (Nov 24) claimed 7.3%. 1.8% of it was the half-point
    off 3. The other 5.5% was the script's 6-point opinion, pulled a quarter of the way.
  - Live candidates: on all 62 college side candidates since Nov 23, Pinnacle moved **away** from the script's number, −0.16 ± 0.15
    points, not toward it. The staked picks moved +0.26 ± 0.15 toward the pick from issue to close. On every candidate there is no move,
    so the picks' move is selection on the price and key numbers, or luck. It is not the script.
- **What it costs.** Each half-unit pick expects about −1.1% of a unit: a true win chance of about 51.2% against the 52.4% that −110 needs.
  That is about 0.1 unit a week at bowl-season volume. Small in money. Large in how wrong the message is: it says "B, 4% edge" when the
  honest number is below zero.
- **Kind: method.** The 0.25 weight is the starting weight, kept by Kylor's choice. The code does what the playbook says.

### F2. College's early-season live numbers run on a path the tests never covered (bug; it bites in August 2027)

- **What is wrong.** The tests use only team-games where both teams have played 2+ games this season (`college_script.py:157`,
  `_usable`). The live path has no such filter. It prices any game with any form (`playbook.py:833-838`). It also takes "this season" as the
  latest season with a finished game (`playbook.py:816`). So before the first 2027 game is played, every 2027 game is priced as if it
  were 2026: 2026's form is the current season and 2025's final is the prior. In weeks 1-2, a team with 0-1 games gets a number from
  last season alone.
- **Evidence.** Weeks 1-4 already lose with the 2+-game filter on: 52-67 at a 3+ gap, and 2-6 under the live rule (`wf_side.py`, small).
  Research 23 found numbers built on last season lose 46-48% in weeks 1-4.
- **What it costs.** Nothing until Aug 2027. Then, likely the worst weeks of the year for this lane, staked.
- **Kind: bug.** The code does not do what the tested method did. The same `season = max(...)` pattern is in the NBA path (`playbook.py:786`)
  and the NFL path (`playbook.py:896`).

### F3. The script cannot see a missing quarterback, so in about 1 game in 5 its "edge" is the market's quarterback discount (method; parity gap)

- **What is wrong.** The college script has no starter-out input (the NFL script has `qb_pts` / `qb_out`). News reaches the college number
  only through `adjustments.yaml`, and only the part Pinnacle has not priced (`playbook.py:356-369`). Once the market has priced a starter's
  absence, the full discount (about 4 points) shows up as our script liking the short-handed team.
- **Evidence** (`qb.py`).
  - In the test seasons, 487 of 2,525 FBS games (19%) had a team whose established starter threw no pass. In those games the script likes
    the short-handed team 2.3 ± 0.3 points more than the close does.
  - 74% of the script's 3+-point disagreements in those games are on the short-handed team. They went 128-130 against the close.
  - Live example: **Wyoming +3.5 vs UConn (Nov 28, lost).** The research agent's file says Wyoming's starter Tyler Hughes was out with a
    forearm fracture and the backup had started two straight games. Our number had Wyoming 3.2 points better than the market, about the
    size of a quarterback discount.
- **What it costs.** Measured: no more than the vig. Those picks are coin flips, like the rest. A perfect injury feed would not rescue the side
  number either: knowing exactly who played lifts the slope only from +0.03 to +0.06 ± 0.05 (`perfect_qb.py`, an upper bound that
  uses who actually played). So the missing injury feed costs this model little. What injury news is worth is being first: about 1 point
  moves after the opener (below).
- **Kind: method.** PLAYBOOK step 2's quarterback row is built for the NFL only.

### F4. A test trap: CollegeFootballData's DraftKings "opener" makes the opener signal look 3 to 4 times bigger than it is (data; matters for any future test)

- **What is wrong.** Scored against DraftKings' `spreadOpen`, our number seems to beat the opener: the line moves our way +0.98 ± 0.07
  points, and betting at the open goes 685-582 (54.1%). Against Bovada's opener: +0.26 ± 0.06 and 659-649 (50.4%). Against ESPN Bet's:
  +0.38 ± 0.09 and 334-304 (52.4%). (`opener_by_book.py`.)
- **Evidence.** DraftKings' stored opener is often a number posted weeks earlier. Example: Clemson v Florida St 2025 opened at −16.5
  and closed at −1.5. Our number is built from games played after that, which is a look-ahead.
- **Live** (Wagerhouse's first number, paper lane): the move toward us is +0.02 points on 33 graded sides. The record is 19-13-1, inside luck.
- **Kind: data.** Not used live. Any session re-testing openers must not use DraftKings' `spreadOpen`.

### F5. The history's "close" is Bovada's line for every game (minor, method)

- `college_script.py:33` puts Bovada first, so every 2023-2026 test game is judged against Bovada's close. Bovada differs from
  DraftKings/ESPN Bet by 1+ point on 22% of games and by 3+ on 3%.
- Pinnacle's close is sharper than Bovada's. So this makes the test easier for the model to pass, not harder, and the model still fails it.
- The QB study uses DraftKings first (`college_qb.py:32`): the two disagree on which book is "the close".

## 3. What holds up (checked, no need to re-check)

- **No look-ahead in the history build.** A game's row is written before that game's stats enter the running form
  (`college_script.py:121-139`). The prior is last season's final. Walk-forward fits use earlier seasons only (`college_script.py:184-186`).
  The market's implied points are a label, not a feature (`FEATURES`, line 30).
- **Bet math reproduces.**
  - Blend: Akron +7.5, our line 6.08 = 7.0 + 0.25 × (3.32 − 7.0).
  - Edge from the college landing table: Washington St −2.5 re-derives to 7.2% against 7.3% stored; Air Force +7 at +100 re-derives to 3.2%.
  - The landing table puts 8.4% of games with a 3-point favorite on exactly 3.
  - Price-vs-handicap split, CHECK at 6 points for college sides (`playbook.py:99` overrides the global 3), stakes (B = ½ unit = $12.50).
- **Grading.** Northwestern −2.5 against a Pinnacle close of −4.5 is graded +2.0 points. The opener move sign (`college_openers.py:115`) is right.
- **Quarterback value (research 21, 22).** A starter who did not play: **4.14 ± 0.27** points at the close (703 team-games, 2021-2026,
  steady by season, 3.4-5.5). **1.0 ± 0.13** of it moves after the opener. When the starter played but someone else threw most passes
  (in-game injury or benching): 2.2, with only 0.17 moving after the open. The agent guide's "about 4, about 1 after the opener" is right.

## 4. Proposals

| # | Proposal | Kind | Test | Result |
|---|---|---|---|---|
| P1 | Live college pricing uses the game's own season (from its date) and skips any game where either team has fewer than 2 games this season, as the test did (no pick, a problem line) | **Bug fix** | Unit test: fake rows from season S−1 only, a season-S game → no number. Replay 2023-2026 weeks 1-2 through `_live_college`'s logic | Not run (needs code). Matters before Aug 2027 |
| P2 | Move college sides to tracked, not sent; news picks still staked (as college team totals already are) | Lane change, Kylor's call (drift guard rule 7: built only with a decision note he asks for, naming why it can't wait for the 60-pick look) | Walk-forward slope of the side number vs the close | Ran: +0.027 ± 0.053 on 2,525 games. Fails |
| P3 | If sides stay staked, make the message honest: show the edge at the fitted side weight (≈0) next to the 0.25 one | Tuning of what is shown (the weight itself is unchanged) | None needed: display only | — |
| P4 | Do **not** build a college starter-out input to rescue sides | — | Perfect-information upper bound | Ran: slope +0.055 ± 0.053; nothing to gain |
| P5 | In any opener test, use Bovada's or ESPN Bet's `spreadOpen`, never DraftKings' | Test hygiene | `opener_by_book.py` | Ran: see F4 |
| P6 | Keep the college openers paper lane to its kill rule (150 graded) | — | Live move +0.02 on 33 so far | Heading for the kill rule (min move 0.25) |

## 5. Where I disagree with earlier research or decisions

- **Research 29** ("keep college sides: the only lane where live and history weights both point up"). Its +0.10 ± 0.04 weight is all
  college markets pooled, and totals carry it. For sides alone I get +0.03 ± 0.05, and research 29's own side replay was 56-59. The live
  "moved our way" (research 28: +0.43 points, 8 of 9) is real on the picks (+0.26 ± 0.15 on 15 graded). But on every side candidate
  the market moved away from the script's number (−0.16 ± 0.15 on 62). So the move is not the script.
- **Research 23**, opener move about 0.3 points: **agree** at Bovada and ESPN Bet. The DraftKings opener gives about 1 point; that is a
  look-ahead (F4), not a bigger signal.
- **Research 21/22**, a college starter is worth about 4 points and about 1 of it moves after the opener: **agree** (4.14 and 1.0).
- **Decision 0035**, cost about 0.02 units a half-unit pick: **roughly agree**. I get about 0.011 at Wagerhouse's actual numbers,
  because its side price is about 1.2 points of chance better than a plain −110 at Pinnacle's number.

## 6. Seen in passing (other models)

- **cfb-total:** the history's close is Bovada's for every game (`college_script.py:33`). The live openers paper lane's totals show
  +0.00 move on 19. And the early-season live-path bug (F2) applies to college totals too.
- **nba-spread / nba-total:** the same `season = max(...)` early-season pattern at `playbook.py:786`. Check it before the next NBA opening night.
- **nfl-spread:** the same pattern at `playbook.py:896`.

## 7. Method

- Database: a copy of `engine.duckdb` taken Dec 2, 14:44 MT, opened read-only. History: cached CFBD lines and advanced stats 2021-2026
  (2026 through Nov 28), and CFBD passing 2021-2026 (2026 through Nov 23). No network calls.
- **Scripts** (`scripts/critique-cfb-spread/`):
  - `wf_side.py`: walk-forward by season, slope, live rule at the close, subgroups, openers.
  - `qb.py`: quarterback value under two definitions; the model in starter-out games.
  - `perfect_qb.py`: the perfect-news upper bound.
  - `opener_by_book.py`.
  - `live_moves.py`: live candidates and picks against Pinnacle's moves.
- **Variants counted: about 30.**
  - 4 seasons.
  - 3 gap thresholds.
  - The live rule.
  - 13 subgroups: spread size, conference tier, week bands, postseason, rivalry week, close source.
  - Opener at 2 thresholds × 3 books.
  - 2 quarterback definitions.
  - 1 perfect-news variant.
  - 3 live move cuts.
- With about 30 slices, one or two should look good by luck, and two do: spreads of 7 or less (slope +0.16 ± 0.09; live rule 65-48) and
  weeks 5-9 (live rule 36-20). Neither is declared in advance or below two standard errors after counting the slices. Read them as noise,
  or at most a 2027 pre-registration.
  - Clearly bad: spreads of 14+ (−0.05), power vs group of 5 (−0.09), postseason (−0.17 ± 0.16), rivalry week (live rule 9-16).
