# Critique: NBA spread model (`nba-spread`), Dec 2, 2026

Outside review of the NBA game script as a spread model (`models/nba_script.py`, `playbook._live_nba`, the shared pick path). Nothing live
was changed. Scripts are in `scripts/critique-nba-spread/`.

## 1. Verdict

- **No edge over the market.** On 2,752 games it never saw (2024-25 to now), the script's disagreement with the closing spread points the
  wrong way: weight −0.12 ± 0.06, and 48.2% against the spread where it disagrees by 1+ point. Five other versions I declared (market
  ratings, results ratings, rest and travel, known absences, all together) also come out at zero.
- **Keep the lane tracked, not sent.** Nothing here is worth real money, and I would not set a path back on the script.
- **How sure: high** that the script has no edge on spreads. The weights sit at or below zero in every season. Moderate on the smaller
  claims (rest and absences): their signals are too small to bet even if they are real.

## 2. Findings, worst first

### F1. The script can never make an NBA side pick by itself: every side pick is a price gap or a news number (method)

- **What's wrong:** at the 0.25 blend, a side needs the script about **6.8 points** away from the market to reach the 3% minimum edge
  when Wagerhouse matches Pinnacle. CHECK holds anything over **4 points** (NBA side distance, `playbook.py:97-98`). The window between
  "clears" and "held" is empty.
- **Evidence:** I replayed the live side rule on 2024-25 to now at the close, using the engine's own NBA landing table and `edge_of`
  (`live_rule.py`). 334 candidates cleared 3%. **All 334 were over 4 points and held by CHECK; 0 were stakeable.**
- **Live, it went the same way.** Both NBA side picks came from somewhere other than the script:
  - **Oklahoma City −13, Nov 28 (L).** The script said Milwaukee: its own margin was 9.4, against 13 in the market. A typed news entry
    (−4 on Milwaukee, sized "at the 4-point cap; the NBA size is not measured", `adjustments.yaml` at `1fb20af`) moved our number 2.5
    points the other way. The price part was −2.4%.
  - **Miami +1, Nov 29 (W).** 3.0% of its 3.7% edge was the price: Wagerhouse had Cleveland −1 and Pinnacle +1. But DraftKings had moved
    from Cleveland +1.5 to −1.5 between 17:02 and 17:32 UTC, and Pinnacle followed to −1 by the close. Pinnacle was the slow book here,
    so the "price edge" was a stale reference. The win was luck. Closing-line value: 0.
- **What it costs:** nothing in units now, because the lane is tracked. But the tracked side record **does not measure the script at all.**
  It measures Wagerhouse against Pinnacle, plus the agent's news sizes. Any review that reads it as the script's record is reading the
  wrong thing (see section 5).

### F2. The script's disagreement with the close is anti-informative on spreads (method)

- **Evidence** (`variants.py`, `pooled.py`). The weight w in (result − close) = w × (ours − close), fitted on unseen seasons:

| Season tested | Weight on ours | Against the spread at 1+ / 2+ / 3+ points of disagreement (at −110) |
|---|---|---|
| 2024-25 | −0.12 ± 0.09 | 501-534 / 404-441 / 313-336 |
| 2025-26 | −0.08 ± 0.09 | 503-523 / 392-419 / 313-315 |
| 2026-27 to date | −0.42 ± 0.25 | 79-105 / 62-78 / 42-51 |
| **Pooled** | **−0.115 ± 0.059** | **1,083-1,162 (48.2%, luck ±2.1%), −177.5 units** at 1+ |

- **Why it happens:** the script sees box-score form, not who is playing tonight. When it disagrees with the close, the usual reason is an
  absence or a rest night the close already has. A small negative weight then fits the reading that the close slightly *under*-moves for
  those, which matches research 13's +0.10 slope.
- **What it costs:** the live blend gives the script +0.25 when its honest weight is about −0.1, so every script-driven side would lean
  the wrong way, about −7% a bet at −110 (48.8% at 3+). Because of F1, no script-driven side is ever issued, so the real cost today is 0.
  **Fading the script is not an edge either:** 1,162-1,083 is 51.8%, under the 52.4% break-even.

### F3. The "about 2 points a team high" level is not a code bug; it comes from how the model is built, and it barely touches spreads (method)

- **The code does what the docstring says.** Inputs come only from earlier games (`nba_script.py:84` runs before the game is added at
  `:92-98`). Back-to-back uses the previous game day, and the ridge's means and spreads come from training rows only.
