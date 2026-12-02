# Critique: college football game totals (`cfb-total`), Dec 2 2026

Outside review of one model, per `docs/handoffs/2026-12-02-model-critiques.md` section 5. Nothing live was changed. Scripts are in
`scripts/critique-cfb-total/`. The database was read from a copy made Dec 2, 2:46 PM MT.

## 1. Verdict

- **Edge over the market: no.** On 2023-2026 seasons it never saw, the model's own total adds 0.12 ± 0.13 of weight over the closing total.
  On FBS-against-FBS games, the ones Wagerhouse posts, it adds 0.04 ± 0.17. In 2026 it adds 0.04.
- **Lane: tracked, not sent, except news picks**, as NFL and college team totals already are. If Kylor keeps it staked, it costs about
  0.02 to 0.03 units per half-unit pick. The bigger problem is that the lane only ever bets overs on low totals.
- **How sure:** fairly sure there is no edge (four seasons, about 4,400 games, the same answer three ways). The live record (3-2 on 5)
  says nothing either way.

## 2. Findings, worst first

### F1. The blend gives the model 3 to 8 times the weight it earns, so every pick's edge is overstated (method)

- **What is wrong.** Live picks pull our total 35% of the way from Pinnacle toward the script (`playbook.py:181`, weight `total: 0.35`
  from `DEFAULTS`, `playbook.py:84`). That is the starting weight Kylor kept by choice. It was never fitted for college totals.
- **Evidence.** In `walk.py`, each season the model is fitted on earlier seasons only (the weight is how much of the model's gap from the
  close actually turned up in the score):

  | Season | Model fitted on | Weight it earned |
  |---|---|---|
  | 2023 | 2021-22 | 0.09 |
  | 2024 | 2021-23 | 0.42 |
  | 2025 | 2021-24 | 0.08 |
  | 2026 | 2021-25 | 0.04 |

  - Pooled over 2023-2026: 0.12 ± 0.13 (two standard errors), on 4,402 games.
  - FBS against FBS only: 0.04 ± 0.17.
  - The engine's own refit on the 56 live candidates it has graded says 0.09 (`docs/lanes/PLAYBOOK-RECORD.md`, College total: "fitted
    0.09, current 0.35, enough to apply: yes").
- **What it costs.** I re-priced all 7 staked picks at a weight of 0.1 (`reweight.py`):
  - their win chance falls from 55-57% to 51.4-53.7%;
  - five of the seven fall below the 52.4% that -110 needs;
  - expected result on the seven: −0.02 units, against the +0.02 or so the messages implied.
  - The messages said "win chance 56.8% against 52.4% needed". About 53.7% was the honest figure, and that one was the best of the seven.
- **The structural consequence.** At a weight of 0.1, our number has to be 13 to 21 points from the market before a pick clears the 3%
  edge. The CHECK hold already stops anything over 7 points. So, at an honest weight, a college total on the script alone can never be
  sent. Only news picks could reach Telegram.

### F2. The lane is built to bet overs on low totals, and that is where the history says it does not win (method)

- **What is wrong.** The model is a ridge regression on team averages, so it pulls every game toward a typical total. The market does not.
  - Measured on 2023-2026: model minus close = 19.5 − 0.358 × close (± 0.013).
  - So the model sits above the market on every total below about 54.5, by about 5 points at a 40 total. It sits below on higher totals,
    by only 2 points at a 60 total.
  - Combine that with the 3% edge, the steeper win-chance slope at low totals (4.2% a point at 37.5, against 2.6% at 52; `landing.py`) and
    the 7-point CHECK. Picks land almost only on closes of 37 to 47, and almost only on the over.
- **Evidence, live.** All 7 staked college totals are overs: 37, 38.5, 39.5, 40, 40, 39.5 and 47. Among the 68 logged candidates, the two
  B grades are both overs, and the overs lead 43 to 25 over all.
