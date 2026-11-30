# 31. Review of decision 0045, research 30 and the whole of Nov 30 (Mon Nov 30, 2026)

Handoff: `docs/handoffs/2026-11-30-review-of-0045-and-the-day.md`. Review only. Nothing in `src/`, `ops/`, `config.yaml`,
`adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md` changed, and I took no lock. My scripts are in `scripts/research31/`. My data is a copy
of `engine.duckdb` taken at 4:38 pm MT (23:38 UTC). I read the code and the data first, and read research 30 only after that.

## What to do (read this on your phone)

**0044: keep. 0045: keep, with four small fixes. Research 30: mostly right; one claim overstated, one example wrong.**

- **Is it too soft? It's honest, but it's about to get very quiet, and nobody said so plainly.** College regular season ends this
  weekend. After Dec 5, until bowls start around Dec 19, Telegram will carry about **1 to 4 bets a week**: NFL teasers, the odd college
  game, and almost nothing else. Props have sent nothing since Nov 24. **The NFL news path has never fired.** In all 65 playbook
  messages since it was built there were 0 news picks. It also can't use the most common kind of QB news. A starter hurt on Sunday
  (Watson, today's example) is out before next week's lines exist, so there is no "before" number to measure against. The card says
  so: "not applied: no Pinnacle line stored from before the news". Research 29 used Watson as its example of a news pick. It isn't one.
- **Is it tracking everything? Yes.** Every NFL and NBA full-game pick and every college team total is still issued, frozen and graded
  at $0. From tomorrow's 9am recap they are named too. Four test lanes also run at $0 off the recap. If you keep 0044, you lose
  nothing you'd learn by betting. You just don't pay to learn it.
- **Was stopping right? Yes for NBA. Yes for NFL, though the evidence is weaker than "every variant lost" makes it sound. A coin flip for
  college team totals.** I re-ran all three histories and got the same numbers. The NFL's live week was its best lane (5-3, beat the
  close on 7 of 8), but 8 picks can't outweigh 2,826 team-games. College team totals are the one place I'd say the call was close. By
  history they are college's best market and sides its worst, yet sides are bet and team totals aren't. All of it is inside the luck
  range.
- **0045's code works.** T1 now runs: I ran it on the copy, and it priced every posted college team total with the right level. It
  wrote nothing tonight only because one college game has team totals posted. **Four fixes, none urgent:**
  1. Your bet on a Friday news pick would be credited on the tracker to Tuesday's $0 tracked pick on the same side.
  2. A $0 tracked pick can be saved under a "staked" key.
  3. Which slot a saved pick holds is read from the wording of its note, so one wording edit would bring back research 30's bug.
  4. A T1 error would stop all college picks, sent ones included.
- **The day anchored.** Five sessions in one afternoon. 0045 was built six minutes after the review that proposed it, by the same
  session, and replaced 0044's code before 0044 ever ran a read. Section 3 lists what was repeated without being re-checked.

**Under my recommendation Telegram carries:** NFL teasers, college spreads and totals, college team-total news picks, NFL news picks
(rare: midweek news only), NFL and NBA props (rare: CHECK holds them), the 9am recap with every tracked pick named, and system lines.
**Your one decision:** accept the quiet, or ask for an "action" lane on purpose. No data today supports one. If you want one anyway,
research 30's quarter-unit NFL option is the cheapest, at about $8 a week.

---

## 0. What ran, and when

- 0044 was committed at 4:11 pm MT, research 30 at 4:24 pm and 0045 at 4:30 pm. The handoff says reads "have run under 0045 since
  5:02 pm". That was written at 4:35 pm, so it describes a read that hadn't happened.
- The first and only read under the new code so far is the **4:33 pm** read (`poll.log` 23:33 UTC). 0044's own code never ran a read
  before 0045 replaced it.
- That read issued no picks. It sent one line, the LANE CHANGED message (`alerts_sent` key `status-changed|97dc36ce6b0f46e9|…`,
  delivered). It wrote no T1 row (see §1.5). No failure was logged.
- Telegram since 0044, from `alerts_sent`: that one system line. The last bet was the college Over 40 at 4:02 pm, under the old rules.
- `uv run pytest`: 362 passed.

