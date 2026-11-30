# Handoff: replay test and tuning (Nov 30, 2026)

Kylor's decision today: **decision 0041 (no tuning) is lifted for replay-based tuning only, and only where the data is sufficient.** Live rules stay frozen except bug fixes. If the data cannot support a change, say so and do not tune.

## Read first
1. `CHARTER.md`, `PLAYBOOK.md`, `CLAUDE.md` (lock rule: `uv run engine lock take "..."` before editing src, config, ops).
2. `docs/research/26-first-read.md` (what we know from live picks; this is why we are doing this).
3. `docs/decisions/0041-no-caps-on-bets.md` and the tuning-check `docs/research/25-tuning-check.md`.
4. `docs/handoffs/2026-11-23-deep-review.md` (data inventory, failed models, locked decisions). Its research doc `14-deep-review.md` may exist; check.

## Tasks, in order
1. **Pinnacle feed check (first; everything is graded against it).** Finding: our Pinnacle full-game line changed in 1.5% of consecutive hourly reads vs 2.9% for Wagerhouse; DraftKings sided with Wagerhouse in 84 of 150 disagreements; Pinnacle's close moved toward Wagerhouse's number about 3 in 4 times (sides, 152 games). Either Wagerhouse leads on standing gaps, or our Pinnacle read lags. Fetch is `src/engine/picks/sources.py:48` (guest API). Test: read Pinnacle's own site for a few live games at the same minute as the engine (Kylor may send lines with times), or pull the guest feed twice at the same minute through a second route. Report whether the feed is behind and by how long.
2. **Replay harness.** Run any rule over past games walk-forward, one season at a time, only on seasons the rule never saw. Data: NFL 1999-2026 with closing lines, results, weather, play-by-play (`data.nosync/raw/`); college 2021-2026; NBA about 4,200 games. Report how many variants were tried. Weather must be the forecast at bet time, not realized (research 18 / CLAUDE.md).
3. **Verdict per area** in `docs/research/27-history-review.md`: "tuned and tested", "needs more live weeks", or "stop", with numbers. Candidate areas: NFL totals and sides (enough data); NBA sides and totals (enough for broad patterns); stop-or-keep for team totals and NBA picks (weak in live data: team totals 30 picks CLV -2.0%, NBA 16 picks -3.5%).
4. **Paper-lane label (needs Kylor's yes):** split L1 into fresh gaps (inside a fast-read window after a Pinnacle move) and standing gaps, graded separately. Hypothesis: STALE NUMBER alerts are +3.24% (31 graded) because they are fresh gaps; standing gaps are -2.33% (100 graded).
5. A change goes live only if it wins on unseen seasons, as a new rule version with a kill number set in advance. Each needs a decision note and the same commit updating every document that quoted the old rule.

## Not enough data (do not tune; wait for live weeks)
Speed/timing after news (about 82 timed moves since Nov 21; need roughly 150+ picks per sport), props, opening-line plays (no history anywhere free), college (5 seasons, no preseason ratings), anything needing Wagerhouse history before Nov 21.

## State at handoff
- Bug fixed today: tracker crashed hourly on pending wagers (`AmountWon` empty), commit 827692a. 339 tests pass.
- Research 26 committed e4359f7. Neither is pushed; Kylor has not asked.
- All jobs ran on schedule Nov 30; no bets were issued that day.
- Rules: plain English, claim about the world needs a link you opened, no look-ahead, do not print logins, stop for Kylor's yes/no before changing rules.

## Prompt to paste
```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-11-30-replay-tuning.md and do what it says. Run git status and git log first and tell me about uncommitted work you did not write. Start with the Pinnacle feed check, then build the replay test, then write docs/research/27-history-review.md with a verdict per area (tuned and tested, needs more live weeks, or stop). Only tune where the data is sufficient; if it is not, say so. Stop for my yes or no before changing any live rule.
```