- **Evidence, history.** The live rule replayed against the close, 2023-2026 (`walk.py`, V2):

  | Closing total | Record | Win rate | Units | Picks |
  |---|---|---|---|---|
  | under 48.5 | 57-54 | 51.4% ± 9.5% | −2.2 | all overs |
  | 48.5 to 54 | 38-39 | 49.4% | −4.5 | |
  | 54.5 and up | 51-27 | 65.4% | +19.4 | 66 of 78 unders |

  - The history's winning part (high-total unders) is the part the live lane almost never produces.
  - The part it does produce (low-total overs) is below break-even.
  - In 2026, closes under 42 went over only 10-22 (`lowtotals.py`), after four seasons of going over 53-71%.
- **What it costs.** Measured on the close, the over-only pick set runs about 51% against the 52.4% it needs: about −0.01 units per
  half-unit pick, before any line move against us.

### F3. What wins in the history is "totals drift to the middle", not the model (method)

- **Evidence.** I declared a no-model baseline before running it (`v7_naive.py`): every game scores the average total of the earlier
  seasons. I ran it through the same blend, edge and CHECK, graded on the close at -110, 2023-2026.

  | Version | Record | Win rate | Units |
  |---|---|---|---|
  | No model | 256-197 | 56.5% ± 4.7% | +35.7 |
  | The model | 146-120 | 54.9% ± 6.1% | +12.7 |

  - Put both in one regression and the model's part is +0.115 ± 0.170: indistinguishable from zero once "pull toward the average" is
    accounted for. The two correlate at 0.65.
  - Research 23's 52.8% on 4+ point disagreements is the same effect.
- **Caveat.** The no-model rule is one of about 11 looks I took, and it varies by season (2024: 52.3%; 2026: 55.0% overall, though low
  totals reversed). It is a lead to track, not a reason to bet.

### F4. Closing-line value: the model's over calls do not move the line (method)

- **From the opener (CollegeFootballData openers, 3,087 games, 2023-2026, `walk.py` V6).**
  - The model's gap from the opener predicts the move to the close: slope 0.10 ± 0.02. This is real.
  - Where the model is 3 to 7 points off the opener, the close moved its way by 0.30 ± 0.12 points (1,073 games).
  - But when it says over (706 games), the average move toward the over is −0.01 points. All of the gain comes from unders, helped by
    college totals falling about 0.5 points from open to close in general.
  - The live lane bets overs, so its expected closing-line value is about zero before the vig.
- **Live.** Closing-line value on the 5 graded picks was 0, −1, +1, −0.5 and −0.5 points, an average of −0.2. After the price, that is
  −2.9% on 5 (±2.4, too few to read).
  - The two open picks are behind for now: UCLA at Indiana Over 39.5, Pinnacle now 38; North Dakota St at New Mexico Over 40, Pinnacle now 39.
  - Across the 56 graded live candidates, the model's direction matched the result 25 times.

### F5. A total is staked even when the same script is badly wrong about the game (method)

- **Evidence.** UCLA at Indiana (Dec 5, staked Over 39.5).
  - The script has UCLA 27.8, Indiana 17.5, so UCLA by 10.
  - Every book has Indiana −14. The side is 24 points apart, far past the 6-point side CHECK.
  - The total (45.3 against 39.5, 5.8 apart) passed its own 7-point CHECK and was sent.
  - The total is the sum of the same two team numbers the side says are wrong (`playbook.py:191`, CHECK per market only).
  - No home/away swap: Wagerhouse and CollegeFootballData agree Indiana is home. The script simply rates UCLA higher.
- **What it costs.** Not measurable on one game. The principle is the CHECK's own: a gap that big means news or context we don't have, and
  it applies to the total as much as the side.

### F6. Bowl season is untested, and the model leans further over in it (method, risk)

- **Evidence.** On 212 postseason games, 2022-2025 (`subsets.py`):
  - the model sat 1.96 points above the close on average, against 0.71 in the regular season;
  - its weight was 0.18 ± 0.46, which means unknown.
  - It sees regular-season form and nothing about opt-outs. The extra research runs from Dec 14 help news picks, not the script.
- **What it costs.** Expect more over picks from Dec 14, on the games where the script knows least.

### F7. Smaller points

