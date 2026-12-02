# Critique: NFL total model (`nfl-total`), Dec 2 2026

Outside review of the game-total and team-total picks the NFL game script makes. Every number below was re-run from the code and the
data in this session (scripts in `scripts/critique-nfl-total/`, database read from a scratch copy). Nothing live was changed.

## 1. Verdict

- **No edge over the market.** On 1,739 games it never saw (2019-2026), its total predicts worse than the close. Where it disagrees, it
  goes 49% (2+ points apart) and 45% (4+ apart). In 2023-2026 its disagreements point the wrong way.
- **Lane: tracked, not sent,** for game totals and team totals. Staking them now is Kylor's choice (decision 0049). The evidence doesn't
  support it, and the closing-line review line won't catch it (finding 2).
- **How sure:** the "no edge" call is firm: four ways of testing agree, and research 28 found the same on its own data. "Worse than
  nothing" rests on one era (2023-26) at about 2 standard errors, so treat that part as likely, not proven.

## 2. Findings, worst first

### Finding 1: the live blend weight (0.35) has no support. The tested weight is 0 (method)

- **What:** `config.yaml:246` gives the script's game total a fixed 0.35 weight against Pinnacle, and team totals 0.4. The walk-forward
  in the model's own code (`src/engine/models/script.py:392`) fits that weight on earlier seasons only. It comes out **0 in 6 of 8
  seasons** (0.21 in 2022, 0.06 in 2023), and 0 for team totals in 5 of 8 (the highest is 0.06).
- **Evidence (held out, 2019-2026, `01_walk_forward.py`, `02_breakdown.py`):**
  - Squared error of the total: close 174.8, our own number 184.5. Blending at the fitted weights gives 174.9, which adds nothing.
  - Betting the close at −110 wherever our own total disagrees:

    | Gap between our total and the close | Record | Win rate (luck range) | Units at 1u |
    |---|---|---|---|
    | 2+ points | 399-414 | 49.1% (±3.4%) | −51 |
    | 3+ points | 229-242 | 48.6% (±4.5%) | −34 |
    | 4+ points | 115-140 | 45.1% (±6.1%) | −35 |

  - **By era.** In 2019-22, the slope of (actual − close) on (our total − close) is −0.03 ± 0.16: no information. In 2023-26 it is
    −0.37 ± 0.17: when we said higher, games came in lower.
  - Shrinkage doesn't explain that away. Our number is less extreme than the market; after removing that part, what's left of the
    disagreement still points the wrong way: −0.39 ± 0.18 (`14_shrinkage.py`).
  - No single input correlates with the market's miss: every one of the 12 is within ±0.045 (`13_feature_check.py`). The script is a
    blurrier copy of what the market already knows.
- **The live rule on history** (`10_live_rule_sim.py`, declared before running): blend 0.35, bet at the close at −110 when the edge is
  3% or more, CHECK hold above 4 points.
  - It finds **69-80** (46.3%, ±8.0%), −8.6 units at B size over 8 seasons.
  - 2023-26 alone: 22-34. Its unders went 3-14.
  - Almost every one of those picks (144 of 151) was a CHECK hold. Without a Wagerhouse line or price that differs from Pinnacle, the
    model alone almost never clears 3% under the 4-point CHECK line.
- **What it costs:** live picks come from a narrow window. All three staked game totals had our number 3.0 to 3.9 points from Pinnacle,
  just under CHECK, plus a slightly softer Wagerhouse line. In history that window is a coin flip (gaps 2-4 points, 2023-26: 139-139). At
  −110 a coin flip loses about 4.5% a bet: about −0.02 units per B pick. Small per pick, but it is all downside.

### Finding 2: closing-line value flatters this model, so the review line is the wrong alarm (method)

- **What:** decision 0049's kill rule for NFL sides and totals is the review line: 25 staked picks with closing-line value below −1.5%.
  For this model, the line moves toward our number, but the final score doesn't.
