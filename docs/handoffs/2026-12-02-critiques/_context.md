# Critique reviewer, stage 1: what I understood (Dec 2, 2026)

Read: CHARTER, PLAYBOOK, CLAUDE, README, STATUS, TRACKER, the Dec 2 cards, `src/engine` (the pick path in full, the models'
inputs and fits, grading), `config.yaml`, decisions 0040-0053 in full, research 28-36 (33-36 in full, 28-32 by their summaries),
the critique brief, and `git log -60`. Numbers come from a read-only copy of the database taken 16:11 MT
(`scripts/critique-review/lane_record.py`). Those numbers match `TRACKER.md` exactly. Re-checked on a fresh copy at 16:19 MT:
unchanged, and the `file:line` claims in section 4 item 1 and 5 re-read against the code.

## 1. What the engine is for, and how a pick is made

Kylor wants a model-driven bet, early enough that he holds the good number, on Telegram with a stake and a "don't bet past" number.
For every game, code builds its own team points from a ridge "game script" fitted on earlier games only. NFL uses play-by-play
EPA, success, drives, pass rate over expected, home and per-QB `qb_pts`. College uses PPA, success and tempo. NBA uses pace and
points per possession. The market is not a model input: `own` is market-free (`script.py:319`, `college_script.py:30`,
`nba_script.py:23`). `playbook.candidates` (`picks/playbook.py:160`) pulls `own` toward the market at fixed weights: side 0.25,
total 0.35, team total 0.4, props 0.15 for NFL and 0.25 for NBA. "The market" is Pinnacle's no-vig line moved by its price lean,
or Wagerhouse's line when Pinnacle hasn't posted (`pin_fair`, `_game_dict`). Unpriced sourced news is then added at full size
(`apply_news`). Edge = our win chance at Wagerhouse's line and price minus what the price needs. A pick needs 3% on full-game
markets and 4% on props. It is held as CHECK when `own` plus news is far from the market (NFL 3/4/4, NBA 4/6/5, college 6/7/6
points; props 15 points of chance). It is dropped when Pinnacle has moved 1+ point against it. Grade A only if the principle
passed a test, B otherwise, C is shown only. Stake: A is 1 unit, B is half a unit, with no caps and a 10-unit stop per sport.
Each game has one staked slot and one tracked slot. Every pick is frozen, graded on its result, and graded on closing-line value
after the price (`clv_after_price`). Tracked lanes are issued and graded at $0 and named in the 9am recap.

## 2. The eight models under critique

Record = sent picks graded since Nov 23 (W-L, units). CLV = closing-line value after the price, ± two standard errors. Overall,
every staked pick: 33-37, −3.26 units, luck ±8.28 units. Pooled playbook CLV was −1.2% (±0.9) on 58 by Dec 1 (research 33).

