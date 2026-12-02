# Handoff: the reviewer of the eight model critiques (Dec 2, 2026)

You are a fresh session. You work in **two stages**, and you stop between them.

1. **Stage 1, get on the same page.** Gather the context: the charter, the method, the code, and what changed in the last two weeks.
   Write down your understanding. The session that wrote this handoff (the "main session") checks it against what it knows. Kylor
   pastes back its corrections, if any.
2. **Stage 2, review the critiques.** Kylor pastes the closing messages of eight sessions. Each one critiqued one model, using
   `docs/handoffs/2026-12-02-model-critiques.md`. You check their findings, settle where they disagree, and write one recommendation
   for Kylor.

## Rules (they bind you in both stages)

- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`. Don't load,
  start or stop any launchd job. Don't send Telegram messages. Don't commit and don't push.
- **You may write only:**
  - scripts, in `scripts/critique-review/`;
  - `docs/handoffs/2026-12-02-critiques/_context.md` (stage 1);
  - `docs/handoffs/2026-12-02-critiques/_review.md` (stage 2).
- **Database:** `data.nosync/engine.duckdb` is written to every hour. Copy it to your scratch folder, connect to the copy read-only,
  and never open the real one.
- **Shell:**
  - put `UV_PROJECT_ENVIRONMENT=.venv.nosync` on every `uv run`;
  - the folder is in iCloud, so search with `git grep --cached`, not `grep -r`;
  - if a file reads as missing or hangs, run `brctl download <path>`.
- **No tuning in place** (decision 0041). Weights, thresholds and lane switches change only when Kylor says so. Your recommendations
  are proposals. Label each one:
  - a **bug fix** (the code doesn't do what the method says);
  - **tuning** (the method changes, and needs Kylor's yes);
  - a **money switch** (staked, tracked or off; Kylor's call).
- **Plain English for Kylor.** Units first. Say "tracked, not sent", not "paper". Name things instead of quoting decision numbers
  alone. Give an example bet when you ask him a money question.

## Stage 1: gather context

### Read, in this order

1. `CHARTER.md` (it wins over everything), `PLAYBOOK.md` (how a pick is made and graded), `CLAUDE.md` (how code is built), `README.md`
   (every command).
2. `docs/lanes/STATUS.md` (what each lane does today), `docs/lanes/TRACKER.md` (the record), and today's cards in `docs/cards/` (the
   newest date).
3. **The repo itself.** Walk `src/engine/`. You don't have to read every line, but you need to know where each part lives:
   - the pick path: `src/engine/picks/playbook.py`, `slate.py`, `card.py`, `agent.py`;
   - the models: `src/engine/models/` (`script.py` NFL, `college_script.py`, `nba_script.py`, `nfl_qb.py`, `college_qb.py`,
     `props.py` NFL props, `nba_props.py`);
   - the read loop: `src/engine/poll.py`, `burst.py`;
   - grading and the tracker: `src/engine/bets/`;
   - checks: `src/engine/checks.py`, `src/engine/lanes.py`.

   Then `config.yaml` and `tests/` (which behaviour is pinned).
4. **Decisions**, all of `docs/decisions/`, skimming the oldest and reading **0040 onward** in full. The newest decision wins where
   two conflict.
5. **Research**, all of `docs/research/`, skimming 00-27 and reading **28 onward** in full (28-29 independent reviews, 32 pro methods,
   33 is it worth running, 34 NFL QB value, 35 NBA player value, 36 NBA who's out).
6. `docs/handoffs/` (earlier reviews), and above all `2026-12-02-model-critiques.md`, the brief the eight sessions worked from.
7. `git log --oneline -60` for the order things happened.

### What happened in the last two weeks (check every line against the repo; the repo wins)

- **Nov 23:** the playbook replaced the old price-checker. Picks come from the game-script model blended toward Pinnacle, graded A/B/C,
  with a CHECK hold when our number is far from the market. Telegram is the record of what was sent.
- **Nov 25, decision 0040:** every model pick is a real bet. **Decision 0041:** no caps on the number of bets, and no tuning unless
  Kylor says so.
- **Nov 30, decision 0044:** after the independent reviews (research 28-29), NFL full-game and NBA full-game were tracked, not sent,
  and so were college team totals. Decisions 0045-0047 were fixes.
- **Dec 1, decision 0048:** teaser tickets use only underdog legs. The engine moved to the MacBook. The Mac mini is off for betting.
- **Dec 2, decision 0049:** NFL spreads and game totals staked again, by Kylor's choice. NFL team totals stay tracked, not sent.
- **Dec 2, research 34:** what each NFL quarterback is worth to the market.
  - Our model's spreads still lose to the close.
  - The room is in pricing QB news first: the line moves about 1.55 points after the opener when a starter who played last week is
    out.
- **Dec 2, decisions 0050 and 0051:**
  - The engine gives every NFL starter a value: `engine qb-value`, built in `nfl_qb.py`.
  - It prices fresh QB news itself, but only within 6 hours of the first report and only before Pinnacle moves. Practice reports and
    returning starters are included, and so are totals.
  - The script model uses per-QB points instead of a yes/no backup flag.
- **Dec 2, decision 0052:** NBA props are tracked, not sent. On 2,796 graded props the model added nothing over Pinnacle (best weight
  about 0.05).
- **Dec 2, research 35:** NBA player value.
  - On the spread, a flat 1.6 points per regular out is as good as per-player values.
  - Per-player values help only totals.
  - Pinnacle moves within minutes, faster than our news relay, so there is no NBA news path.
- **Decision 0053:** NBA news sizes go into the research agent's guide, with an NBA entry limit of 6.
- **Dec 2, research 36:** a who's-out input doesn't fix the NBA game model.
  - Its weight against the market is −0.04 ± 0.07 on 2,598 unseen team-games.
  - The over lean falls from 69% to 57%.
  - Every NBA lane stays tracked, not sent.
- **Dec 2, small fixes:**
  - the public picks page reloads every 15 minutes instead of 5;
  - "paper" became "tracked, not sent" on the tracker page, `TRACKER.md` and the cards.

**What is staked today**, by Kylor's choice:
- NFL spreads, game totals and props;
- college spreads and game totals;
- NFL underdog-leg teasers.

**Tracked, not sent:**
- NFL and college team totals;
- every NBA lane (spreads, totals, team totals, props);
- the test lanes;
- college openers.

Confirm all of this in `STATUS.md` and `config.yaml`.

**Kylor's standing wishes:**
- Be sharp and ahead of the market, not reactive.
- He wants a model-driven bet, never "no pick" as a dead end.
- He doesn't want to miss edges by not being smart. He doesn't want losing lanes kept alive by hope either.
- Plain English, no reference numbers he has to look up.
- Only he loads jobs, pushes (when he says "push") and approves tuning.

### Stage 1 output: `docs/handoffs/2026-12-02-critiques/_context.md`

Keep it under about 150 lines:
1. **What the engine is for and how a pick is made:** one paragraph in your own words.
2. **Lane by lane, for the eight models under critique:**
   - staked or tracked;
   - the model's code path;
   - what the record and closing-line value say so far, with luck ranges;
   - the latest research verdict on it.
3. **What changed in the last two weeks.** Correct my list above wherever the repo disagrees, and say so.
4. **Open questions and anything that looked wrong** while you read: a doc that disagrees with the code, a test that looks ahead, a
   number you couldn't reproduce.
5. **How you will review the critiques in stage 2:** your checklist, from the section below, adjusted if you see something better.

End stage 1 with a message under 15 lines: what you understood, any corrections to this handoff, and the path to `_context.md`.
**Then stop and wait.** Kylor pastes your message to the main session, and brings back corrections or a go-ahead.

## Stage 2: review the eight critiques

Kylor pastes eight short messages. Each names a findings file in `docs/handoffs/2026-12-02-critiques/`: `nfl-spread`, `nfl-total`,
`nfl-props`, `cfb-spread`, `cfb-total`, `nba-spread`, `nba-total`, `nba-props`. Read every file in full, not just the message.

For each critique:
- **Check its biggest claims yourself.**
  - Re-run its scripts (`scripts/critique-<model>/`) or rebuild the number.
  - A finding you can't reproduce is marked as such.
  - Look for look-ahead, too many variants tried, a sample too small to mean anything, and closing-line value confused with results.
- **Check bug claims against the code**, by `file:line`. Is it truly code ≠ method, or a misreading?
- **Check method claims against the charter.** A claim that a price gap or line movement alone is a reason gets dropped.
- **Grade it:** **confirmed**, **plausible but unproven**, or **wrong**, each with one line of why.

Across the eight:
- Find findings that repeat across models: a shared bug in the playbook, the blend, grading or closing-line value. Shared code is
  where one fix pays eight times.
- Settle disagreements between critiques, and between a critique and earlier research, with your own numbers.
- Rank what to do.

### Stage 2 output: `docs/handoffs/2026-12-02-critiques/_review.md`

1. **For Kylor, at most 25 lines, plain English:**
   - for each model: keep staked, keep tracked, switch off, or change, with the one reason;
   - bug fixes worth making now;
   - money questions he must answer, each with an example bet.
2. **Per model:** each critique finding marked confirmed, plausible or wrong, with your evidence.
3. **Shared findings** across models.
4. **Proposals in order:** each a bug fix, tuning or money switch, with the test that proves it and the decision note it would need.
5. **Method:** what you re-ran, the data, and how many variants.

End with a message under 20 lines: the plain-English summary and the path to `_review.md`. Kylor pastes it back to the main session,
which reviews it before anything is built.

## The paste to start this session

```
Read docs/handoffs/2026-12-02-critique-reviewer.md and do stage 1 only. Follow its rules, write docs/handoffs/2026-12-02-critiques/_context.md, end with the short message it asks for, then stop and wait for me.
```
