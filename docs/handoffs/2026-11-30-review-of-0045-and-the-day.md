# Handoff: review everything changed on Nov 30 and red team research 30 and decision 0045 (Nov 30, 2026)

Paste the prompt at the bottom into a fresh Claude Code session opened in this folder. You review and give an opinion. You change nothing
live.

## Why this exists

Nov 30 had seven sessions. Each one read the one before it:
1. Research 26: a first read of the live picks.
2. Research 27: replay and verdicts.
3. Research 28: independent review, which found the teaser cap bug.
4. Research 29: review of the proposals.
5. Decision 0044: stopped sending NFL and NBA full-game picks and college team totals.
6. Research 30: a review of 0044, which found two bugs in it.
7. Decision 0045: fixed those bugs and made tracked picks visible.

0045 was built by the same session that wrote research 30. Nobody has checked research 30's claims or 0045's code with fresh eyes. Kylor's
standing worries: the engine must not "all of a sudden become useless", it "CANNOT START DRIFTING", and he asked tonight whether it is now
"too soft" and whether it is "tracking everything in the background".

**Your job is to be the reviewer who took no part.** Red team research 30 and 0045 hardest, because nothing has checked them yet. Then
re-check the day as a whole. If any of it is wrong, too cautious, or the product of sessions anchoring on each other, say so plainly and
say what to undo.

## What changed on Nov 30

Run `git log --since="2026-11-30 00:00" --format="%h %ci %s" | grep -v "automatic commit"`.

| Commit | What |
|---|---|
| 827692a | Fix: tracker crash on pending wagers |
| e4359f7 | Research 26 |
| c79019d, 7e23a95 | Research 27; decision 0043 (Pinnacle copy time, fresh/standing L1 label) |
| 0d77c47, a6c2881 | Research 28; research 27 correction |
| 84e2e95 | Bug fix: the teaser per-game cap read `game_cap_units: 0` as $0 |
| 452310b | Research 29 |
| 8bbd7a0 | **Decision 0044**: NFL full-game tracked except news picks; NBA full-game tracked; college team totals tracked plus paper lane T1; the agent's Pass vetoes its own news; check 11; closing-line value after the price on one scale |
| b92f891 | **Research 30**: review of 0044. Keep the lane states; two bugs; new "did the market move toward us" test |
| 510027d | **Decision 0045**: two slots per game (staked, tracked); T1 rebuilt; the recap names tracked picks; lane lines say "sent" / "tracked, not sent" |

## Read in this order (form your own view before reading the reviews)

1. `CHARTER.md`, `PLAYBOOK.md`, `CLAUDE.md`. Then decisions `0026`, `0035`, `0040`, `0041`, `0044` and `0045`.
2. The code:
   - `git diff 452310b 8bbd7a0 -- src config.yaml` (0044);
   - `git diff b92f891 510027d -- src config.yaml tests` (0045).
3. The data, on a **copy** of `data.nosync/engine.duckdb`, read-only:
   - `playbook_picks` (`units`, `dollars`, `paper_reason`, `pick_key`);
   - `playbook_grades`, `paper_lane_picks` (lane `T1`), `alerts_sent` (kinds `bet`, `paper`, `system`).
   - Hourly reads have run under 0045 since 5:02 pm MT Nov 30, so there are real rows to check.
4. Only then: research 30 and its scripts (`scripts/research30/`), then research 26 to 29 if you need them.

## Red team research 30 and decision 0045 first

### 0045's code

Prove each point from the code and the database:
- **Two slots per game.** `playbook.grade_all` can now return two picks for one game, a stakeable one and a tracked one. Find every caller
  that assumed one pick per game: `log_candidates`, `card`, the board, `refit`, check 4, `lane_record`, the public page, `cancel_moved`,
  `resend_undelivered`, the tracker. Does anything double count, mislabel, or send a $0 pick as a bet?
- **The `|staked` key suffix.** A staked news pick on the same market and side as an earlier tracked pick gets the key
  `<event>|<market>|<side>|staked`. Check every place that splits or matches `pick_key` or the alert key `playbook|<key>`. Grading,
  closing-line value, CANCELLED, resend, tracker and the public page must all treat it as a normal full-game pick.