## 1. Decision 0045's code

Every finding has a reproduction: `uv run python scripts/research31/slot_repro.py <copy>` (R1 to R4, in memory, sends nothing).

### 1.1 Two slots per game: the callers

I followed every caller that assumed one full-game pick per game.

| Caller | Two rows on one game: OK? | Why |
|---|---|---|
| `run` (`playbook.py:917-925`) | Mostly; see R1 | The staked and tracked slots are checked separately. |
| `_send_and_save`, `resend_undelivered` (`playbook.py:1295-1369`) | Yes | Alert key = `playbook|` + the exact `pick_key`. Resend selects `dollars > 0` only, so a $0 pick is never sent as a bet. |
| `cancel_moved` / `cancel_reason` | Yes | Reads columns, not the key, for full-game picks. `dollars > 0` only. Held back anyway (decision 0042). |
| `grade` (`playbook.py:1728`) | Yes | Grades from the `event_id`, `market` and `side` columns. The `|staked` suffix is never parsed for full-game picks. |
| `grade_candidates`, `refit` | Not affected | They read `playbook_candidates`, not picks. |
| Checks 1, 2 and 3 (`checks.py:39, 178`) | Yes | Exact key join and `dollars > 0`. |
| Check 11 (`checks.zero_stake_lanes`) | Yes | `EXPECTED_ZERO` includes both tracked wordings. |
| `lane_record`, `lane_events` (stop, review line) | Yes | `units > 0` only. |
| `record` / card "Record" line | Yes, labelled | Counts tracked and staked together "at the grade's size" with "(staked)" beside it, as before. |
| Public page (`public_page.data`) | Yes | Skips `paper` and `$0`. |
| **Tracker matching (`tracker.match`)** | **No: R2** | See below. |

**R1. A tracked row can carry the `|staked` key.** Order matters. Say a staked NFL news pick comes first (key `g1|side|home`). Then the
news gets priced in, and the script alone still likes the same side. The tracked pick collides on the key and becomes
`g1|side|home|staked` at $0.
- Nothing sends or grades it wrongly. But the key says the opposite of what the row is, and `alerts_sent` keeps the same misleading key.
- Code: `playbook.py:924-925` adds `|staked` whatever the new row's slot is.
- Fix: add `|staked` only when `want_staked`, and `|tracked` otherwise.

**R2. Your bet goes to the wrong row on the tracker.**
- `tracker.recommendations` returns $0 picks too (`WHERE nominal > 0`).
- `tracker.match` walks picks in issue order and gives each wager to the first pick it fits (`tracker.py:199-214`).
- A Tuesday $0 tracked pick and a Friday staked news pick on the same market and side both fit your Friday bet, and Tuesday comes first.
  The tracker would show your bet against the $0 pick, and the real one as "not bet". Reproduced in R2.
- This can only happen since 0045, which allows two rows on one market and side.
- Fix: in `match`, try sent picks before $0 ones (`for r in sorted(recs, key=lambda r: (r.paper, r.sent))`).

### 1.2 `is_tracked_row` reads words (R3)

`playbook.is_tracked_row` decides a saved row's slot by looking for "are tracked, not sent" or "this lane is not staked" in
`paper_reason` (`playbook.py:436-441`).

What it gets right today:
- every text that can be written (stop, caps, game cap, weekly cap, backfill) falls on the right side;
- staked rows have `paper_reason` NULL;
- a stop-tripped stakeable pick keeps the staked slot, as the note says.

**It is fragile.** One wording edit in `_paper_or_staked`, or a future reason containing those words, flips the meaning. Rows already
stored keep their old text, so an edit can't be fixed going forward only.
- R3 changes the wording on a stored tracked row. The Friday news pick is then blocked again: research 30's bug 1, back silently.
- Check 11's `EXPECTED_ZERO` and the recap's regex hang on the same words.

**Fix: store the slot.**
1. Add `playbook_picks.slot` (`'staked'`/`'tracked'`), written at insert from `want_staked`.
2. Backfill existing rows once with today's `is_tracked_row`.
3. Make the guard in `run` read the column.

It's one column and one line in the guard.

### 1.3 `_t1_prior` can take down the college pass (R4): confirmed

