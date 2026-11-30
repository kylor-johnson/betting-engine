# Handoff: independent review of the proposed lane changes, before Kylor decides (Nov 30, 2026)

Paste the prompt at the bottom into a fresh Claude Code session opened in this folder. You review proposals and give an opinion. You change
nothing live.

## Why this exists

Two reviews today (research 27 and the independent research 28) ended with the same proposals: stop sending three kinds of bets and add one
rule. Kylor's worry, in his words: he does not want this model to "all of a sudden become useless", and it "CANNOT START DRIFTING". He wants
any change to be tuned on the **initial model** (the playbook), the **learnings from the 60+ live bet suggestions**, and the history, not
a reflex to switch things off.

So the question is not only "are the proposals right?" It is: **what is the smallest set of changes that stops the clear losses and keeps the
engine useful (it still sends real, reasoned bets in all three sports), with a written path back for anything paused?** If a lane can be
fixed instead of stopped, say how, and whether the data supports it now.

**Argue the other side on purpose.** For each proposal, make the best case against it before you give your opinion.

## The proposals under review

From `docs/research/27-history-review.md` (with its correction section at the end) and `docs/research/28-independent-review.md` section 5:

1. **NFL spreads, totals and team totals: track, don't send.** Reason: the NFL script's weight against the market is −0.35 on 2023-26
   (+0.02 on 2018-22); its big gaps are mostly news it cannot see. Last week: 8 staked picks, 7-5 (+0.86 units).
2. **College team totals: track, don't send.** Reason: break-even at -110 over 1,341 replayed picks, but Wagerhouse prices them at -115 to
   -125; live −1.8% after the price; 7 of 18 had no Pinnacle close to grade. Last week: 18 picks, 9-9.
3. **NBA spreads, totals and team totals: track, don't send.** Reason: 0 of 14 live NBA picks beat the close; all 10 team totals were overs;
   the NBA script sits about 2 points a team above the market this season while scoring fell (53-81 at gaps of 4+). Last week: 11 picks.
4. **A news number the research agent itself marked Pass cannot make a staked pick** (Oklahoma City −13, research 28 §1).
5. **Reporting only:** closing-line value after the price, on one scale for every market, on the tracker and record.
6. **A daily check:** a staked lane that issues only $0 picks for several days gets a system line (the teaser bug hid for five days).

Kept as is in both reviews: college spreads and game totals, NFL and NBA props (too early), NFL teasers (bug fixed in 84e2e95), CHECK holds.

Net effect if all are accepted: about half of last week's volume stops reaching Telegram. NFL would send props and teasers only, NBA props
only, college spreads and totals only.

## Read first

1. `CHARTER.md` (purpose, the drift guard, locked decisions, money rules), `PLAYBOOK.md` (the initial method), `CLAUDE.md`.
2. `docs/research/28-independent-review.md` and its scripts `scripts/research28/` (re-run commands at its bottom).
3. `docs/research/27-history-review.md` including the correction at the end, and `scripts/research27/replay.py`.
4. `docs/research/26-first-read.md`, `15-script-model.md`, `16-nba-college-scripts.md`, `18-model-evaluation.md`, `23-cfb-model-review.md`,
   `24-full-audit.md`.
5. Decisions `docs/decisions/0018-*` to `0022-*` (the playbook), `0026` and `0035` (Kylor chose to stake lanes whose tests lost),
   `0040` (every model pick is a real bet), `0041` (no caps; no tuning without his yes), `0043`.

Database: `data.nosync/engine.duckdb`. **Work on a copy**, read-only.

## What I want from you

Write `docs/research/29-proposal-review.md`. Start with a plain-English half page that Kylor can read on his phone: **which proposals to
accept, which to change, which to reject, and what the engine would still send on Telegram afterwards.** Then:

1. **Per proposal:** the best case against it, your opinion (accept, change, reject), and the evidence. Use the live picks
   (`playbook_picks`, `playbook_grades`, `playbook_candidates` with A/B/C), history by era (research 28 §3), and the original playbook's
   intent. Say what each one costs Kylor (bets he no longer gets) and what it saves.
2. **Fix instead of stop?** For each lane proposed to stop, test whether a narrow fix is supported **now** by data the fix never saw, for
   example:
   - NBA: re-centre the script's scoring level on this season's games before the test window (a level, not new features), then check on
     later games. Or a cap on how far above the market an NBA team total may sit.
   - NFL: refit on recent seasons only, or full-game picks only when sourced, unpriced news moves the number (the college "news pick" path).
   - College team totals: require Pinnacle's team total to exist (gradable), and price the bar at Wagerhouse's real -115 to -125.
   Walk-forward only, report every variant you try, and say plainly when the data cannot support a fix yet. A fix you recommend still needs
   Kylor's yes (decision 0041: no tuning without it).
3. **"Useful" after the change:** expected picks per week per sport on Telegram (from the last week's candidates), so Kylor can see the
   engine will not go quiet. Flag any sport left with nothing.
4. **A path back for every paused lane:** the exact test, the pick count or date, and the number that turns it back on. Written so a future
   session cannot skip it.
5. **Drift:** for whatever you recommend, list every file and setting that must change in the same commit (`config.yaml` lanes and
   switches, `CHARTER.md`, `PLAYBOOK.md`, `ops/agent_prompt*.md`, config comments, the status table) and the one Telegram lane-change line
   Kylor would get. Check the charter's drift guard and the sport parity rule (decision 0030) against it.

## Rules

- Plain English. Lead with what Kylor should do.
- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`; do not take the
  lock. Scripts go in `scripts/research29/`. Commit only your document and scripts. Do not push.
- `git status` and `git log --oneline | head -20` first. Uncommitted cards, lanes pages and research 12 are engine output; leave them.
- No look-ahead. Anything tuned is checked on games it never saw. Report how many variants you tried and put the luck range next to every
  result.
- A claim about the engine names its file or table; a claim about the world needs a link you opened.
- Public free data: use it without asking. Never print logins.
- End with a short chat summary: accept / change / reject per proposal, and what Telegram would still carry.

---

## Prompt to paste into the fresh session

```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-11-30-proposal-review.md, and do what it says.
Run git status and git log first. You are an independent reviewer of six proposed changes. Argue against each one before
giving your opinion, test whether a narrow fix is supported instead of stopping a lane (walk-forward, games it never saw),
and make sure the engine stays useful in all three sports with a written path back for anything paused. Write
docs/research/29-proposal-review.md starting with a plain-English half page. Change nothing live, commit only your document
and scripts, do not push.
```
