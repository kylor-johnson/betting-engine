# Handoff: eight independent critiques, one per model (Dec 2, 2026)

Kylor, Dec 2: review each model we bet with "extremely diligently and independently", one session per model, each producing its findings.
The findings come back to the main session, which reviews them before Kylor decides anything.

Each session is opened fresh in this folder and given one of the eight pastes at the bottom. It reads this file: the shared brief, then
**only its own model's section**.

## Shared brief (every session)

### Your job

Be an outside reviewer of **one model**. Find out, with numbers, whether it has an edge over the market, where it is wrong, and what
(if anything) would fix it. You are not here to confirm earlier research. Form your own view from the code and the data first. Only
then read the research and decisions on your model, and say where you agree, where you disagree, and why.

"Extremely diligent" means:
- read the model's code line by line, not the docstring;
- re-run or re-derive the key numbers yourself instead of quoting them;
- check every test for look-ahead: an input taken from the game being predicted, or from after it, is the most common way a backtest
  lies here;
- check the bet math: vig removal, win chance against the price, the blend toward Pinnacle, the grade and the stake;
- look at the live picks the model actually made (and the ones it held or tracked) and check a handful by hand, from the raw lines to
  the message.

Use other parts of the engine as reference where it makes sense: shared code (the playbook, the blend, grading) and the same model in
another sport. Stay on your model, though: a finding about another model goes in one line under "Seen in passing".

### Rules (they bind you)

- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`. Don't load,
  start or stop any launchd job. Don't send Telegram messages. Don't commit and don't push. The hourly job commits by itself; leave
  git alone.
- **You may write only two things:**
  - your scripts, in `scripts/critique-<model>/`;
  - your findings, in `docs/handoffs/2026-12-02-critiques/<model>.md`.
- **Database:** `data.nosync/engine.duckdb` is written to every hour. Copy it to your scratch folder, connect to the copy read-only,
  and never open the real one.
- **Shell:**
  - put `UV_PROJECT_ENVIRONMENT=.venv.nosync` on every `uv run`;
  - the folder is in iCloud, so search with `git grep --cached`, not `grep -r`;
  - if a file reads as missing or hangs, iCloud has evicted it: `brctl download <path>` brings it back.
- **No tuning in place** (decision 0041). A better weight or threshold is a *proposal* with its test, never an edit. Say which of your
  proposals are bug fixes (the code doesn't do what the method says) and which are tuning (the method itself changes). Only Kylor can
  approve tuning.
- **Honest tests:**
  - fit on earlier seasons and judge on later ones it never saw;
  - declare a variant before you look at its result;
  - count how many variants you tried, because one of several looking good is expected;
  - give a standard error or luck range with every record. Small samples are noise: say so instead of reading into them.
- **Never a reason for a bet:**
  - betting splits;
  - line movement on its own;
  - any one analyst's picks;
  - a price gap at Wagerhouse alone (CHARTER).
- **Plain English.** Units, not just dollars.
  - Say "tracked, not sent" for $0 picks, not "paper".
  - Name things; don't refer to them by decision numbers alone.
  - Kylor reads the summary. The detail is for the main session.

### Read first (all sessions)

1. `CHARTER.md` (purpose, lanes, money rules; it wins over everything), `PLAYBOOK.md` (how a pick is made: game script, then the blend
   toward Pinnacle, then the A/B/C grade, then the CHECK hold), `CLAUDE.md` (how code is built and tested).
2. `docs/lanes/STATUS.md` (which lanes are staked and which are tracked, not sent, today), `docs/lanes/TRACKER.md` (the record so far).
3. `src/engine/picks/playbook.py`: the shared pick path. Read the parts your model goes through: `live_games` and `_live_*` for your
   sport, `candidates` (the blend toward Pinnacle), `edge_of`, `grade_all`, `stake`, `prop_candidates`/`grade_props` for props, `apply_news`. Also `src/engine/picks/slate.py` and `src/engine/odds/math.py` (vig removal).
4. Your model's section below: its code, research and decisions.

### Data

| What | Where |
|---|---|
| Picks issued (staked and tracked) and their grades | `playbook_picks` (frozen line, price, grade, edge, our/market/own number, `blend_weight`, `dont_bet_past`, `rule_version`), `playbook_grades` (result, `profit_units`, `nominal_profit`, `pinnacle_close`, `clv_points`, `clv_chance`) |
| Every candidate, picked or not (A/B/C, CHECK) | `playbook_candidates` |
| Every line we read | `line_snapshots` (Wagerhouse, Pinnacle, DraftKings), `prop_evals`, `derivative_snapshots`, `pinnacle_copies` |
| What reached Telegram | `alerts_sent` |
| What Kylor bet | `wagers`, `legs` |
| History for backtests | `data.nosync/raw/` (nflverse play-by-play, games with closing lines, injuries; CFBD; NBA box scores; ESPN openers). Each model's code shows which files it reads. |

The live record is about ten days long (since Nov 23), so it can't prove or disprove an edge on its own. Use it to check that the code
does what it says, and that closing-line value agrees or disagrees with the history. The history is where the verdict comes from. Weigh
how the game has changed when you lean on old seasons:
- NFL: fourth-down aggressiveness, kickoff rules;
- NBA: load management, the three-point era, pace;
- college: the transfer portal, the clock rule changes.

### Your output: `docs/handoffs/2026-12-02-critiques/<model>.md`

Write it in this order:

1. **Verdict, three lines max:**
   - does this model have an edge over the market?
   - should the lane be staked, tracked or off?
   - how sure are you?
2. **Findings, worst first.** Each finding gives:
   - what is wrong;
   - the evidence, with numbers and `file:line`;
   - what it costs (units, win chance or closing-line value), if it can be measured;
   - whether it is a **bug** (code ≠ method) or a **method** problem.
3. **What holds up.** What you checked and found sound, so it isn't re-checked.
4. **Proposals:** each a bug fix or tuning, with the test that would prove it and the result if you ran it.
5. **Where you disagree with earlier research or decisions**, and why.
6. **Seen in passing:** one line each, for other models.
7. **Method:** the scripts you ran, the data and date ranges, and how many variants you tried.

End your session with a short message, under 15 lines: the verdict, the top three findings, and the path to your findings file. Kylor
pastes that message back to the main session.

## The eight models

### 1. NFL spread (`nfl-spread`)

Staked by Kylor's choice (decision 0049). Research 28/29 found the model's weight against the market at or below zero on 2023-2026.
Research 34 found the edge isn't out-handicapping the close but being first to price quarterback news.
- **Code:**
  - `src/engine/models/script.py`: the NFL game script, including the per-QB points input `qb_pts`;
  - `src/engine/models/nfl_qb.py`: QB value, plus the QB news timeline that prices itself;
  - in `src/engine/picks/playbook.py`: `_live_nfl`, `apply_news`, `_news_cap`, the CHECK rule;
  - `src/engine/models/calibration.py`.
- **Research:** 03, 05, 15, 17, 18, 22, 24, 28, 29, 32, 33, 34. **Decisions:** 0018-0022, 0029, 0044, 0049, 0050, 0051.
- **Questions to answer:**
  - Does the spread number add anything to Pinnacle at any weight, in any game type (QB change, divisional, large spread, early
    week)?
  - Is the CHECK hold (3 points) catching the right picks?
  - Does the QB news path really reach the line before Pinnacle moves, judged by the timing in our own snapshots?

### 2. NFL total (`nfl-total`)

Game totals are staked; team totals are tracked, not sent.
- **Code:**
  - `src/engine/models/script.py`: total points from the script;
  - `src/engine/models/wind_totals.py` and `weather.py`: the wind input, forecast only;
  - `src/engine/picks/totals.py`;
  - `nfl_qb.total_points`;
  - the totals path in `playbook.py`.
- **Research:** 02, 05, 15, 17, 18, 28, 29, 34b. **Decisions:** 0044, 0049, 0051.
- **Questions to answer:**
  - Does the total beat the close, and does wind still add anything since 2024?
  - Is there an over or under lean in the live picks, and is it the model or the market?
  - Is the team-total version any different?

### 3. NFL player props (`nfl-props`)

Staked.
- **Code:**
  - `src/engine/models/props.py` (projection, distribution, the forward test against Pinnacle), `props_matchup.py`, `props_news.py`;
  - the props path in `playbook.py`, which blends with Pinnacle at weight 0.15.
- **Research:** 06, 18, 24, 24b. **Decisions:** 0006, 0025, 0038, 0040, 0044.
- **Data:** `prop_evals` is the forward log against Pinnacle.
- **Questions to answer:**
  - On every logged prop, what weight does the model earn against Pinnacle's no-vig chance? Research 35 found about 0.05 for NBA
    props, and NBA props were stopped.
  - Are the over/under chances calibrated?
  - Which stats, if any, carry an edge?
  - Is the distribution (the 500 nearest player-games) honest at the tails, for touchdowns, unders and long lines?

### 4. College football spread (`cfb-spread`)

Staked. Team totals are tracked, not sent. Openers are tracked, not sent.
- **Code:**
  - `src/engine/models/college_script.py`, `college_qb.py`, `college_context.py`, `college_review.py`;
  - `src/engine/picks/college_openers.py`;
  - `_live_college` in `playbook.py`.
- **Research:** 16, 21, 22, 23, 24, 28, 29. **Decisions:** 0031, 0034, 0035, 0044.
- **Questions to answer:**
  - Does the spread number add anything to Pinnacle, and in which games (large spreads, smaller conferences, early season, rivalry or
    bowl)?
  - Is the QB-out value right?
  - College has no free injury feed. How much does that cost?
  - Do openers (Wagerhouse's first number) beat the close?

### 5. College football total (`cfb-total`)

Game totals are staked.
- **Code:**
  - `src/engine/models/college_script.py` (tempo and efficiency into points), `college_wind.py` (failed, research 20);
  - the totals path in `playbook.py`.
- **Research:** 16, 20, 23, 24. **Decisions:** 0032, 0034, 0035, 0044.
- **Questions to answer:**
  - Does the total beat the close, overall and by tempo, weather and season stage?
  - Has the clock-rule change (2023 onward) left the model's pace wrong?
  - Is there an over or under lean?

### 6. NBA spread (`nba-spread`)

Tracked, not sent: research 35 and 36 found no edge.
- **Code:**
  - `src/engine/models/nba_script.py`, `nba_data.py`, `nba_absences.py`;
  - `_live_nba` in `playbook.py`;
  - `src/engine/picks/nba_news.py`.
- **Research:** 13, 14, 16, 18, 28, 29, 35, 36. **Decisions:** 0025, 0035, 0044, 0052, 0053.
- **Questions to answer:**
  - Test independently whether research 35/36 missed a version with an edge, for example a pure market-ratings model, rest and
    travel, or late scratches.
  - Is the "about 2 points a team high this season" level error a bug?
  - Is anything worth taking back to real money, and under what test?

### 7. NBA total (`nba-total`)

Tracked, not sent.
- **Code:** the same as the NBA spread, plus the totals path.
- **Research:** 13, 16, 28, 29, 35, 36. **Decisions:** 0044, 0053.
- **Questions to answer:**
  - Research 36 found 69% of picks were overs, falling to 57% with injury inputs. Is the lean a level bug (team points too high), a
    pace bug, or the market?
  - Is there any totals edge (team totals, back-to-backs, pace mismatches) that survives held-out seasons?

### 8. NBA player props (`nba-props`)

Tracked, not sent: decision 0052 found the model adds nothing over Pinnacle on 2,796 props. News-timed props are tracked separately.
- **Code:**
  - `src/engine/models/nba_props.py`: minutes × per-minute production, with teammates out, blowouts and back-to-backs;
  - `src/engine/picks/news_props.py`, `src/engine/picks/player_news.py`.
- **Research:** 08, 18, 24b, 35. **Decisions:** 0025, 0038, 0052.
- **Questions to answer:**
  - Re-test decision 0052 independently. Is the weight really about 0.05?
  - Is there a subset with an edge: certain stats, minutes changes after news, or props posted before the injury report?
  - Is the news-props timing test any better?
  - Is the minutes model right when a teammate is out?

Out of scope: NFL teasers, the price-only lag lanes and DFS.

## The eight pastes

Open eight fresh Claude Code sessions in `~/Library/Mobile Documents/com~apple~CloudDocs/Bettng Model` and give each one its line:

```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 1 only. You are critiquing the NFL spread model (nfl-spread). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/nfl-spread.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 2 only. You are critiquing the NFL total model (nfl-total). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/nfl-total.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 3 only. You are critiquing the NFL player props model (nfl-props). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/nfl-props.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 4 only. You are critiquing the college football spread model (cfb-spread). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/cfb-spread.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 5 only. You are critiquing the college football total model (cfb-total). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/cfb-total.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 6 only. You are critiquing the NBA spread model (nba-spread). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/nba-spread.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 7 only. You are critiquing the NBA total model (nba-total). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/nba-total.md, and end with the short message it asks for.
```
```
Read docs/handoffs/2026-12-02-model-critiques.md: the shared brief, then section 8 only. You are critiquing the NBA player props model (nba-props). Follow the rules there, write your findings to docs/handoffs/2026-12-02-critiques/nba-props.md, and end with the short message it asks for.
```