- `_live_college` calls `_t1_prior` and the T1 per-game pricing with no `try` around them (`playbook.py:767, 786-792`).
- `live_games` sits inside `run`'s single `try`. An exception there makes the whole College pass return
  "playbook College failed": no sent college side or total, and no card.
- R4 makes `_t1_prior` raise on the copy, and `live_games('College')` raises.

**How likely?** Low. `_t1_prior` uses the same `_usable` rows and the same ridge as `fit_live`, which runs first, and it returns `None`
when data is short. But a $0 test lane must never be able to stop a sent lane.
- Fix: wrap both in `try`, set `t1 = None`, and append a problem line.

### 1.4 T1's level: the same test as research 29?

- **The level is computed the same way:** the model is fitted on earlier seasons only. The level is the average of (CFBD closing
  implied team points − that model) over this season's played `_usable` team-games, FBS-vs-FCS included as in research 29. The
  warm-up is 400.
- My run on the copy matches the note exactly: 2,236 team-games, level −0.39 (`scripts/research31/t1_live.py`).
- **What it bets on is not the same.** Research 29 bet at the *implied* team points, at the close, graded on the score. Live T1 bets
  Wagerhouse's *posted* team total against Pinnacle's fair one, graded on closing-line value. Those are different markets: books
  shade posted team totals.
  - So research 29's 336-261 says "the level fix makes our number better". It does not say "T1 picks would win at Wagerhouse".
  - The live 60-graded test is the real test, as 0044 says.
- **Non-FBS games:** they're in the level, as in research 29. Wagerhouse rarely posts them, so they never become T1 picks. That's
  harmless.
- **Bowl season:** fine. The level carries the whole season.
- **Week 1 of 2027:** a small hole.
  - `season = max(r["season"] for r in rows)` counts finished games only.
  - Before the first 2027 game is final, "this season" is still 2026, which has more than 400 team-games. So T1 would price opening
    weekend with last season's level.
  - Once one 2027 game is final, the warm-up applies.
  - Same root as the live college script, which also prices week 0 with last season's form (a known research 23 issue).
  - Fix if wanted: require the newest finished game to be within 21 days.

### 1.5 T1 tonight: working, just thin

On the copy, `t1_live.py` priced 10 college games. Wagerhouse posts team totals on only one of them (Louisiana Tech at Georgia
Southern): 4 sides, best edge −0.3%, so nothing to freeze. The empty `paper_lane_picks` is the slate, not a bug. Bowls will fill it.

### 1.6 The recap

- **Rows:** it lists `alerts_sent` kind `paper` from the last 24 hours. That's $0 playbook picks and paper teaser tickets, not the test
  lanes (L1, F1, D1b, T1), which never write `alerts_sent`.
  - Test lanes left out: right. They test other signals, not the model's picks.
  - A paper teaser is named as "Tracked: NFL 2-team 6-point teaser at -110:", which says nothing. Show its legs or leave it out of the
    names.
- **No order:** `rows[:10]` has no `ORDER BY`, so which 10 you see is arbitrary. Add `ORDER BY ts_utc`.
- **No reason per pick:** the charter says "each tracked pick … by name with why". The code gives the reasons as one grouped count, not
  per pick. Either add a short reason per line or change the charter's words.
- **Phone length:** last week had about 8 NFL, 13 NBA and 18 college-team-total tracked picks, so the busiest 24 hours is roughly
  10 to 15. The cap of 10 plus "…and N more" keeps it to a screen. Fine.

### 1.7 The LANE CHANGED line that went out (4:32 pm)

```
- College football spreads and totals: now SENT (TEAM TOTALS TRACKED, NOT SENT; NEWS PICKS SENT) (was sent). Tracked picks are still made…
- NBA spreads and totals: now TRACKED, NOT SENT (was sent). …
- NBA spreads and totals: model playbook script is now tracked, not sent (was staked by choice).
- NFL spreads and totals: now TRACKED, NOT SENT (NEWS PICKS SENT) (was sent). …
```

- Plain enough to act on. It says what is no longer sent, that tracked picks are still made and graded, and where the reasons are.
- Two rough edges:
  - "now SENT … (was sent)" for college reads as no change;
  - the model lines still say "staked by choice".
