# Handoff: build a college basketball portion of the engine, research first (Dec 14, 2026)

You are a fresh session. Kylor (the owner, Denver, Mountain time) wants a men's college basketball (CBB) part of this betting engine,
built on deep research. His own deep research is `docs/research/context/cbb-research-pack-2026-12-14.md`. Read in this order: `CHARTER.md`,
`PLAYBOOK.md`, `CLAUDE.md`, this file, then `docs/research/40-luck-or-edge.md` (what three weeks of evidence say) and
`docs/decisions/0063-move-test-scorecard-and-red-team-log.md` (the bar any lane must clear), then his research pack and the notes on
it at the end of this file.

## Who you are working for

- Kylor is not a quant. Plain English, short sentences. Define **Pinnacle** (the sharpest bookmaker, the market reference) and
  **closing-line value (CLV)** (the chance of winning by Pinnacle's last line before tip-off, minus the chance the price you took needs)
  the first time you use them. No decision numbers without saying what they mean.
- He wants a point of view with brains, not a list of what's broken. "Most elite" means make the pro call for him. Ask only real money
  questions, in plain yes/no form with an example bet ("Duke -4.5 at -110 for ½ unit ($25)"). Do no-bet-impact work without asking.
- **Units, not dollars**, in anything he reads ("½ unit ($25)"), and every result carries its luck range.
- He bets at **Wagerhouse** (his own account, read-only to the engine) at about -110 a side. That price is the hurdle for everything.

## Where the engine stands (check every line; the repo wins)

| Fact | Source |
|---|---|
| Real money today: only NFL underdog teaser tickets (6-point, legs +1.5 to +2.5 crossing 3 and 7), 1 NFL unit a ticket | decisions 0048, 0055, 0062 |
| Every other lane (NFL, college football, NBA, props) is tracked at $0, not sent | decision 0054 |
| Build freeze on those lanes until about Jan 4; CBB is the one sanctioned new build | decision 0066 |
| Path back to money for any lane: (1) passes the move test, (2) tracked picks beat Pinnacle's close after Wagerhouse's price, (3) Kylor's yes in a decision note | decisions 0054, 0063 |
| No tuning without Kylor's say-so; bug fixes only | decision 0041 |

## What three weeks taught (do not relearn these the hard way)

1. **No model here has beaten Pinnacle on any market.** Every lane's verdict is "luck" (research 40). On the move test (does Pinnacle's
   line move toward our number after we price a game?) every full-game market scores about 0; NBA totals point the wrong way.
   Out-projecting Pinnacle's own number is the hardest possible path. Don't assume CBB is different. Measure it.
2. **The -110 price eats small edges.** Being 0.7% better on the number turned into -1.4% after Wagerhouse's price (research 40). An
   edge has to clear about 2.4% of win chance before it pays anything.
3. **What has worked, or plausibly could, never came from projecting better:** a pricing quirk (Wong teasers around 3 and 7), being
   first on news (quarterback news, research 34; practice reports, research 38), and books slow to react (research 41: Warren Sharp's
   props edge = early on role news + shopping five books + markets with no sharp line). CBB likely has more of these than the NFL:
   360+ teams, thin markets, softer openers, less attention per game. That is the hypothesis to test, not a fact.
4. **Traps we fell into:**
   - Blending our number with the market, then holding any big disagreement as a "CHECK": together they made props impossible to
     issue (decision 0064). Check that any pick rule you write can actually fire.
   - Lanes that can never fire, and lane states that flip-flop (research 32).
   - Counting a factor twice, once in a rating and again by hand (`CLAUDE.md`).
   - Trends that don't carry forward: referee and late-bye records (research 38). Count the looks: about 200 cuts means about 5 "finds"
     by chance (research 40).
   - Judging on win-loss records. A result needs about 10,000 picks to prove a 1% edge; CLV about 100; the move test is faster still.
5. **Over-engineering is the live risk.** 66 decisions and 41 research notes in three weeks. Build only what a test needs. One question
   at a time. A report that adds no winning bet is a cost.

