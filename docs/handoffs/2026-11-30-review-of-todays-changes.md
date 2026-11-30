# Handoff: independent review of everything changed on Nov 30, before Kylor keeps it (Nov 30, 2026)

Paste the prompt at the bottom into a fresh Claude Code session opened in this folder. You review and give an opinion. You change nothing
live.

## Why this exists

On Nov 30, one long afternoon of sessions went from "first read of the live picks" (research 26) to decision 0044. That decision stopped
sending most of what Telegram used to carry. Kylor said yes, then saw the result and wrote: "why did this get so neutered? why is it so soft
now? is it tracking everything in the background? ... this is scaring me."

His standing worries, in his words from earlier the same day: he does not want this model to "all of a sudden become useless", and it
"CANNOT START DRIFTING". The charter's first line of purpose: "an agent that does the handicapping research on a schedule and tells me when
there is a bet to place."

Every review that day was written by the same kind of session, each one reading the one before. Research 28 and 29 were called
"independent", but each read the earlier conclusions. **Your job is to be the reviewer who did not take part.** If the day's work was
wrong, too cautious, or built on an anchored chain of reasoning, say so plainly and say what to undo.

## What changed on Nov 30 (base: the last commit before 827692a)

`git log --since="2026-11-30 00:00" --format="%h %ci %s" | grep -v "automatic commit"`:

| Commit | What |
|---|---|
| 827692a | Fix tracker crash (pending wagers) |
| e4359f7 | Research 26: first read of live picks |
| 2e498b8, c79019d | Handoff and research 27: Pinnacle feed check, walk-forward replay, verdict per area |
| 7e23a95 | Decision 0043: Pinnacle copy time saved; L1 paper picks labelled fresh/standing (no bet changes) |
| a975042, 4c851c7, 0d77c47 | Handoff and research 28: independent review, history by era; found the teaser cap bug |
| 84e2e95 | Bug fix: `teasers.py` read `game_cap_units: 0` as a $0 cap, so every teaser since Nov 25 went out unstaked |
| a6c2881 | Research 27 correction |
| 9059a9b, 452310b | Handoff and research 29: review of six proposals, "fix instead of stop" tests |
| **8bbd7a0** | **Decision 0044: the lane changes** (code, config, charter, playbook, agent prompts, tests) |

Decision 0044 in one breath:
- NFL spreads, totals and team totals: tracked at $0, except a "news pick" (sourced, unpriced news is what clears the bar).
- NBA spreads, totals and team totals: tracked at $0, with no news path.
- College team totals: tracked at $0, plus paper lane T1 (season level corrected).
- The agent's Pass vetoes its own news entry.
- New daily check 11.
- Closing-line value after the price, on one scale.

The effect, from research 29 §3:

| Sport | Last week, sent | Next week, sent |
|---|---|---|
| NFL | 12 picks + 4 teaser tickets | teasers plus 0 to 2 news picks |
| College | 44 | about 4 (championship week) |
| NBA | 17 | about 0 (props are held by the 15-point CHECK) |

## Read in this order (form your own view before reading the reviews)

1. `CHARTER.md`, `PLAYBOOK.md`, `CLAUDE.md`. Decisions `0018`-`0022` (the original playbook), `0026`, `0035`, `0040`, `0041`
   (Kylor: no tuning without his yes), then `0044`.
2. The code diff: `git diff 452310b 8bbd7a0 -- src config.yaml`. Check it does what 0044 says, and only that.
3. The data, on a **copy** of `data.nosync/engine.duckdb`, read-only:
   - `playbook_picks` + `playbook_grades`: every live pick since Nov 23, with `units` (0 = tracked), `paper_reason`, `edge`, `price_edge`.
   - `playbook_candidates`: every A/B/C candidate.
   - `teaser_tickets`, `paper_lane_picks`.
4. Only then: research 26, 27 (with its correction), 28 and 29, and their scripts (`scripts/research27/`, `28/`, `29/`). Re-run what
   matters.

## What I want from you

Write `docs/research/30-review-of-nov-30-changes.md`. Start with half a page Kylor can read on his phone. Its first line says what to
do: **keep 0044, change part of it, or undo it**. Then:

1. **Is it really tracking everything?** Prove it from the database and the code, not the docs:
   - Do tracked ($0) picks keep being issued, frozen, graded and shown (card, 9am recap, tracker "Tracked, not sent" column)?
   - Does paper lane T1 write rows?
   - Is anything that used to be scored now not scored at all?
   - If the next hourly read has run by the time you look, check its rows.
2. **Was the evidence strong enough to stop sending?** For each lane 0044 paused, make the best case for keeping it staked, then judge.
   - Weigh the history replays (research 27, 28, 29) against one week of live picks and against the playbook's own rule (PLAYBOOK §4:
     a principle is cut after 4 weeks and 40 picks against the close).
   - Did the sessions over-read thin samples, mix closing-line scales, or anchor on each other?
   - Did research 29 test the right "fix instead of stop" variants? Is there a fix it missed that the data supports?
3. **Did it go against what Kylor asked for?**
   - The charter's purpose and decision 0040 ("every model pick is a real bet").
   - Decision 0041 ("no tuning without his yes"). He did say yes, but was he told clearly enough how quiet it would get?
   - His "CANNOT START DRIFTING".
4. **Too soft?** Lay out the middle-ground options with what each costs and saves, using the live picks and the replays. For example:
   - send the paused lanes at a smaller stake;
   - keep the CHECK-free, edge-5%+ picks only;
   - keep sending college team totals where Pinnacle posts one;
   - loosen the props CHECK.
   Say which one you would pick. Any stake or threshold change is a money rule (charter): it needs a decision note Kylor asks for.
5. **Bugs and drift** in 8bbd7a0:
   - Does the code match the decision note?
   - Do the card, status table, agent prompts, charter and playbook agree?
   - Does the "LANE CHANGED" Telegram line say what changed in plain words?
   - Anything the tests miss?
6. **If you recommend undoing any part:** the exact config and code changes, the decision note text, and the Telegram line, so a build
   session can do it in one commit.

## Rules

- Plain English. Lead with what Kylor should do. He is technical but not a quant.
- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`; do not take the
  lock. Scripts go in `scripts/research30/`. Commit only your document and scripts. Do not push.
- Start with `git status` and `git log --oneline | head -25`. Uncommitted cards, lanes pages and research 12 are engine output; leave them.
- No look-ahead. Put the luck range next to every result and say how many variants you tried.
- A claim about the engine names its file or table.
- Do not defer to research 26 to 29 or to decision 0044 because they exist. Disagree where the evidence says to.
- End with a short chat summary: keep / change / undo per part of 0044, and what Telegram would carry under your recommendation.

---

## Prompt to paste into the fresh session

```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-11-30-review-of-todays-changes.md, and do what it says.
Run git status and git log first. You are an independent reviewer of everything changed on Nov 30, ending in decision 0044,
which stopped sending most of Telegram's picks. Kylor is worried the engine is now too soft. Form your own view from the code
and the database before reading research 26-29, prove whether the paused lanes are really still tracked, make the best case
for undoing each part, and say keep / change / undo. Write docs/research/30-review-of-nov-30-changes.md starting with a
plain-English half page. Change nothing live, commit only your document and scripts, do not push.
```