| Model | Today | Code path | Live record and CLV | Latest research verdict |
|---|---|---|---|---|
| NFL spread | **Staked** since Dec 2 (Kylor's choice) | `models/script.py`, `nfl_qb.py` (`qb_pts`, auto news), `_live_nfl`, `apply_news`, `_news_cap`, `qb_out` | Sent sides 0-1 plus Jaguars +3 open; CLV +4.2% on 1. One tracked pick (Jaguars +3.5), open. Too few to read | Weight vs close ≈ 0 or below in every 2023-26 variant (research 28: −0.35 ± 0.11; 29: −0.11 ± 0.09 with usual QBs; 34: ≈ 0 with per-QB points). The room is being first on QB news (research 34). NFL news picks have never fired |
| NFL total | **Staked** (team totals tracked except news picks) | `script.py` totals plus `FORECAST_WIND` (−0.273 per mph above 6, forecast only), `nfl_qb.total_points`, `candidates` | Totals 2-1, +0.41 units, CLV +0.0% on 3 (±4.2). Team totals (sent before Nov 30) 3-1, +0.91, +2.6% on 4 (±1.5), mostly from the price, not the handicap (research 29). One tracked Over 40, open | Same script verdict. Wind passed but weaker since 2024 |
| NFL props | **Staked**, but **silent since Nov 23** (every 4%+ prop disagrees with Pinnacle by 15+ points, so CHECK holds it) | `models/props.py` (500-neighbour distribution), `prop_candidates`, `grade_props`, blend 0.15 | 2-2, +0.04 units, CLV −2.1% on 2. Tracked 5%+ disagreements 149-136, +1.0 units (unders +6.8, overs −5.8) | Research 25: best weight 0.00 on true first reads. Research 33: blend minus Pinnacle log loss +0.0017 (±0.0020) on 1,032, so no better than Pinnacle. Same shape of evidence that stopped NBA props |
| College spread | **Staked** (Kylor's choice); openers tracked | `college_script.py`, `college_qb.py` (descriptive), `_live_college` | 7-8, −0.82 units, CLV +0.5% on 15 (±1.8); 5 open | Lost walk-forward (research 16, 23). The only positive weight in any sport: +0.07 ± 0.03 (research 28), about break-even after the price. Review at 60 graded |
| College total | **Staked** (Kylor's choice) | Same model, totals path; `college_wind.py` failed, off | 3-2, +0.36 units, CLV −2.9% on 5 (±2.4) | Research 29 replay 81-61 (57.0%), luck ±8.2%: inside luck. Wind adds nothing (research 20) |
| NBA spread | Tracked | `models/nba_script.py`, `_live_nba`; absences not an input | Sent before Nov 30: 1-1, −2.4% on 2. Tracked: nothing graded | Research 36: side weight about −0.07 to −0.105 (±0.09) on unseen seasons, even given who sat; the market prices absences within minutes (research 35) |
| NBA total | Tracked | Same model, totals and team totals | Totals sent 0-1 (−5.4% on 1). Team totals sent 3-7, −2.20 units, −3.4% on 9 (±2.6), 0 of 14 NBA picks beat the close (research 28). Tracked 2-0 so far | About 2 points a team high this season (research 29). Research 36: total weight ≈ −0.02 (±0.09); over lean 69% falls to 64% with who's-out values and 57% only with the level fix as well |
| NBA props | Tracked since Dec 2 | `models/nba_props.py` (minutes × per-minute, teammates out, blowout, back-to-back), calibrated on outcomes, blend 0.25; `news_props.py` separate | 2-2, +0.24 units, CLV −2.8% on 4 (±0.4); tracked 1-0 | Decision 0052: best blend weight about 0.05 on 2,796 graded props; 0.25 predicts worse than Pinnacle alone; 959 disagreements 485-474, −36.8 units |

Money state confirmed in `config.yaml:274-281` and STATUS. **Staked:** NFL spreads, totals and props; college spreads and
totals; NFL underdog-leg teasers; news picks in NFL and college team totals. **Tracked, not sent:** NFL and college team totals,
every NBA lane, the paper lanes (L1, F1, D1b, T1), college openers and NBA news props.

## 3. Your two-week list against the repo (the repo wins)

Everything checks out, with these corrections:
- **Decisions 0045-0047 were not all fixes.** Decision 0047 also added drift guard rule 7: a lane's state holds until its review
  date unless Kylor asks for a decision note naming the rule. It also split teaser legs into underdog and favorite at $0. That
  rule binds every stage 2 money proposal.
- **Decision 0044 did more than track lanes.** It added NFL news picks, the agent's Pass vetoing its own news, daily check 11 and
  one-scale CLV, and it wrote the path-back table (NFL Jan 5, college team totals about Jan 12, NBA Jan 15).
- **The 6-hour window is per change, not per first report.** That was decision 0050's rule. Decision 0051 replaced it: each change
  in the chance a QB sits has its own entry and its own 6 hours, and any Pinnacle move at all zeroes an engine entry.
- **The 1.55 points is ESPN BET's opener to close**, not Pinnacle's: room in retail lines, not proof we can take it (research 34
  says so itself).
- **Research 36's over lean** falls to 57% only with the level fix added. With who's-out inputs alone it falls to 64%.
- **NFL props are staked in name only.** They have sent nothing since Nov 23 (4 sent in total).
- **The critique brief misattributes one number.** It credits "about 0.05 for NBA props" to research 35. The number is from
  decision 0052.
- Small fixes confirmed: aefe507 (page reloads every 15 minutes), 8f079b0 ("tracked, not sent"). Every decision from 0049 to 0053
  is in git and live in config.

## 4. Open questions and things that looked wrong

1. **The QB news timeline may count phantom news, which would affect the staked NFL spreads and totals.** On today's card, Caleb
   Williams' "Active to Questionable" (Nov 26, −2 for Chicago) is marked priced, "the model counts the starter out instead". His
   "Questionable to Active" (+2 for Chicago, total +1.5) counts as unpriced. Neither claim matches the code. `_live_nfl` only
   feeds the model auto entries of 2.5+ points (`picks/playbook.py:889`), so the −2 was never counted. The +2 is therefore a net
   2-point push toward Chicago with no real news behind it. It is what gives "Bears −3" its 6.2% edge (16:00 card; it moves hourly), blocked only by the
   moved-against rule (our number −4.3, Bears' own −0.2). The same mismatch can happen whenever a downgrade is under 2.5 points or
   Pinnacle only partly moved. `qb_out` then returns False, because `slate.unpriced_part` still shows points left, while
   `apply_news` zeroes the entry. Needs a stage 2 check: is it a bug (code ≠ decisions 0050 and 0051)?
2. **Pinnacle's closing price is ignored in the closing-line value for sides and totals** (`grade` reads only `home_spread`/`total`,
   `clv.py` prices it on the landing table, pushes count half). The market reference at issue does use Pinnacle's price lean
   (decision 0036). Team totals and props do use the price. So a side bet into a −125 close is credited as if the close were −110.
   Each critique's CLV numbers inherit this.
3. **Props only get closing-line value when the closing line equals ours** (`prop_close`). Props whose line moved, often the ones
   that moved against us, drop out of the CLV sample.
4. **The "Pinnacle moved against" veto compares Pinnacle's first stored read with its latest one** (`moved_against`), not "since we
   first priced it" as its docstring and note say.
5. **The team-total market falls back to Wagerhouse's own line** when Pinnacle has no team total (`picks/playbook.py:194`). The edge is then model-only against the book. 7 of 18 college team totals had no Pinnacle close.
6. **Stale text.**
   - The `config.yaml` parity note for the NFL game script, and STATUS's parity table, still say "tracked, not sent; news picks
     staked (decision 0044)". Decision 0049 superseded that.
   - The NBA player-value note still says "star sizes not measured". Decision 0053 replaced it.
   - A config comment still says "QB-out sizes are measured (research 14)". Decision 0050 replaced that.
   - STATUS prints the NFL and NBA prop limits as "at most 0 a game and 0 a week", where 0 means no cap.
7. **Tests.** Decisions 0051 and 0053 have no tests of their own (0051 is folded into `test_decision_0050.py`; 0053 has none).
   Nothing pins the auto-entry versus `qb_out` interplay in item 1.
8. **Asymmetry to settle in stage 2.** NBA props were stopped on "weight about 0.05". NFL props have weight 0.00 on first reads
   (research 25) and blend no better than Pinnacle (research 33), yet stay staked. In practice they are silent.
9. **Possible look-ahead to check in the critiques.**
   - The props model's history uses implied points from the closing spread and total; live uses the current line.
   - Research 35 and 36 infer NBA absences with a mild "still on the team" look-ahead.
   - The QB value and college QB fits use season-wide ratings (descriptive, as they say).
10. The eight findings files (and two critique script folders) are already in `docs/handoffs/2026-12-02-critiques/`. I have not
    opened them; that is stage 2.

## 5. How I will review the critiques in stage 2

1. Read every findings file in full, then its scripts. Re-run the biggest claim in each and rebuild its key number on a fresh
   read-only copy of the database.
2. For each test, check:
   - look-ahead: closing lines used as inputs, actual weather, box-score absences, season-wide fits;
   - how many variants were tried, against what was declared first;
   - the luck range and sample size;
   - closing-line value kept apart from results;
   - which CLV scale was used, given items 2 and 3 above.
3. Check every bug claim at `file:line` against the method and the decision text: code ≠ method, or a misreading?
4. Check method claims against the charter. A price gap alone, line movement alone, splits or one analyst's picks are dropped as
   reasons.
5. Grade each finding **confirmed**, **plausible but unproven** or **wrong**, with one line of why.
6. Look across the eight for shared code first: the blend, `edge_of` and the landings, the CHECK distances, `moved_against`,
   CLV grading, `apply_news` with `qb_out`, and the team-total fallback. One fix there pays several times.
7. Settle disagreements, between critiques or with research 28-36, with my own numbers.
8. Label each proposal a bug fix, tuning or a money switch. Money switches also have to name drift guard rule 7 and the path-back
   date they would jump. Each comes with the test that proves it and the decision note it needs.
9. Write the Kylor summary in units, with an example bet for every money question.