## Locked (do not reopen)

- **Research first.** Write-up: `docs/research/42-college-basketball.md`. Scripts: `scripts/research42/`. No lock is needed for those.
  Anything in `src/`, `ops/`, `config.yaml`, `CHARTER.md` or `PLAYBOOK.md` needs `uv run engine lock take "..."`, a decision note,
  tests, and the same commit updating every doc that quotes the changed rule (`CLAUDE.md`).
- **Kylor's deep research is a source of hypotheses, not truth.** Turn each claim into a test with a stated pass bar, written down
  *before* you run it, and judge it on seasons it never saw and on the move test. Outside picks and touts are a red team only, never an
  input (standing rule; `engine redteam` logs them).
- **The yardstick is Pinnacle's closing line after Wagerhouse's price** (decision 0044's "one scale"). Win-loss is what's being judged,
  not the judge.
- **Tracked at $0 only.** Nothing CBB reaches Telegram as a bet without decision 0063's path and Kylor's yes.
- **New sport key `CBB`.** In this codebase "College" means college football everywhere (config, tables, cards). Never reuse it.
- **No paid data** (`CLAUDE.md`). A KenPom subscription is paid; free public pages and APIs are fine. Check a site's terms before
  scraping it, and don't hammer anyone.
- **Wagerhouse reads stay scheduled, never a constant poll.** CBB has 50-150 games a day: add reads with care and say how many calls a
  day they add.
- **Freeze:** don't change the NFL, college football or NBA lanes, the teasers or the scorecard's existing lines (decision 0066).
- Store UTC, show Mountain. Freeze picks at issue. Every report prints its luck range. Tests never look ahead. `uv run pytest` passes
  before every commit. Commit; don't push unless Kylor asks. End by saying in plain English what each lane can and cannot do now.
- `UV_PROJECT_ENVIRONMENT=.venv.nosync` in every shell (a `.venv` inside iCloud breaks `uv`).

## Verified facts to start from (Dec 14, 9pm MT)

- **Wagerhouse** serves CBB through the read-only `Lines/Get_LeagueLines2` with `sportType BASKETBALL`, `sportSubType NCAA`
  (4 games late tonight). `sportSubType College` returns nothing. The map is `SPORTS` in `src/engine/odds/wagerhouse.py`.
- **Pinnacle** guest API league **493** is "NCAA" basketball (9 matchups tonight). The map is `PINNACLE_LEAGUES` in
  `src/engine/picks/sources.py` (NFL 889, college football 880, NBA 487).
- **ESPN** has a public men's college basketball scoreboard (`basketball/mens-college-basketball` in the same API family as
  `src/engine/odds/espn.py`). Verify it before relying on it.
- Season timing: games through early April; conference play from about early January; the tournament in March. Samples build fast.

## Pieces you can reuse

- Line logging: `src/engine/odds/snapshots.py` (`line_snapshots`), `src/engine/odds/derivatives.py` (halves, team totals).
- Pick plumbing and grading: `src/engine/picks/playbook.py` (`playbook_candidates` logs every priced game; `clv_one_scale`).
- The move test: `src/engine/reports/move_test.py`. It reads `playbook_candidates`, so CBB gets scored for free once candidates are logged.
- The Monday scorecard: `src/engine/reports/scorecard.py` (`LANES`).
- NBA work worth reading for basketball lessons: research 08, 13, 35, 36 (absences are already in the close; player values helped
  totals only; Pinnacle reacts faster than our news relay).

## Suggested order

1. **Start logging now (no bet impact).** Wagerhouse and Pinnacle CBB lines on the scheduled reads, so the data clock starts. Every day
   not logged is lost. Find free historical closing lines and results for past seasons, for testing.
2. **Map where the market is weakest before modeling anything.** Opener-to-close moves by conference size, time of season, spread size,
   and totals versus sides. How often Wagerhouse trails Pinnacle on CBB, by how much, and for how long. What a −110 bet would need.