- **Evidence (`15_open_to_close.py`, 548 games, 2023-2025, ESPN BET openers and closes cached in `data.nosync/raw/espn`, held-out own
  totals):**
  - Our total's gap to the opener predicts where the line goes: slope of (close − open) on (our total − open) is **+0.21 ± 0.03**.
  - Betting the opener our way at the live blend:

    | Bet when 0.35 × (our total − opener) is at least | Bets | Closing-line value | Record at the opener |
    |---|---|---|---|
    | 1 point | 130 | +0.79 ± 0.31 points | 65-65 |
    | 1.5 points | 48 | +1.40 ± 0.49 points | 23-25 |
    | 2 points | 16 | — | 4-12 |

  - Against the score, nothing: (actual − open) on (our total − open) is −0.24 ± 0.22. (actual − close) on (our total − close) is
    −0.44 ± 0.21.
- **What it means:** the market moves during the week toward what a stats model says, then overshoots, or misses news our model doesn't
  have. Our picks will tend to show positive closing-line value even if they lose. The live +3.0% CLV on 8 NFL picks is what this predicts,
  so it is not evidence of an edge.
- **What it costs:** the −1.5% CLV review line is unlikely ever to fire for NFL totals, whatever the money does. Only the 10-unit stop
  would catch a losing lane.

### Finding 3: the over lean in the live picks is the model, not information (method)

- **What:**
  - Live candidates since Nov 26: our game total is above Pinnacle's on 19 of 25 games, by +2.1 points on average
    (`09_candidates_all.py`).
  - Team totals: 7 of 13 above, +1.4 on average.
  - The last staked game totals were unders (Nov 23-25), but the recent tracked total pick (Texans-Steelers Over 40) and most candidates
    lean over.
  - (An earlier "20 of 20" count in my own notes came from filtering to the over side only. It is wrong and not used here.)
- **Why:** our number pulls toward the league average.
  - Held out, the slope of (our total − close) on the close is −0.16 (2019-26). Below a 39.5 total we sit +1.8 above the close, but games
    land only +0.1 above it (`07_bias_by_level.py`).
  - This season's NFL totals are very low (36-43 is common), so the pull shows up as overs.
  - The 2026 in-sample fit is also +1.2 points above the close on average.
- **Is it the market?** Partly real: 2024-26 games scored 1.2 to 2.2 points over the close (research 28 found the same). But the model
  doesn't know that. Its over lean comes from the shrinkage, and in low-total games, where the lean is biggest, the over drift is smallest.
- **Cost:** not separately measurable live (15 graded candidates). In history, the lean adds nothing beyond finding 1.

### Finding 4: team totals are the same model, slightly worse, at worse prices (method)

