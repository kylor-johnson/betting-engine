# Handoff: independent review of the live picks and the method (Nov 30, 2026)

Paste the prompt at the bottom into a fresh Claude Code session opened in this folder. That session reviews and gives an opinion; it changes
nothing live. Its opinion comes back to the session that wrote research 27, which reviews it before Kylor decides anything.

## Why this exists

The engine has been staking picks since Nov 23, about a week. Research 27 (same day as this handoff) replayed the live rule over past
seasons and recommended stopping four kinds of bets: NFL team totals, college team totals, NBA spreads and totals that go out only after
the research agent overrides a CHECK, and NFL spreads and game totals. Kylor's reply: it has been less than a week. Before anything
changes, he wants an independent session to grade every live pick against **all of the original methodology**, and to use the historical
data **within reason**, because the game changes: NFL teams go for it on fourth down far more than they used to, NBA stars sit
(load management), and so on. An old season may teach the wrong lesson.

**Kylor's line: "we cannot be losing at an 8%+ clip already."** Staked playbook picks graded by Nov 30 afternoon (teasers not included):
31-34, −2.2 units on 32.5 staked, **−6.8% of what was staked**. College 19-19 (−3.3%), NFL 7-5 (+14.3%), **NBA 5-10 (−32.4%, closing-line
value −3.5%)**. By market: sides −15.2% (but closing-line value +2.7%), team totals −9.2% (closing-line value −2.0%), totals +6.1%,
props +7.0% (closing-line value −2.6%). The first job is to explain this: how much is a week of coin flips, how much is the method, and
which lane, if any, shows both a loss and a bad closing-line value (the two agreeing is the signal that matters). Recount from the tables.

**Be an outside reviewer.** You are not here to confirm research 27. Form your own view from the data first. Then read research 27 and say
where you agree, where you disagree and why. If the right answer is "it's too early to stop anything", say so with the numbers. If it is
"stop now", say that.

## Read first, in this order

1. `CHARTER.md` (purpose, lanes, money rules, locked decisions; wins over everything), `PLAYBOOK.md` (how a pick is chosen: the method you
   grade against), `CLAUDE.md` (how code is built; tests never look ahead; weather is the forecast, not what happened).
2. **The original methodology**, oldest first, so you know what the model was meant to do:
   `HANDOFF.md` (Phase 0 brief), `docs/research/00-red-team.md`, `01-picks-engine.md`, `03-sharp-style-handicapping.md`,
   `docs/decisions/0018-*` to `0022-*` (the playbook: game script, blend toward Pinnacle, A/B/C grades, CHECK), `docs/research/14-deep-review.md`
   (where money could come from), `15-script-model.md`, `16-nba-college-scripts.md`, `17-script-additions-and-matchups.md`,
   `18-model-evaluation.md`, `22-final-audit.md`, `24-full-audit.md`, `25-tuning-check.md`.
3. Then the decisions since (`docs/decisions/0023-*` to `0043-*`). The newest wins; 0040 (every model pick is a real bet), 0041 (no caps, no
   tuning) and 0042 (no CANCELLED messages) are the current state.
4. `docs/research/26-first-read.md` (the first read of live picks).
5. **Last**, after you have your own numbers: `docs/research/27-history-review.md` and `scripts/research27/replay.py`.

## What is live and what to grade

All six lanes are staked (CHARTER "The lanes"): NFL, college and NBA spreads/totals/team totals; NFL and NBA player props; NFL Wong teasers.
Three paper lanes run at $0 (`docs/lanes/PAPER-LANES.md`), plus college openers and NBA news props.

Database: `data.nosync/engine.duckdb`. **Work on a copy** (`cp` it to your scratch folder); the hourly read writes to the real one. Connect
read-only. Tables that matter:

| What | Tables |
|---|---|
| Staked playbook picks and their grades | `playbook_picks` (frozen line, price, grade, edge, our/market/own number, `price_edge`, `blend_weight`, `dont_bet_past`, `rule_version`), `playbook_grades` (result, `profit_units`, `pinnacle_close`, `clv_points`, `clv_chance`) |
| Every candidate, picked or not (A/B/C) | `playbook_candidates` |
| Teasers | `teaser_tickets`, `teaser_legs`, `teaser_grades` |
| Paper lanes, college openers, news props, stale-number alerts | `paper_lane_picks`/`_grades`, `college_opener_*`, `news_prop_picks`, `stale_alerts`/`stale_grades` |
| What reached Telegram | `alerts_sent` |
| What Kylor actually bet | `wagers`, `legs` (the tracker matches them: `src/engine/bets/tracker.py`) |
| Every line we read | `line_snapshots` (Wagerhouse, Pinnacle, DraftKings; hourly plus 10-minute fast reads), `derivative_snapshots`, `prop_evals`, `pinnacle_copies` (from Nov 30) |
| Rule changes over the week | `rule_versions` |