- **Where the level comes from** (`level.py`, `level2.py`, fitted on 2023-24 to 2025-26, scored on 2026-27):
  - The model has no season-level term. Its intercept is the training average, 114.0 points a team. This season averages 112.3, and the
    market implies 112.8.
  - At this season's average inputs the model predicts **114.9**, up 0.9, while real scoring fell 1.7. The possession terms together are
    worth **+1.64 points per estimated possession** (`o_poss` +0.66, `opp_d_poss` +1.14, … per unit). The arithmetic (points =
    possessions × points per possession) says about 1.02. Estimated possessions are up 1.2 this season (they leave out offensive
    rebounds, `nba_script.py:31`), and points per possession are down 0.015, so the model reads "faster" as "more points".
  - It isn't steady. Script minus market by season: −1.49, +0.61, +2.08. This is ordinary drift in a model with no league-level input,
    not a typo.
- **On spreads it cancels:** the level is the same for both teams, so it mostly drops out of the margin. The mean disagreement with the
  close on sides is +0.36 points to the home team. It is what makes every NBA total and team-total pick an over (14 of 14 live), which
  belongs to the NBA total critique.

### F4. Box scores refresh only as a side effect of NBA props grading (latent bug)

- `_live_nba` reads `nba_data.load()` (`playbook.py:783`) but never downloads anything. New games arrive only through
  `nba_props.grade` (`nba_props.py:497`), and only while ungraded NBA prop rows exist.
- Today that holds: the Dec 1 games were on disk by 23:44. If NBA prop logging stops, though, the script's form stops updating without a
  word and the back-to-back flag goes wrong: a team that played yesterday reads as rested.
- Cost: none now. It is a fragile dependency rather than a wrong result.

### F5. A few small signals are real or nearly real but too small to bet (method)

- **Known absences** (regulars who also missed the team's previous game, so known before tip without this game's box score):
  - Pooled weight +1.08 ± 0.56, but not steady by season: +0.06 ± 0.09, +0.30 ± 0.10, −0.04 ± 0.21 points per 10 minutes.
  - The signal's spread is only 0.45 points. It reached 1 point in 108 games in 2.3 seasons (57-51), and 2 points in 9.
- **Rest and travel:** pooled weight +0.35 ± 0.32. It agrees with research 14 §2d that the close prices it.
- Neither can reach the ~0.6-point edge that −110 needs, let alone Wagerhouse's margin.

## 3. What holds up (checked, no need to re-check)

- **No look-ahead in the script's backtest:** pre-game form is taken before the game is added, the prior season enters at 5 games' weight
  (`PRIOR_GAMES`), and the blend weight is fitted one season back with an inner model (`nba_script.walk_forward`).
- **Research 16's and 36's spread weights reproduce.** Mine: −0.08 (2025-26) and −0.42 (2026-27). Research 36: −0.105 ± 0.086 pooled
  over those two seasons.
- **Bet math on the two live sides:**
  - Miami +1: our home line +0.79 = −0.47 + 0.25 × (−1.74 + 0.47), win chance about 56% at a 13.7-point margin spread with pushes
    removed, needs 52.4%, edge 3.7%, price part 3.0%. All of it matches the pick row.
  - Oklahoma City: our line 14.61 = blend 12.1 + 2.5 of news, which matches `apply_news` with the unpriced part.
- **Stakes:** B = half a unit; tracked rows $0 with `slot = tracked` since Dec 1.
- **Vig removal and the price lean:** the market number is Pinnacle's line moved by its price lean (`_fair_line`). Pinnacle −106/−106 at
  13 gives 13.0, as stored.
- **History data:** 4,277 ESPN games, 2023-24 to Dec 1. The closing books are Betfair (2023-24), ESPN BET (2024-25), DraftKings (most of
  2025-26 and all of 2026-27). These are softer than Pinnacle, so a model that loses to them would lose to Pinnacle too.

## 4. Proposals

1. **Keep NBA spreads tracked; no path back for the script on spreads (decision).** No test I can write would pass it: the weight is
   below zero in all three unseen seasons.
2. **Report tracked NBA side picks by source: price, news or handicap (bug fix to reporting, no tuning).**
   - The edge split already exists (`edge_split`, `price_edge`, `news_edge`).
   - Make the scorecard line for NBA sides count handicap-led picks separately. By F1 that count will be zero, which is the honest
     reading.
   - Test: replay the 2 live sides; both come out as price or news. Not built.
3. **Make the NBA box-score download an explicit step of the NBA playbook pass, not a side effect of props grading (bug fix, latent).**
   - Test: a unit test where props have nothing ungraded and the script still sees yesterday's game. Not built.