3. **Test Kylor's research hypotheses** one by one, each pre-registered, walk-forward, with luck ranges and the move test.
4. **Only then a model**, if steps 2-3 point somewhere. Track it at $0 and let the move test judge it.

## Hand back

`docs/research/42-college-basketball.md` containing:
- a one-word verdict per hypothesis (works / no / too early), with numbers and luck ranges;
- one point of view on where a CBB edge could come from at Wagerhouse after the -110 price;
- at most five plain yes/no questions, each with an example bet.

Commit the note and scripts (and any logging code, with its decision note and tests).

## Kylor's research pack: what the previous session already checked (Dec 14, late)

Kylor's "CBB betting research pack" (`docs/research/context/cbb-research-pack-2026-12-14.md`) (about 60 sources, graded A/B/C, with a backlog and tests E1-E5). The previous session
read it in full. Use it as the hypothesis list. Five things to know before you act on it:

1. **Its repo facts are stale.** It read the public GitHub clone at an older commit. Next numbers are **decision 0067** and
   **research 42**, not 0061 and 40. Its "unverified" Wagerhouse sub-type and Pinnacle league are verified above (NCAA, 493). The
   Action Network league key is still unverified.
2. **E1 is done, and it fails, as it did for football and the NBA.** The 23 Prediction Tracker season files download fine from this
   machine. They are saved in `data.nosync/raw/tracker/cbb/`; `scripts/research42/e1_precheck.py` runs the test. Results:
   - 94,110 games; the tracker's `line` misses the final margin by 11.33 points RMS, which confirms the pack's 11.3 spread SD. The opener
     misses by 11.57 against 11.20 for the line on the same 90,768 games.
   - Of 33 systems with 300+ picks 3+ points off the line, **none** clears 52.4% beyond luck and also stays above 50% in each of the last
     three seasons. The best large samples: ESPN BPI 51.5% (50.7-52.3) on 14,744 games, Massey 51.4% on 14,629.
   - KenPom's column (`linepom`) runs only to the 2011-12 season (51.2% on 4,525).
   - The tracker records no publication times, so even these numbers are flattering.
   - **Verdict: public ratings are not a reason for any CBB bet.** Don't build a ratings challenger to find an edge; build one only if
     the market map (step 2) needs a number to measure moves against.
3. **E5 is done and fails.** `scripts/research42/e5_precheck.py` tests the pack's in-sample rule (fade 15+ point favorites at neutral
   sites in November and December). On 2005-2015, seasons the rule never saw, favorites covered **52.5%** (73-66, range 44-61): the
   opposite sign, inside luck. On 2016-2025 they covered 46.2% (85-99, range 39-53), also inside luck. Treat the pack's other grade-C
   situational spots the same way: one quick holdout test each, then drop them.
   - Neutral flags exist from 2004-05 on; openers from 2003-04. The 2002-03 file has neither.
4. **What's left from the pack is untested:**
   - early-season roster turnover (the only grade-A lead: Hickman and Metz);
   - totals level shifts early in the season and at the start of conference play (E4, needs CBBD totals history);
   - venue and home court at neutral sites.
   None of the three has been checked against Wagerhouse's price yet. The pack never asks the question this engine lives on: **is
   Wagerhouse slow or stale on the CBB long tail** (low-major games, early lines, totals)? That is step 2 above, and it comes first.
   - Caveat: Pinnacle's limits on low-major games are small, so its close is a weaker yardstick there. Report results by conference
     tier.
5. **Practical notes:**
   - **CBBD:** the CollegeFootballData key in `.env` (`CFBD_API_KEY`) may work for CBBD, but the pack says both share one free monthly
     allowance (1,000 calls). Check college football's usage before spending it.
   - **cbbdata (Torvik):** needs a key emailed to a person. Ask Kylor only if a test truly needs point-in-time ratings. Never scrape
     barttorvik.com (its robots rules block it).
   - **Reads:** CBB should ride the existing scheduled reads as one more league call per read, not a new polling loop.
   - **Markets:** full-game sides and totals only (the pack's integrity section: first halves are where the 2026 fixing case lived).