As of Nov 30 about 1pm MT: about 66 graded staked picks (research 26). By market across sports: sides 18, totals 9, team totals 30, props 9.
By sport: college 38, NFL 12, NBA 16. Plus 4 teaser tickets and 34 stale-number alerts. Recount; do not trust these.

Known measurement facts: Pinnacle's free feed is a copy remade about every 15 minutes (research 27). Closing-line value is against
Pinnacle's last read before the start (`CLAUDE.md`, "Closing-line value"). Rules changed several times during the week (`rule_versions`,
decisions 0033 to 0042), so some picks were made under different settings.

## What I want from you

Write `docs/research/28-independent-review.md`. Start with a half page in plain English: **"Is anything working, is anything clearly not,
and is it too early to tell?"**, then:

1. **Grade every live pick against the full original method, not just win/loss.** For each staked pick (and teaser leg) say:
   - did it follow the playbook steps as written at the time (script, adjustments, blend, minimum edge, CHECK, one per game, don't-bet-past);
   - result, closing-line value, and how much of its edge was price (Wagerhouse against Pinnacle) and how much was our handicap;
   - whether Kylor bet it, at what number (tracker).
   Then roll up by sport, market, grade, timing (days or hours before the start), edge size, price-edge versus handicap-edge, and rule version.
   Give the luck range next to every result. Say how many slices you looked at.
2. **Judge the result against what a week can show.** How many picks would it take for each lane to show an edge of the size the playbook
   claims, at the closing line and in money? Is anything already outside its luck range, good or bad?
3. **Use history within reason.** Re-run the parts of the method that history can test, weighting recent seasons, and say which old
   seasons still apply. At least consider:
   - NFL: fourth-down aggressiveness rising since about 2018; the 2023 fair-catch and 2024 dynamic kickoff rules (more drives starting
     further up the field, totals); scoring and totals drifting down since 2022; two-high shells; kicker range. Does the script's points
     model hold on 2023-2026 alone, versus 2016-2022?
   - College: the transfer portal and NIL since 2021, the 2023 clock rule (fewer plays), the 12-team playoff from 2024 (late-season and bowl
     motivation, opt-outs).
   - NBA: the 2023-24 player participation policy and load management, rest on back-to-backs, the three-point and pace era; minutes-weighted
     injuries (the script cannot see who sits, CHARTER).
   For each: what the data we hold can show (`data.nosync/raw/`: nflverse 1999-2026 with play-by-play from 2015, CollegeFootballData
   2021-2026, ESPN NBA about 4,200 games 2023-24 on), what it cannot, and whether it changes the verdict on any lane.
4. **Red-team research 27** after your own numbers: its replay bets at the closing line at -110, so it tests only the handicap and none of
   the price or timing. Is that fair to the live engine? Is its verdict per area right? Did it miss a lane that works, or a reason a lane
   could do better live than on paper?
5. **Your opinion per lane**: keep staked as is, keep but change (what, with the test and the kill number set in advance), track without
   sending, or too early (and the date or pick count at which to look again). Say plainly where you disagree with research 27.

## Rules

- Plain English. Kylor is technical but not a quant. He reads this on his phone: the first line says what he should know.
- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`, and do not take
  the session lock. Scripts go in `scripts/research28/`. Commit only your document and scripts. Do not push.
- Run `git status` and `git log --oneline | head -20` first. Uncommitted cards, `TRACKER.md`, `STATUS.md`, `PAPER-LANES.md` and research 12
  are engine output; leave them. `docs/lanes/READINESS.md` is an untracked page retired in decision 0027 but still regenerated; leave it.
- No look-ahead: a test uses only what was known before the game. Weather in any test is the forecast at bet time. Anything tuned is checked
  on seasons it never saw. Report how many variants you tried.
- A claim about the engine names its file or table. A claim about the world (rule changes, league trends) needs a link you opened; mark
  anything you could not open.
- Logins are in `.env`; never print them. You do not need Wagerhouse or Telegram for this.
- Public, free data you can read without a login or sign-up: use it without asking. Do not lift keys from a website's code.
- End by committing and writing a short chat summary that leads with your opinion per lane.

---

## Prompt to paste into the fresh session

```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-11-30-independent-review.md, and do what it says.
Run git status and git log first. You are an independent reviewer: grade every live pick since Nov 23 against the full original
methodology, use the historical data within reason (weight recent seasons; say which old seasons no longer apply because the game
changed, like fourth-down aggressiveness, kickoff rules, the transfer portal and NBA load management), form your own view before you
read research 27, then red-team it. Write docs/research/28-independent-review.md, starting with a plain-English half page on whether
anything is working, anything is clearly not, or it is too early to tell, and give an opinion per lane. Change nothing live, commit
only your document and scripts, do not push.
```