- **Held out** (`12_team_totals.py`, team points against the market's implied team points):
  - 2019-22: slope +0.00 ± 0.10.
  - **2023-26: −0.41 ± 0.11.** This matches research 28's −0.35 ± 0.11.
  - 2023-26 at 2+ points apart: 236-276 (46.1%).
  - The live rule (blend 0.4, 9-point spread, 3% edge) at the implied line, 2023-26: 79-92 without CHECK, 39-43 with it.
- **Prices:** Wagerhouse team totals are often −115 to −125. A coin flip at those prices loses 7-10% a bet.
- **Live:** 4 staked team totals before decision 0044 went 3-1, all with positive CLV chance. That's far too few to mean anything.
- **Different?** No, it's the same script split per team. Team totals should stay tracked, not sent.

### Finding 5: wind: still a small real effect, but the live code applies only about a third of it (method)

- **Since 2024, against the close** (`11_wind.py`, `16_wind_holdout.py`, 503 outdoor games with day-before forecasts):
  - Forecast wind above 6 mph lowers the total beyond the close by −0.34 ± 0.17 points per mph (2024-26 pooled).
  - Fit on 2024-25 and judged on 2026 (declared before running): slope −0.19 a mph. 2026 squared error drops 170.7 → 168.5. Unders 17-12
    when the adjustment is 1+ point.
  - Forecasts of 15+ mph went 15-16: the very windy games are priced.
  - The wind effect on actual results has faded: −0.63/mph in 2010-18, −0.33 in 2019-23, −0.17 ± 0.18 in 2024-26.
- **The live code:**
  - `script.py:330-337` fits the slope (−0.273) against our *own* total's errors, not the market.
  - `playbook.py:919-920` adds it to our own total, which is then blended at 0.35. So only about −0.10 points a mph reaches the number:
    roughly half of the market-relative effect measured above.
- **The standalone wind model** (`wind_totals.py`, slope fitted on reanalysis wind before 2024) predicts worse than the close on 2024-26
  forecasts (squared error 170.0 vs 167.7). That's because its older, steeper slope overshoots. Its 1.5-point under record of 88-63 is
  one of three thresholds tried.
- **Answer to "does wind still add anything since 2024?":** a little, against the close, at about 2 standard errors. That isn't enough to
  carry a lane, and it's not what the live code applies.
- **Housekeeping:** live forecasts are read only for open-air stadiums (`18_wind_domes.py`). Domes and retractable roofs get none.
  Correct.

### Finding 6: smaller code issues

- **A pick can move or skip because of the open line.** `playbook.py:1561-1575` (`moved_against`) measures Pinnacle's move from the first
  stored snapshot of the game, not from when we first priced the pick, though its note says "since we first priced it". For totals,
  first priced is often the opener anyway, so the cost is small. **Bug** (the text says something the code doesn't do).
- **One case where QB news can count twice in a total.** Say Pinnacle has moved the *spread* for a starter-out but not the *total*. Then
  `qb_out` (`playbook.py`, keyed on the spread entry) switches the backup flag on, which lowers our own total. At the same time
  `apply_news` adds the engine's unpriced *total* entry (`nfl_qb.auto_entries`, decision 0051). The absence counts twice: about 0.35 ×
  0.88 × the QB's spread value, roughly 1 point for a 3-point quarterback. Rare. **Bug.**
- **Backtest look-ahead (none that matters).** Form is built from earlier games only (`script.py:170-195`). The market is the nflverse
  close. The quarterback values use earlier games only. Actual weather is out of the fitted model (decision 0036). Two tiny leaks:
  - the league average used to adjust a game's numbers for the opponent includes other games of the same week;
  - the NFL totals landing table includes every season's outcomes (shape only). That table is used in my simulations; live, it only
    holds the past.

  Neither can explain the result.

## 3. What holds up (checked, no need to re-check)

- **Pick math.** I re-derived three picks by hand from raw lines to message:
  - Lions-Bears Under 55.5: our total 55.13 + 0.35 × (51.19 − 55.13) = 53.75. Our number is 3.94 from Pinnacle's, under the 4-point
    CHECK line. Lost at 74. CLV −1.
  - Chiefs-Bills Under 48: 47.5 − 1.33 = 46.17. Won. CLV +2.
  - Texans-Steelers Over 40, tracked $0 under decision 0044's state: 40.41 + 0.35 × 2.56 = 41.31.
  - Edge = win chance without pushes − 52.38%. Stake B = ½ unit. Profits at the price.
- **Vig removal** (`odds/math.py:29`, proportional) and the Pinnacle price lean (`_fair_line`) are correct. The market totals I checked
  match the stored Pinnacle lines (`06_market_check.py`).
- **The landing table** pins win chance at 50% at our fair number, so it adds no over or under lean of its own (`pricing.py:62-78`).
- **Team-total closing grades** are right. Colts over 17.5 at −115 with the close at 16.5 shows *positive* CLV chance because
  Pinnacle's 16.5 was −158 on the over (a fair number near 18.7). `clv_points` ignores price, so the two columns can disagree in sign
  on purpose.
- **Live candidate numbers match the code.** I rebuilt the current slate on the copy (`08_live_reproduce.py`) and got the same own and
  market totals as the stored candidates.

## 4. Proposals

| # | Proposal | Kind | Test | Result |
|---|---|---|---|---|
| 1 | NFL game totals back to tracked, not sent (news picks still sent), or the total blend weight set to its walk-forward value (0, which amounts to the same thing) | tuning / lane state (Kylor only) | walk-forward weight by season; live rule on held-out seasons | run: weight 0 in 6 of 8 seasons; live rule 69-80 |
| 2 | Add a results check beside CLV for this lane: the slope of (actual − line taken) on (our number − line taken) over the graded tracked and staked picks, printed on the Monday scorecard; review when it's below 0 at 50 picks | method (Kylor) | `15_open_to_close.py` on each new week | run on history: CLV +0.79 while results flat |
| 3 | If totals stay staked: no CHECK clears on NFL totals (the 4+ point bucket is the worst in history) | tuning | held-out 4+ gap record | run: 115-140 (45.1%) |
| 4 | Wind measured against the market: drop the own-total wind term and apply a market-relative forecast slope (fit 2024-25: −0.19 a mph above 6) to our final number | tuning | fit on earlier seasons, judge on the next (2027) | run on 2026: error 170.7 → 168.5, unders 17-12; suggestive only |
| 5 | `moved_against`: measure from the pick's first-priced time, or reword the note | bug fix | unit test with a line that moved before first pricing | not run |
| 6 | Turn the backup flag off for the total when an unpriced engine total entry is applied | bug fix | unit test: spread priced, total not | not run |

## 5. Where I agree or disagree with earlier research and decisions

- **Research 28 (weight −0.35 ± 0.11, 2023-26).** Agree. I get −0.41 ± 0.11 for team points and −0.37 ± 0.17 for game totals on my own
  run, and I find the cause isn't one bad input.
- **Research 15, 17, 24 ("weight about 0").** Agree for 2019-22. It is worse than 0 since.
- **Research 17 keeping the schedule adjustment "because it kept the totals weight above 0 in 2024-26".** Disagree: on the current code
  that weight is 0 in 2024, 2025 and 2026.
- **Research 33's "NFL opening lines aren't in free history".** Disagree: ESPN BET NFL openers for 2023 on are cached and used by
  `models/openers.py`. They give finding 2's test.
- **Decision 0036's forecast-wind term.** Agree it should be forecast-only. Disagree with fitting it to our own total's errors and then
  shrinking it by the blend: the result is about half the wind effect that still beats the close.
- **Research 34b (QB totals 1.35 + 0.329 × gap).** Not re-derived. Its own text says it beats one flat size by only 0.09 ± 0.06. Fine as
  news sizing; see the double count in finding 6.
- **Decision 0049.** It says plainly that it's Kylor's call, not a finding, and that's accurate. My addition: its review line uses CLV,
  which this model can pass while losing (finding 2).

## 6. Seen in passing (other models)

- NFL spread: the same script and the same CLV trap probably apply (the spread weight was 0 in 2023-26 on my run). Worth running
  `15_open_to_close.py` on spreads.
- NFL props: the status page shows paper unders +6.8 units and overs −5.8. Same over-shrink question as finding 3.
- College total: the same 0.35-style fixed blend. Worth checking whether its walk-forward weight is also 0.

## 7. Method

- **Database:** scratch copy of `data.nosync/engine.duckdb` taken Dec 2 14:43 MT, opened read-only.
- **Weather:** the Open-Meteo cache was copied to scratch, so no repo writes.
- **Data:**
  - nflverse play-by-play and games 2015-2026 (2026 through week 12);
  - ESPN BET openers and closes 2023-2025;
  - live picks, grades and candidates from Nov 23 to Dec 2.
- **Scripts** (`scripts/critique-nfl-total/`, run with `UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python <script> <scratch dir or db copy>`):

  | Scripts | What they do |
  |---|---|
  | 01 | walk-forward re-run, saves rows |
  | 02, 07, 14 | breakdowns: by season and side, by total level, shrinkage |
  | 03, 04, 09 | live picks and candidates |
  | 05, 08 | live bias and slate rebuild |
  | 06 | market check |
  | 10 | live rule on history |
  | 11, 16 | wind |
  | 12 | team totals |
  | 13 | input sanity |
  | 15 | opener to close |
  | 17 | team-total closing grade check |
  | 18 | wind stadiums |

- **Variants:**
  - Declared before looking: 4. The live game-total rule, the live team-total rule, the opener test (at 3 thresholds) and wind fit
    2024-25 judged on 2026.
  - Descriptive cuts: about 25 (gap thresholds 2/3/4/6 × eras × sides; wind slopes by era; levels).
  - With that many cuts, one or two will look good or bad by luck. The conclusions above rest on the slopes and the pooled records, not
    on any single cut.