4. **If NBA totals stay tracked, give the script a season-level term (tuning; Kylor's call).**
   - It doesn't change spreads, and research 29 found nothing left on totals once the level is corrected.
   - It would only stop the tracked record from being all overs. Low value; listed so it isn't rediscovered.
5. **Not proposed:**
   - Market ratings: 2026-27 looked good (35-24 at 2+), but 2024-25 and 2025-26 were negative. One cell of about 18 at the edge of luck.
   - "All together" (G): 2025-26 weight +1.19 ± 0.46, 29-15 at 2+; but 2026-27 −0.70 and 2024-25 +0.22 ± 0.39.
   - Betting the script at the opener: 1,115-1,116 pooled.

## 5. Where I disagree with earlier research or decisions

- **Decision 0044's NBA path back is ill-posed for spreads.** It asks for (a) research 29's level variant to give 2026-27 a weight above
  0, and (b) 50 tracked picks with closing-line value after the price above 0. Both fail as tests of the script:
  - (a) A level shift cancels in the margin, so the level fix cannot change the side weight.
  - (b) Per F1, tracked NBA sides are price gaps and news numbers, never the script.
  - I'd judge the Jan 15 review on the walk-forward weight alone (spreads are already failing it) and drop sides from the
    tracked-pick half.
- **Research 28's cause of the level** ("the ridge is fitted on last season's higher scoring") is half the story. The bigger part is that
  the model turns a league-wide rise in estimated possessions into points at about 1.6 per possession. A fit on a lower-scoring season
  would still drift whenever pace and efficiency move apart.
- **Research 28 §2 claim 3, sharpened.** Research 28 said both live sides came without a CHECK, and that is right. The stronger statement
  is that the script *cannot* produce an unheld side at these settings. The ones that came through were a news number and a stale
  Pinnacle line.
- **Agree:**
  - research 14 §2d: rest is priced;
  - research 13 and 36: absences are priced at the close; my clean "known before tip" version is also too small to bet;
  - research 35: NBA news is too fast for our relay;
  - research 16 and 29: no edge.
- **Mild addition to research 36:** its "who's out" test used each game's own box score to see who sat. My version, which uses only the
  previous game, gets the same answer, so the conclusion does not rest on that look-ahead.

## 6. Seen in passing

- **NBA total and team total:** 14 of 14 live picks were overs, because of the level in F3. The fix is a season term (tuning).
- **All lanes that blend toward Pinnacle:** in at least one NBA case (Miami +1, Nov 29), Pinnacle lagged DraftKings and Wagerhouse by
  30+ minutes. A "price edge" can be a stale Pinnacle line. This is worth a check on the paper lane that tracks Wagerhouse trailing
  Pinnacle.
- **NBA props:** the box-score refresh in F4 lives inside props grading. If that lane's logging is ever switched off, the NBA script
  freezes too.

## 7. Method

- **Database:** a read-only copy of `data.nosync/engine.duckdb` taken Dec 2 14:44 MT, in the session scratch folder. Live picks: Nov 24
  to Dec 2. 16 NBA full-game picks: 2 sides, 3 totals, 11 team totals.
- **History:** `data.nosync/raw/espn_nba/` box scores and ESPN closing and opening spreads, 2023-24 to Dec 1 2026, 4,277 games. Test
  seasons were 2024-25, 2025-26 and 2026-27 to date, each fitted only on earlier seasons. Market and results ratings use only games
  before the day, with a 30-day half-life over 150 days.
- **Scripts in `scripts/critique-nba-spread/`:**
  - `explore.py`: history by season;
  - `level.py`, `level2.py`: the level decomposition;
  - `variants.py`: variants A, C, D, E, F and G by season;
  - `pooled.py`: pooled results, the mean signal, and H at the opener;
  - `live_rule.py`: the live side rule replayed with CHECK.
  - Run with `UV_PROJECT_ENVIRONMENT=.venv.nosync uv run --with numpy python <script>`.
- **Variants:** six were declared before any result (A live script, C market ratings, D results ratings, E rest and travel, F known
  absences, G all together). One was added after seeing that the script predicts the open-to-close move: H, the bet at the opener,
  tried on A, C and D. That makes **9 model variants × 3 thresholds × 3 seasons**. A few cells at the edge of luck are expected, and that
  is what showed up (C in 2026-27, G in 2025-26). The live-rule replay is a check of the code path, not a variant.
- **Limits:**
  - The closing lines are ESPN's books, not Pinnacle. Grading is at −110 at the close, so closing-line value after the price cannot be
    measured on history.
  - Data starts in 2023-24, so the first test season trains on one season.
  - The live record is 2 sides, too few to say anything about results.