- No action needed. Research 30's hand-written version would have been clearer, but sending it now would be a second message about the
  same change.

### 1.8 What the tests don't cover

`tests/test_decision_0045.py` covers news after tracked, staked blocking staked, side vs team total in one read, tracked after staked,
T1 freezing, `_t1_prior` without look-ahead, the recap text and the wording. **Not covered:**
- the reverse order (R1);
- tracker matching with two rows (R2);
- the slot surviving a wording change (R3);
- a T1 failure leaving college picks alone (R4);
- a stop-tripped stakeable pick holding the staked slot (claimed in the note, untested);
- `_live_college`'s real T1 wiring (the test hands `log_t1_games` a made-up game);
- the recap with a paper teaser in it.

### 1.9 Is 0045 really "no tuning"?

- The NFL half is plainly what 0044 says ("a news pick is kept ahead of a bigger script-only pick").
- The college half goes a step further, and you should hear it in one line. On a college game where the team total used to be the pick
  (it had the bigger edge), 0045 now **bets the side or total instead** and tracks the team total beside it.
  - Before 0044, those games carried the team total, staked.
  - Under 0044 as built, they carried nothing staked.
  - Under 0045, they carry a smaller-edge side or total.
- That follows from "college spreads and totals stay staked". Still, it's a pick-selection rule nobody wrote down. It also puts money on
  college's weakest market by history (sides 56-59, §2.2).
- Keep it, because it matches what you chose in 0035. But it should have been said plainly.

## 2. Research 30's claims

| Claim | Verdict | Evidence (luck range; variants) |
|---|---|---|
| Bug 1: a $0 tracked pick blocks the stakeable one | **Confirmed**, and 0045 fixes it | Reproduced by research 30's script and by 0045's tests. Two new edge cases (R1, R2). |
| Bug 2: T1 writes nothing and reads only slot winners | **Confirmed**, and 0045 fixes it | `log_candidates` gets `grade_all`'s output (`playbook.py:909`). T1 now runs (§1.5). |
| NFL history replicates | **Confirmed** | `fixes.py NFL`, re-run: live rule 133-145, 47.8% (luck ±5.9%), weight −0.15 ± 0.08. Identical. |
| College history (not run by research 30) | **Confirmed** | `fixes.py College`, run tonight: team totals at −115 333-289 (luck ±3.9%); level variant 336-261, 56.3% (luck ±4.0%); weight +0.10 ± 0.04. Identical to research 29. |
| NBA history | **Confirmed** | `fixes.py NBA`: weight −0.04 ± 0.06 overall; this season +2.25 points high, −0.24 ± 0.20. |
| "The market did not move toward our number in any sport" | **Confirmed for NBA and college; NFL can't say** | Research 30's test had a selection bias (§2.1). My fairer version agrees: all −0.25 ± 0.23 points. NFL −0.13 ± 0.95 on 23 is no information. |
| College team totals "have to beat −115 to −125" | **Overstated** | Of 18 live college team-total picks, 9 were at −110 or better (2 at +120, one each at +125 and +130). The history behind "break-even at −115" uses implied team points, not posted lines. |
| "0 to 2 NFL news picks a week" (research 29, carried by 30) | **Not supported** | 0 news picks in 65 playbook alerts since decision 0029. The example given (Watson) can't count (§3). |
| Middle-ground costs (§4 of research 30) | **About right** | The arithmetic checks. The quarter-unit NFL option at about $8 a week is the cheapest, and no option has evidence behind it. |

### 2.1 The market-move test, redone

- **The flaw:** research 30 read `playbook_candidates.last_market_value`. That column is only updated on reads where the candidate is
  still its game's winning candidate, because `log_candidates` is called with `grade_all`'s output.
  - A candidate whose edge shrinks because the market came our way usually stops winning, so it stops being updated before the close.
    That biases the test *against* "toward us".
  - The market number also switches between Pinnacle's fair line and Wagerhouse's line.
- **My version** (`scripts/research31/move_toward_us_v2.py`, one pre-set variant, sides and totals only): our first number for every
  game and market ever priced, against Pinnacle's own raw line at that moment and at its last read before kickoff, from
  `line_snapshots`, one source throughout.