- **Level, not pace.**
  - Walk-forward, the model was 0.5 to 0.8 points a game above the result in 2025 and 2026: model minus close +0.82 and +0.78,
    against result minus close −0.01 and +0.25.
  - Plays per team-game (garbage time removed) were 59.0, 58.8, 58.9, 60.1 and 60.2 from 2022 to 2026, so the 2023 clock rule did not leave
    the pace input wrong.
  - The live fit, which includes this season, is 0.36 a game high on 2026.
  - The level adds to the over lean in F2, but it is small next to it.
- **New FBS teams.**
  - Three of the 7 live picks involve North Dakota St or Sacramento St, whose earlier form came against FCS schedules.
  - Games with an FCS team are the one subset where the model carries some weight: 0.25 ± 0.16, as research 23 found.
  - Teams that moved up from FCS: n = 61, too few to say.
  - Not a finding of harm. It is noted because these games are a large share of what actually gets sent.

## 3. What holds up (checked; no need to re-check)

- **No look-ahead in the model.**
  - `college_script.build` walks games in date order and adds a game to the team's form only after writing that game's row (lines
    111-139).
  - Last season enters as 2 games' weight (`_form`).
  - The closing line is stored as `implied` but is not one of the features (`FEATURES`, line 30), so the model never sees the market it
    is graded against.
  - The live fit uses finished games only.
  - The landing table uses past closes and scores only.
- **Win-chance math.**
  - `landing.py` recomputes all 7 picks' win chances within 0.003 of the stored edges.
  - At every total level from 37.5 to 66, the College landing table's chance on a 1.5-point edge matches a bell curve on the measured
    scatter within 0.01. The steeper slope at low totals is real (scatter 12.8 points at 37.5, against 15.5 at 52), not lumpiness.
  - Vig removal (`math.no_vig`, `Landing.fair_from_price`) and the price/handicap split on the message are right.
    - Minnesota at Wisconsin: −0.1% from the price, +4.5% from the handicap.
    - Every live total's edge is handicap, not a Wagerhouse price gap.
- **Stake, delivery and grading.**
  - B = ½ unit ($12.50); the message was delivered (checked Minnesota at Wisconsin in `alerts_sent`).
  - "Don't bet past" is set on all 7.
  - The 5 graded results, profits (+0.45 or −0.50 units) and closing-line points all re-derive by hand from the scores and Pinnacle closes.
- **Wind.** Not re-tested. Research 20 used day-before forecasts and found nothing; the code has no college wind term live.

## 4. Proposals

