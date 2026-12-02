# Critique: NBA total model (`nba-total`), Dec 2, 2026

Covers NBA game totals and NBA team totals (the same script feeds both). Independent review. Nothing live was changed.

## 1. Verdict

- **No edge over the closing total.** On 3 seasons it never saw, its disagreement with the close points the wrong way slightly. Bet as the
  live rule would, it went 395-424 (48.2%) at a 6-point gap and 776-858 (47.5%) at 3 points. Break-even is 52.4%.
- **Lane: keep it tracked, not sent.** Don't stake it. It could be switched off without losing anything, but keeping it tracked costs nothing.
- **How sure: high** that there is no edge at the close (3,000+ games, every season below zero). One lead (it sees where the opening line
  goes) is real but untested live and not a bet today.

## 2. Findings, worst first

### F1. The model adds nothing to the closing total, and slightly worse than nothing (method)
- Slope of (actual − close) on (model − close), each season fitted only on earlier seasons:
  - 2024-25: −0.13 ± 0.08
  - 2025-26: −0.00 ± 0.10
  - 2026-27 to date: −0.10 ± 0.18
  The weight the blend should give our number is 0. The live blend gives it 0.35 (totals) and 0.4 (team totals): `config.yaml` `playbook.weights`.
- Betting where the model disagrees with the close, pooled over 2025-2027 (−110):

  | Market | Record | Win rate | Units |
  |---|---|---|---|
  | Game totals, 3+ points apart | 776-858 | 47.5% ± 1.2% | −152.5 |
  | Game totals, 6+ points apart | 395-424 | 48.2% ± 1.7% | −64.9 |
  | Team totals (against the market's split), 4+ points apart | 727-760 | 48.9% ± 1.3% | −99.1 |

- Below 50%, not just below break-even. The likeliest reason is that the model can't see who is out. When a star sits, the market drops the
  total and the model calls that gap an over.
- Cost live: 14 picks, all overs. 11 were staked at ½ unit: 3-8, **−2.70 units ($67.50)**. The 2 tracked picks graded so far won.
  Closing-line value averaged −2.8% win chance on 12 picks with a close. That fits the history.

### F2. The over lean is mostly a level problem in how the model is built, plus a possessions count that runs high (method)
This answers research 36's question. Breakdown of the model's average team points against the market, model fitted on earlier seasons
(`scripts/critique-nba-total/a2_decompose.py`):

| Test season | Model − market, per team | League points, training seasons → this season |
|---|---|---|
| 2024-25 | −1.49 | 113.7 → 113.5 |
| 2025-26 | +0.61 | 113.6 → 115.0 |
| 2026-27 to date | **+2.08** (about +4.2 on a game total) | 114.0 → 112.3 |

- **Level, about +1.7 a team this season.** The ridge regression's intercept is the average of all training seasons' points
  (`script.py:360-362`; the intercept isn't shrunk, the features are). A league-wide drop in scoring reaches the prediction only through the
  team-form features, and only partly. Points per possession fell 1.5% this season (1.018 → 1.003), but the efficiency terms took off only
  about 1.1 points, where a full pass-through is about 1.7. The lean flips sign with the season (low in 2024-25, high now), so it is not a
  fixed bias anyone can subtract once.
- **Pace, about +0.9 a team net.** The "possessions" count is FGA + 0.44 FTA + turnovers with no offensive-rebound term
  (`nba_script.py:31`). It rose 1.2 a team this season. Pace features added +2.0 points against about +1.2 for a true pace rise.
  - *Hypothesis, not checked:* worse shooting means more misses, more offensive rebounds and more shots, so this count rises when efficiency
    falls. ESPN box scores carry offensive rebounds, but `nba_data.compact` (`nba_data.py:73-76`) drops them.
- **Not the market.** The close was also high this season (actual − close −1.5 a game on 311 games, ± about 1.0, inside luck), but far
  less than the model's +4.2.
- **The rest is injuries.** Research 36 showed adding who is out takes overs from 69% to 64%.
- My live reproduction (the model refitted on everything before each day, like `fit_live`) gives +2.1 a team since Nov 20. The logged
  candidates show +4.06 on game totals (84% overs) and +2.79 on team totals (78% overs).

### F3. No totals edge survives held-out seasons: back-to-backs, pace mismatches, team totals (method)
Declared before running, no model fitting, closing total at −110, pooled 2025-2027:

| Rule | Record | Win rate | Units |
|---|---|---|---|
| Under when at least one team is on the second night of a back-to-back | 382-396 | 49.1% ± 1.8% | −48.7 |
| Under when both teams are on a back-to-back | 79-69 | 53.4% ± 4.1% | +2.8 |
| Over when the two teams' pace is in the top 20% (cut points from earlier seasons) | 337-341 | 49.7% | −34.6 |
| Under when the two teams' pace is in the bottom 20% | 138-164 | 45.7% | −38.5 |
| Team totals, level-corrected, 4+ apart | 655-689 | 48.7% | −93.5 |

- Both-teams back-to-back is the only positive rule. It went 58%, 47% and 62% by season on 148 games, inside luck and not consistent.
- The model already has back-to-back terms. The market prices them.

### F4. A real but unproven lead: the model sees where the opening total goes (method; history only)
- History does carry an earlier price. ESPN's cached odds files hold each game's opener next to the close (`data.nosync/raw/espn_nba/odds/`).
- Where the model was 3+ points from the opener, the line then moved toward the model's number by this much:

  | Season | Move toward the model, as built | Level-corrected version |
  |---|---|---|
  | 2024-25 | +1.84 points (449 games toward, 250 away) | +1.93 |
  | 2025-26 | +0.98 | +0.93 |
  | 2026-27 | +0.99 | +1.32 |

  The standard error is about 0.15 a season, so the move is above luck in every season. A naive number made from closing lines only
  (each team's last 10 market-implied points) gets +0.51.
- But betting at the opener only broke even: as built 812-742 (52.3% ± 1.3%, −3.8 units); level-corrected 815-695 (54.0% ± 1.3%,
  +45.9 units). With 16 variants tried, one at +1.2 standard errors is expected by luck.
- Live, the engine reads too late for this. Pinnacle's first stored NBA total moved −0.18 ± 0.31 points toward our number by tip
  (44 games, 14 toward, 20 away). The engine's first read is 7am Mountain, hours after NBA openers post.

### F5. The script's box scores refresh only as a side effect of NBA props grading (bug, latent)
- `nba_data.download` is called live only from `nba_props.grade` (`nba_props.py:497`), and only when ungraded NBA props exist.
- Today that holds: NBA props are tracked and still logged, and the latest box score on disk is Dec 1.
- If NBA props are ever switched off, the script's form freezes and every back-to-back flag goes to 0 silently. `_live_nba` reads the
  box scores on disk (`playbook.py:783`) and never checks how old they are. The NBA spread is exposed the same way.
- Costs nothing today.

### F6. Smaller points (method, no measurable cost)
- Playoff games are in the training rows and in last season's closing form, which seeds each new season (`PRIOR_GAMES` 5,
  `nba_script.py:52-66`). In 2025-26 the model ran +5.9 a team high in May. That doesn't affect the regular-season lean.
- The "close" in the history is not Pinnacle. It is Betfair Sportsbook for most of 2023-24, ESPN BET for 2024-25, and DraftKings since.
  Every NBA backtest grades against a retail close, and the book changes by season.

## 3. What holds up (checked, no need to re-check)
- **No look-ahead in the features.** `build()` reads form and back-to-back flags before adding the game (`nba_script.py:84-98`), and
  `walk_forward` and my tests fit only on earlier seasons. The implied team points are a label, not a feature (`FEATURES` excludes them).
- **Hand check of all 14 live picks.** Each own number re-derives exactly from the box scores before that day. Examples: Miami at New
  York 227.6, Knicks at Bulls 228.4, Raptors at Spurs 221.2. Back-to-back flags are right (Nuggets at Pistons Nov 30: both on a
  back-to-back).
- **Blend arithmetic.** Miami at New York: 222.7 + 0.35 × (227.6 − 222.7) = 224.4 against a stored 224.5. Kings team total:
  114.4 + 0.4 × 1.6 = 115.0 against 115.1.
- **Edge.** About 3.1-3.5% at −110 on 222 against 224.5 with SD 18. That matches the stored 0.035, after taking out pushes.
- **Vig removal** is proportional (`odds/math.py:29-37`). Pinnacle's lean is turned into a fair line before use (`playbook._fair_line`).
- **The totals spread (SD) is right.** The engine assumes 18.0 (`config.yaml` `margin_sd.NBA.total`). Measured on 4,258 games: 17.86
  (17.6 to 18.2 by season). The team-total figure of 11.5 was measured in decision 0036.
- **Grading.** The 13 graded live picks match the stored scores by hand: home and away are assigned correctly, and team-total profit is
  graded at −115.

## 4. Proposals
1. **Bug fix (latent): refresh NBA box scores at the start of `_live_nba`, not only through props grading.** Add a warning when the
   newest box score is older than yesterday. Test: switch props off, run a read, and check that the newest box-score date and the
   back-to-back flags are current. Not run (that would mean changing `src/`).
2. **Keep the lane tracked, not sent; no weight change.** There's nothing to tune: the right weight is 0 in every held-out season, and
   level correction doesn't help at the close (770-828, 48.2%).
3. **Tuning, only if the model is ever revived:** model each team's points relative to this season's running league average (no fixed
   intercept), and add offensive rebounds to the possessions count. The level part was run (variant V1). It removes the lean (+0.65 game
   total against +4.18) but not the loss. The offensive-rebound part was not run: it needs a re-fetch of the box scores.
4. **Research only, $0, needs Kylor's yes because it changes the read schedule:** an NBA "opener" paper lane. Read Wagerhouse and
   Pinnacle NBA totals when they first post (the evening before). Track the level-corrected model against that first number at a 3+
   point gap, judged on the move to the close, not on wins.
   - History says the move is about +1 to +2 points our way, above luck in each of 3 seasons.
   - The win rate is only break-even to 54%, inside luck.
   - Pass rule, declared now: on 150 graded picks, the average move toward us is above 0.5 points and closing-line value after the price
     is above 0.
   - Unknown: whether Wagerhouse posts NBA totals that early.

## 5. Where I disagree with earlier research or decisions
- **Agree with research 16, 29 and 36 and decision 0044:** no edge at the close, the lane stays tracked, and the Jan 15 test will fail.
  My total slope (−0.13 to −0.00) matches research 36 (−0.002 ± 0.091).
- **Research 29 says the level is "the visible symptom" and treats it as one number to correct.** I'd add that the level is built in.
  The fixed intercept anchors to past seasons, so the lean changes sign by season (−1.5, +0.6, +2.1 a team). A one-off correction
  measured on this season will drift again next season.
- **Research 36 says "history has no earlier price".** It does: ESPN openers are cached. With them, the one thing the model does better
  than chance is predict the move from opener to close (F4). That doesn't change the verdict on the live lane, which reads too late.
- **Research 29's 2025-26 team-total record (121-102, 54.3%).** My cleaner team-total test (4+ points from the market's split, no
  CHECK) gives 322-291 (52.5%) that season and 48.9% pooled. I agree it was the level drifting the right way.

## 6. Seen in passing (other models)
- NBA spread: same latent box-score refresh dependency (F5), and the same non-Pinnacle, season-varying close in history (F6).
- NBA spread and props: the ESPN opener in the cached odds files lets those models be tested against the open-to-close move too.

## 7. Method
- Scripts (all read-only), in `scripts/critique-nba-total/`:
  - `a1_level.py`: league levels by season.
  - `a2_decompose.py`: the over lean split by feature and month, plus a live-style refit for 2026-27.
  - `a3_bets.py`: 14 declared variants at the close and the open; output in `a3_output.txt`.
  - `a4_live.py`: hand checks of every live pick, the live Pinnacle move, candidate over shares.
  - `a5_naive_open.py`: 2 declared variants, the naive opener baseline.
  - The SD check was run inline.
- Data:
  - ESPN NBA box scores and cached odds, 2023-24 to Dec 1, 2026 (4,277 games; 8,514 team-rows with a line).
  - A copy of `engine.duckdb` taken Dec 2 at 14:46 (playbook picks, grades, candidates and line snapshots since Nov 21).
- Held-out seasons:
  - 2024-25 (fitted on 2023-24 only)
  - 2025-26 (fitted on 2023-25)
  - 2026-27 to Dec 1 (fitted on 2023-26)
- **16 variants tried.** Expect one or two near the edge of luck: that is where the both-teams back-to-back and the level-corrected
  opener records sit.