| Group | Game-markets | Moved toward / away | Average move toward ours (points, ±2 s.e.) |
|---|---|---|---|
| All | 195 | 63 / 81 | −0.25 (±0.23) |
| College sides | 68 | 30 / 24 | −0.01 (±0.37) |
| College totals | 56 | 12 / 24 | −0.36 (±0.37) |
| NBA sides | 18 | 8 / 5 | +0.28 (±0.51) |
| NBA totals | 30 | 5 / 18 | −0.98 (±0.62) |
| NFL sides + totals | 23 | 8 / 10 | −0.13 (±0.95) |

The conclusion stands. Nothing moves our way, and NBA totals move clearly away, consistent with the NBA script running high. NFL is too
small to say anything either way, so "in any sport" should read "in NBA and college".

### 2.2 The strongest case for undoing each paused lane, using only evidence from before today

**NFL full-game.**
- The case for undoing:
  - You staked it knowing the script had no proven edge. Research 15's walk-forward weight for 2024-26 was 0; decisions 0035 and 0040
    say so.
  - Your reason in 0040 was "to see the results of how the model is working".
  - Live, it's the best lane: 5-3, +0.82 units (luck ±2.75), closing-line value +3.0% on 8 (`STATUS.md`).
- **My judgment: keep it tracked.**
  - Today's new fact is that the unclipped weight is *negative* (−0.15 ± 0.08, about 2 standard errors), not zero. That is the real
    evidence.
  - "Every one of six variants lost" adds little on top: it's the same games six ways, and every variant's record is inside its luck
    range.
  - Tracking still shows you "how the model is working" for $0. The live sample you wanted keeps growing.

**NBA full-game.**
- The case for undoing: very weak. It was already shown-only once (0036) before 0040 restored it.
- Live: 3-8, −2.68 units (luck ±3.11), closing-line value −3.7% on 10.
- **Keep it tracked.**

**College team totals.**
- The case for undoing:
  - They are college's best market in history: 562-488 at −110, 53.5% (luck ±3.0%).
  - Half the live picks were at −110 or better.
  - Sides, which stay sent, are its worst: 56-59, 48.7% (luck ±9.1%).
  - Live closing-line value: team totals −1.8% (±1.5) on 11, sides +0.5% (±1.8) on 15.
- **My judgment: keep them tracked, but know it's close.** It's inside the luck range either way, and both the live rule and T1 are
  graded at $0 for the Jan 12 test, so nothing is lost by waiting.
- Separately: by the yardstick used on the NFL, college sides would be tracked too. That stays your call (0035).
- **One thing worth a future test, not now:** college is the only sport whose script has a clearly positive weight against the close,
  +0.10 ± 0.04. The live blend gives it 0.25 to 0.4, about 3 to 4 times that. A re-fit is tuning (decision 0041), so I'm only noting it.

## 3. Anchoring and drift

**Repeated without being re-checked:**
1. **"The Watson-out entry is the kind" of NFL news pick** (research 29, carried by 0044 and research 30's Friday-QB scenario). The card
   from the same day says it was not applied, because no Pinnacle line existed before the news.
   - Sunday and Monday injuries land before the next week's lines are posted, so the news path only works for midweek news (practice
     reports, Friday statuses, inactives).
   - Nobody checked whether a news pick had ever been issued. None has.