| # | Proposal | Kind | Test | Result |
|---|---|---|---|---|
| P1 | Move college game totals to tracked, not sent, except news picks: `College.paper_markets: [team_total, total]`, the same rule as team totals | Lane change (Kylor's yes; the drift guard needs a decision note saying why it can't wait for the 60-graded look) | Walk-forward weight per season and pooled; at the fitted weight, no script-only pick can clear inside the CHECK band | Run: weight 0.04 to 0.42 a season, 0.12 ± 0.13 pooled; at 0.1 the 7 live picks average −0.02 units |
| P1b | If it stays staked: set the college total weight to its fitted value (about 0.1) | Tuning (decision 0041: Kylor only) | Same as P1 | Same as P1: in practice it stops script-only sends, so P1 is the honest way to say it |
| P2 | Hold a total when the same game's side is past the side CHECK (6 points) | Method (tuning) | Replay 2023-2026: record of totals picks with side gap > 6 against the rest | Not run |
| P3 | Track a no-model "totals drift to the middle" rule at $0 beside the lane, judged on 2027 weeks 5+: 150 graded, closing-line value after the price above 0 | New paper lane (Kylor's yes) | Declared rule: our number = earlier seasons' average total, blend 0.35, 3% edge, CHECK 7 | History 256-197 (56.5% ± 4.7%) on the close; one of about 11 looks; 2026 low totals reversed |
| — | Bug fixes | — | — | None found in the totals path. The code does what the playbook says; the method is what fails |

## 5. Where I disagree with earlier research and decisions

- **Research 23** ("game totals passed two of the three rules; weight above zero in all 4 seasons").
  - True as stated, but the weights are small and shrinking (0.08 and 0.04 in 2025-26).
  - The 52.8% at 4+ points comes back with no model at all (F3).
  - Its opener finding (+0.4 points on totals) holds overall (+0.30 ± 0.12), but it is zero on overs (F4). Overs are all the live lane
    makes (F2).
- **Decision 0035** (stake college totals by choice; "each half-unit B pick costs about 0.02 units").
  - The cost estimate is about right.
  - It assumed the picks would be a fair sample of the model's opinions. They are not: the CHECK band and the regression together make it
    an over-on-low-totals lane.
- **Decision 0044's 60-graded look** (judge college spreads and totals together on live closing-line value).
  - Totals add only about 2 picks a week. By mid-January they will have about 15 graded, with a luck range of about ±2.4%.
  - That look cannot settle the totals; the history above already does.
  - I would judge totals separately from sides, on the history.
- **PLAYBOOK step 4** says a weight changes after 40 graded candidates, by a session with a decision note.
  - The record has met that for college totals (56, fitted 0.09).
  - Decision 0041 freezes tuning, so the gap between the claimed and the real edge stays on every message until Kylor rules.

## 6. Seen in passing (other models)

- **cfb-spread.**
  - CollegeFootballData's record for UCLA at Indiana (event 401869534) has the favorite flipped against every book (CFBD: home spread
    +14, "UCLA −14"; Wagerhouse, Pinnacle and DraftKings: Indiana −14). Training rows take CFBD's sign; worth counting how often this
    happens.
  - The script also has UCLA by 10 here, so the side should be held by CHECK.
- **cfb-spread / team totals.** Live refit (`PLAYBOOK-RECORD.md`): side fitted 0.0 against 0.25 in use (68 candidates); team total fitted
  0.50 against 0.4 (53).
- **Tracker.** On the college Over 37 Kylor's wagers matched to it total $48 across 4 wagers against $12.50 sent. That may be matching,
  not betting; worth a look by whoever owns the tracker.

## 7. Method

- **Scripts**, all in `scripts/critique-cfb-total/`, all read-only:
  - `q.py`: queries on the database copy.
  - `walk.py`: walk-forward variants V1-V6 below.
  - `landing.py`: the landing-table check and re-pricing of the 7 picks.
  - `lowtotals.py`: over rate by season and total band.
  - `v7_naive.py`: the no-model baseline and the joint regression.
  - `plays.py`: plays by season and live-fit level.
  - `subsets.py`: postseason and FCS weights.
  - `reweight.py`: the 7 picks at weight 0.1.
- **Run** with `UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-cfb-total/<name>.py` from the repo folder.
- **Data:**
  - CollegeFootballData cache (`data.nosync/raw/cfbd`): closing lines and openers, and advanced game stats, 2021-2026 through the Dec 2
    refresh.
  - Test seasons 2022-2026 (2023-2026 for the records), each model fitted on earlier seasons only.
  - Graded on the closing total at -110. This is a harder test than Wagerhouse's earlier numbers, which F4 covers.
  - Live: `playbook_picks`, `playbook_grades`, `playbook_candidates`, `line_snapshots` and `alerts_sent`, Nov 23 to Dec 2.
- **Variants and looks, about 11 in all:**
  - V1: the live rule.
  - V2: by total tercile.
  - V3: level-corrected. 137-122, 52.9%; it does not help: still the low-total problem, and 2026 22-28.
  - V4: by season stage and by tempo. Nothing outside luck: weeks 1-4 10-8, weeks 5-9 58-44, weeks 10+ 67-59, postseason 11-9;
    slow / medium / fast tempo 56.4% / 50.0% / 57.0%.
  - V5: level by season.
  - V6: opener to close.
  - V7: no-model baseline.
  - Three subsets: postseason, FCS games, teams that moved up.
  - One win-chance check on the landing table.
- **Expect one or two of these to look good by luck.** Nothing here is read off a single subset.