- **`playbook.is_tracked_row`** decides which slot a saved row holds by matching words in `paper_reason` ("are tracked, not sent", "this
  lane is not staked"). Is that safe?
  - What if the wording ever changes, or a stop, cap or backfill writes something else?
  - Should the slot be a stored column instead?
- **`playbook._t1_prior` runs inside `_live_college` without its own try.** If it throws (CFBD cache missing, too few rows, a new season
  with no current games), does it take down the whole college playbook pass, and with it college picks that are sent? The research 30
  session flagged this risk after building and did not fix it. Confirm or clear it.
- **T1's level.** It is computed from CollegeFootballData's closing lines (their book), while T1's picks use Pinnacle's fair line or
  Wagerhouse's line. Is that the same test research 29 ran?
  - Does `_usable` include non-FBS games that Wagerhouse never posts?
  - Does the 400-team-game start make sense in bowl season and in week 1 of 2027?
- **The recap** now lists up to 10 tracked picks plus yesterday's tracked results.
  - Does it also list paper teaser tickets and L1/D1b/T1 rows, and should it?
  - Is it still readable on a phone on a busy college Saturday?
- **Lane-line wording** (`lanes.say_state`): did the first LANE CHANGED line that went out (check `alerts_sent` kind `system`) say what
  changed in plain words?
- **The tests** (`tests/test_decision_0045.py`) drive `playbook.run` with pricing replaced. What do they not cover?
- **Is 0045 really "no tuning"?** Letting a staked pick take a game that already has a tracked pick changes which bets go out. Research 30
  called it a bug fix of 0044. Decide whether Kylor should have been told it more plainly.

### Research 30's claims

- **"The market did not move toward our number in any sport"** (`move_toward_us.py`).
  - Is `market_value` the same kind of number on the first and last read (Pinnacle fair line vs Wagerhouse)?
  - `playbook_candidates` holds only each game's winning candidate per read, and it includes C grades. Does that make the test unfair?
  - Re-run it, or a better version, and say what it shows.
- **"NFL history replicates"** (`fixes.py NFL`). Research 30 did not re-run college (`fixes.py College` failed with an environment
  error). Run it, and say whether research 29's college numbers hold.
- **The middle-ground costs** in research 30 §4 (smaller stakes, 5%+ edges only, college team totals where Pinnacle posts one, a looser
  props CHECK). Are the volumes and loss rates right? Is there a better middle ground it missed?
- **Its verdict to keep 0044's lane states.** Make the strongest case for undoing each paused lane, using only evidence no session today
  produced. Then judge.

### The day as a whole

- Did the chain of sessions anchor? Name any claim that was repeated from one review to the next without being re-checked.
- Charter fit:
  - "an agent that ... tells me when there is a bet to place";
  - decision 0040 ("every model pick is a real bet");
  - decision 0041 ("no tuning without his yes").
- Drift: do `config.yaml`, `docs/lanes/STATUS.md` (`uv run engine status` on a copy only if it doesn't write; otherwise read the committed
  file), the cards, the agent prompts, `CHARTER.md` and `PLAYBOOK.md` agree with each other and with the code?
- What Telegram actually carried after 0045, from `alerts_sent`. Compare it with what research 29 and 30 said it would carry.

## What I want from you

Write `docs/research/31-review-of-0045-and-the-day.md`.

Start with half a page Kylor can read on his phone. Its first line says what to do: **keep, change, or undo**, for each of 0044, 0045
and research 30's claims.

Then cover:
1. 0045 code findings, each with its file and line and a reproduction (a script in `scripts/research31/` or a query).
2. Research 30 claims you confirm, and those you refute, with numbers and luck ranges.
3. The day's anchoring and drift, if any.
4. Exactly what a build session should change, if anything:
   - the config and code edits;
   - the decision note text;
   - the Telegram line.

## Rules

- Plain English. Lead with what Kylor should do. He is technical but not a quant. Say "tracked, not sent", not "paper".
- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`, and don't take
  the lock. Scripts go in `scripts/research31/`. Commit only your document and scripts. Do not push.
- Start with `git status` and `git log --oneline | head -25`. Uncommitted cards, lanes pages, research 12 and `docs/lanes/READINESS.md`
  are engine output: leave them.
- No look-ahead. Put the luck range next to every result, and say how many variants you tried.
- A claim about the engine names its file or table.
- Don't defer to research 26 to 30 or to decisions 0044 and 0045 because they exist.
- End with a short chat summary: keep / change / undo per item, and what Telegram carries under your recommendation.

---

## Prompt to paste into the fresh session

```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-11-30-review-of-0045-and-the-day.md, and do what it says.
Run git status and git log first. You are an independent reviewer of everything changed on Nov 30, and the first reviewer of
research 30 and decision 0045, which nobody has checked yet. Form your own view from the code and the database (copy only)
before reading the research notes, red team 0045's code and research 30's claims hardest, and say keep / change / undo for
each. Write docs/research/31-review-of-0045-and-the-day.md starting with a plain-English half page. Change nothing live,
commit only your document and scripts, do not push.
```