2. **"0 to 2 news picks a week."** No data behind it (0 ever).
3. **"College team totals must beat −115 to −125"**: see §2.
4. **"Lost in every variant"** was read as six confirmations. It's one dataset. The weight's standard error is the honest measure.
5. **"Hourly reads have run under 0045 since 5:02 pm"** (this review's own handoff). Written at 4:35 pm about a future read.
6. **Process.**
   - Research 29 was at 3:59 pm, 0044 at 4:11, research 30 at 4:24, 0045 at 4:30.
   - The session that reviewed 0044 built the fix six minutes later, so its review was never reviewed before going live.
   - 0044's code never ran a read before being replaced.
   - Every claim about what 0044 "did live" was a simulation.

**Drift.** I diffed `config.yaml`, `STATUS.md`, the cards, the agent prompts, `CHARTER.md` and `PLAYBOOK.md`. They agree on lane
states and on 0045. Three mismatches:
- `CHARTER.md:67` still says "At most 1 unit on any one game across picks and teaser legs". Decision 0041 removed that, and `config.yaml`
  has `game_cap_units: 0`. The charter says it wins over the code, so this contradiction should not stand. It predates today, and none
  of today's five reviews caught it.
- The card text (`playbook.py:1575`) says "At most one unit a game across picks and teaser legs". That's false since 0041, against drift
  guard rule 4 ("cards say what they actually do").
- `STATUS.md`'s props lanes say "at most 0 a game and 0 a week". That's how 0 = off prints. It reads as "never".

**Charter fit.**
- "An agent that … tells me when there is a bet to place": still true. It now tells you less often, because it found less.
- Decision 0040 ("every model pick is a real bet") is replaced for these lanes by 0044, with your yes, as the charter allows.
- Decision 0041 ("no tuning"): 0044 changes lane states only, and 0045 is a bug fix, apart from §1.9.

## 4. What a build session should change

All of these are bug fixes or text alignment under decision 0041. No lane state, stake, weight, threshold or read time changes.

**Code** (take the lock):
1. `playbook.py` `run`:
   - add `slot` to `playbook_picks` (`ALTER TABLE … ADD COLUMN IF NOT EXISTS slot VARCHAR`);
   - write `'staked' if want_staked else 'tracked'` at insert;
   - backfill NULLs once from `is_tracked_row`;
   - the guard reads `slot`;
   - the key suffix is `|staked` or `|tracked` by the new row's slot (R1, R3).
2. `tracker.match`: iterate `sorted(recs, key=lambda r: (r.paper, r.sent))` (R2).
3. `playbook._live_college`: wrap `_t1_prior` and the per-game T1 pricing in `try`, with `t1 = None` and a problem line on failure (R4).
4. `tracker.not_sent_line`:
   - `ORDER BY ts_utc`;
   - a short reason on each "Tracked:" line;
   - name a paper teaser by its legs, or leave it out of the names.
5. `playbook.card` (line 1575): drop "At most one unit a game across picks and teaser legs".
6. Tests, one per item, as R1 to R4 in `scripts/research31/slot_repro.py`, plus a stop-tripped stakeable pick holding the staked slot.

**Documents:**
- `CHARTER.md:67`: remove the one-unit-a-game sentence, citing 0041. This only aligns the charter with a decision you made. Because it's
  the Money section, the build session should name it in its summary.
- `PLAYBOOK.md` section 9: add 0046's row.

**Decision note text:**

> 0046: Plain fixes to 0045 (2026-12-0X). Replaces: none. Kylor's yes: "<quote>".
>
> 1. A saved pick's slot (staked or tracked) is a stored column, not read from its note's wording.
> 2. A tracked pick never takes the `|staked` key.
> 3. The tracker matches a bet to the sent pick before a $0 one on the same market and side.
> 4. A failure in paper lane T1 can no longer stop the College playbook pass.
> 5. The 9am recap lists tracked picks in time order with a reason each.
> 6. The card and the charter stop quoting the one-unit-a-game cap that decision 0041 removed.
>
> No lane state, stake, weight, threshold or read time changes (decision 0041).

**Telegram line:** none. Nothing here changes what is sent. The LANE CHANGED line already went out at 4:32 pm and is good enough.

## How to re-run

```
cp data.nosync/engine.duckdb <scratch>/r31.duckdb
export UV_PROJECT_ENVIRONMENT=.venv.nosync
uv run python scripts/research31/slot_repro.py <scratch>/r31.duckdb        # R1-R4, in memory except R4's read-only copy
uv run python scripts/research31/t1_live.py <scratch>/r31.duckdb           # T1 on tonight's college slate
uv run python scripts/research31/live_by_lane.py <scratch>/r31.duckdb      # live record by sport and market, CLV after the price
uv run python scripts/research31/move_toward_us_v2.py <scratch>/r31.duckdb # the market-move test, Pinnacle-only, no slot bias
uv run python scripts/research29/fixes.py College                           # and NFL, NBA: research 29's variants, unchanged
```

Tests tried: the market-move test (1 variant, fixed before running); research 29's variants re-run unchanged (NFL 6, NBA 5, College 2).
Nothing tuned, nothing changed live.
