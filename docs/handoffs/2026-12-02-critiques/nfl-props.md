# Critique: NFL player props (`nfl-props`), Dec 2, 2026

Independent review, one session. Nothing live was changed. Scripts: `scripts/critique-nfl-props/`. Database: a read-only copy taken
Dec 2, 14:44 MT.

## 1. Verdict

- **Edge over the market: not shown.** At the first read the model is worth about 0.2 against Pinnacle (90% luck range 0.0 to 0.5), at
  the close about 0.15 (−0.2 to 0.5). That is too little to beat Pinnacle's 6% margin on props, let alone Wagerhouse's.
- **Lane: tracked, not sent.** It is "staked" in name only. At the 0.15 weight it cannot reach the 4% bar unless the model and Pinnacle
  disagree by about 45 points of chance. It has sent nothing since Nov 24 and will keep sending nothing.
- **How sure: fairly sure** that it cannot fire and that no edge is shown. **Not sure** whether a small real signal exists: 587 props from
  16 games is too few to tell 0.2 from 0.

## 2. Findings, worst first

### F1. A staked lane that cannot issue a pick (method, plus a status-text bug)

- **What is wrong.** At weight 0.15 the bet chance is Pinnacle + 0.15 × (model − Pinnacle). The edge is measured against Pinnacle's own price.
  - Pinnacle's NFL prop margin averages 5.9% across 43,690 reads, so each side starts about 3 points below break-even.
  - To reach the 4% minimum edge, 0.15 × gap has to be at least about 7 points, so the gap must be about **45+ points of chance**.
  - Any gap of 15+ points is a CHECK. So every prop that could qualify is a CHECK, and it needs the research agent to clear a 45-point
    disagreement with Pinnacle.
- **Evidence.**
  - `playbook.py:560-577` (blend and edge) and `config.yaml:274` (weight 0.15). `min_edge.prop` = 0.04 and `check_points.prop` = 0.15 come
    from `DEFAULTS`, `playbook.py:84-86`.
  - Since the weight went to 0.15 (b1d16d5, Nov 24), there have been **1,158 NFL prop candidates, 0 at 4%+**. The best was 3.99%. In the
    99th percentile the edge is 1.8%.
  - I re-priced every one of the 39,064 prop reads since then. Only 43 reads reached 4%, all for one player (Chris Rodriguez Jr., carries
    and rushing yards, Nov 29). In every one of them the gap to Pinnacle was 43 to 48 points.
  - All 4 staked NFL prop picks ever sent are from Nov 23-24, under the old 0.5 weight.
- **What it costs.** Nothing in money: no bets go out. The cost is that the lane shows as staked on `STATUS.md` while it cannot produce a pick.
  - Check 10 does not catch this, because it only flags $0 picks, not no picks at all.
  - Check 4 passes, because C candidates count as activity.
  - The lane text also says "at most 0 a game and 0 a week" (STATUS, NFL props row). 0 means no cap, but the sentence reads as "never".
    That breaks the drift guard's rule 4 ("cards say what they actually do"), so that sentence is a **bug**.

### F2. The model's information over Pinnacle is small, and the luck range includes zero (method)

On the current model version (`pad49988a`): 587 graded props, one row per player, stat and game, pushes dropped, 16 games from Nov 26 to
Dec 1. Log loss, lower is better:

| Read | Pinnacle alone | Model alone | Best blend (weight on model) | Gain over Pinnacle | 90% range of the weight (bootstrap over games) |
|---|---|---|---|---|---|
| First read | 0.6797 | 0.6937 | 0.6787 (+0.21) | 0.0010 | −0.10 to +0.60 |
| Last read before kickoff | 0.6766 | 0.6965 | 0.6763 (+0.10) | 0.0003 | −0.30 to +0.60 |
| All versions, first read (786) | 0.6835 | 0.6983 | 0.6826 (+0.21) | 0.0010 | — |

- **Fitted with a separate under lean (log odds),** so the weight is not just "bet unders":
  - first read: weight +0.20, 90% range 0.0 to +0.5;
  - last read: +0.15, 90% range −0.2 to +0.5.
- **Script-fed playbook number** (`playbook_candidates`, 974 prop-lines over 17 games): best weight +0.29 at first sight and +0.18 at
  last sight. The 0.15 blend gains 0.0014 and 0.0007 over Pinnacle. The game-script layer is no better than the raw model (F5).
- **The model's 5%+ disagreements at Pinnacle's price:**
  - first read: 126-122, **−7.2 units** (luck range about ±15). Overs −14.9 units, unders +7.7.
  - last read: 132-138, **−14.5 units** (±15.6).
  - Wagerhouse's Bet Builder price is worse, so the real number is lower.
- **The CHECK zone (gap 15+ points):** the model's side hit 46 of 85 (54%) at the first read and 44 of 88 (50%) at the last. Pinnacle's
  price needs about 53%. Clearing CHECKs is not supported by the record.
- **Calibration against outcomes** (current version): the model is too spread out.
  - When it says 35%, 43-48% happened; when it says 64%, 52-53% happened.
  - Pinnacle is close: 36% → 35-36%, 52% → 53-55%.
  - So the model's large disagreements are mostly noise. That is why a small weight is right and why it cannot beat the margin.
- **What it costs:** at Pinnacle's price, about −2.5% to −5% per flat unit on the 5%+ disagreements. That is a $0 record, not money.

### F3. Closing-line value for props drops exactly the picks the market moved against (bug)

- **What is wrong.** `prop_close` (`playbook.py:1922-1935`) returns no closing chance when the closing line differs from ours. Only the points
  are kept, and `clv_chance` stays empty.
  - Two of the 4 staked NFL props moved line, both against us:
    - Josh Allen over 244.5 passing yards closed at 215.5, 29 yards against. He threw 81. Lost.
    - DeVonta Smith under 64.5 receiving yards closed at 66.5, 2 yards against. He had 200. Lost.
  - Both are missing from the "closing-line value −2.1% on 2" that STATUS and the tracker show. The two that stayed on the same line are
    the two winners.
  - Team totals carry a different closing line onto ours (`team_total_close`). Props do not, though the charter says props are graded as
    "Pinnacle's no-vig closing chance of the bet minus the chance its price needed". So the code does not do what the method says.
- **What it costs.** The reported prop closing-line value is biased upward. Line moves are where the closing grade matters most.
- **Bug** (code ≠ method).

### F4. The distribution is honest at the tails, but pass attempts and completions run high (method; tuning to fix)

Walk-forward check: each test season is built exactly as `props.Model(S)` builds it from earlier seasons only. Seasons 2024, 2025 and 2026
to date, 138,556 priced lines. Lines were set at the median, ±1 and ±2 for counts, ×0.5 to ×1.5 for yards, and 0.5/1.5/2.5 for touchdowns.

- **The tails are fine.**
  - All stats, every line position: within 1 point of what happened.
  - Long overs (2 past the median): said 19.6%, happened 18.9%.
  - Yards at 1.5× the median: said 26.4%, happened 26.4%.
  - Bucket calibration from 2% to 94%: within about 1.5 points everywhere.
- **Touchdowns (rush + receiving):**
  - 0.5: said 33.4%, happened 34.7% (±0.7);
  - 1.5: said 7.4%, happened 7.7%;
  - 2.5: said 1.0%, happened 1.3%.
- **Passing TDs:** 0.5 said 76.0%, happened 74.3% (±1.2); 1.5 and 2.5 within 1 point.
- **Biases that hold in every season:**
  - **pass attempts:** overs said 47.6%, happened 43.5% (±0.6). At the median line: 2024 −4.1, 2025 −4.9, 2026 −4.2.
  - **completions:** −3.4 (±0.6).
  - **field goals:** too low by +1.9 overall, +3.8 at the median.
  - **carries:** short lines +3.2.
  - The weighted history does not follow the league's falling pass volume. No NFL re-centring exists; the NBA has
    `calibrate_props`.
- **What it costs.** Probably little against the market. Pinnacle prices league trends, and the forward sample has only 25 attempt props
  (overs hit 36% against Pinnacle's 50%, consistent with the bias but far too few to read).

### F5. The game-script layer adds almost nothing to props (method)

- `props_script.py` multiplies by exp(b × margin), and the fitted b is tiny:
  - carries +0.0029 a point, so a 7-point favourite gets +2%;
  - receiving yards −0.0011, attempts −0.0015;
  - every other stat is off (`data.nosync/models/props_script_2026.json`).
- The other script input is the team-points rescale toward the NFL script at weight 0.4 (`playbook.py:540-542`). Research 28-29 found
  that script's own weight against the close below 0.
- **Small look-ahead in the switch:** `use` is decided on 2023-2026, the same seasons the live model then prices. That includes the
  current season, so the gate saw part of what it is now used on. It is minor at these sizes.

### F6. In history, "teammate out" uses who actually played (method, backtest only)

- `history_projections` treats a regular with no stats row as out (`props.py:235-238`). That is near-perfect inactive knowledge. Live
  pricing uses ESPN's report and reporter news only.
- The news multipliers and the neighbour distribution are fitted on the better information. That flatters the held-out scores in
  research 06 a little. It does not touch the forward test against Pinnacle, which is clean.

## 3. What holds up (checked, no need to re-check)

- **The forward test is clean.** Each prop read is priced from stats before the game and Pinnacle's line at that read. No backfill was ever
  run on the current version: its first row is Nov 25 15:02, the version start. `backfill` would use today's injury report on old reads,
  but it has not been used.
- **The forward numbers re-derive exactly.** My last-read numbers match the engine's card to the digit: Pinnacle 0.6766, model 0.6965,
  weight 0.10, 132-138 −14.5 units.
- **Vig removal** (`no_vig`, multiplicative) is applied before the blend. The edge is against the price with vig; the margin is 5.9%.
- **The bet math on the 4 staked picks checks out by hand.** Example: Ja'Marr Chase under 0.5 TD. Pinnacle over 57.2%, model 44.2%, blend
  at 0.5 gives 50.7% over, so 49.3% under. Pinnacle's +123 needs 44.8%, an edge of 4.4%. The don't-bet-past price is the chance less 2
  points: 1/0.473 = +111. The profit was graded at +111, so +0.555 units on half a unit, as decision 0036 says.
- **Grading:**
  - Matches by player ID and the game's Eastern date.
  - A player with no stats row is void. nflverse does carry zero-stat rows for players who played (395 WR rows in 2025), so a quiet game
    is not voided by mistake.
  - The 41 ungraded props on finished games are players who did not play (for example Brock Bowers and Tee Higgins).
- **The move check** (`moved_against`) was not in force for the Josh Allen pick: it was issued at 00:02 UTC on Nov 24, before e80f99b.
  It works now.
- **Neighbour distribution:** built from training seasons only, and no game leaks into its own projection (history is appended after
  pricing, `props.py:249-251`).

## 4. Proposals

| # | Kind | Proposal | Test that would prove it | Result if run |
|---|---|---|---|---|
| 1 | **Bug fix** | Grade a prop's closing chance when the closing line moved: carry Pinnacle's closing no-vig chance at its line to ours on the model's own distribution (the same idea as `team_total_close`). At minimum, show "n of m picks with no closing chance (line moved)". | Re-grade the 4 staked NFL props and all tracked props; Allen and Smith must get negative closing chances. | Not run. By hand, Allen at 215.5 makes 244.5 a long over: closing chance far below the 40% his price needed. |
| 2 | **Bug fix** | STATUS text for props caps: print "no cap" when the value is 0, not "at most 0 a game and 0 a week". | The status test asserts the wording. | Not run. |
| 3 | **Lane change (needs Kylor, drift-guard rule 7)** | Move NFL props to tracked, not sent. It cannot fire, so nothing changes in practice, but STATUS and the scorecard stop calling it staked. Path back: readable Wagerhouse prop prices, then the decision 0025 test (the blend's lower 95% bound beats Pinnacle on 300 props, and closing-line value after the price is above zero). | — | The lane sent 0 picks in 8 days; see F1. |
| 4 | **Tuning (Kylor only)** | Do **not** raise the weight or lower the 4% bar to make the lane fire. | At weight 0.3, re-run `forward.py` with the edge rule on the next 300 graded props. | Partly run: at the current weight, the CHECK-zone side hit 50-54% against the 53% needed, and the 5%+ disagreements lost 7-15 units at Pinnacle's price. Nothing supports loosening. |
| 5 | **Tuning (Kylor only)** | Re-centre NFL pass attempts and completions (a log-odds shift per stat, fitted on earlier seasons), as the NBA does. | Fit on 2024-2025, judge on 2026 to date (walk-forward), then 300 forward props. | Bias stable each season (−4.1, −4.9, −4.2 points); the shift is not built. It will fix calibration, probably not edge. |

## 5. Where I disagree with earlier research and decisions

- **Research 29 and decision 0044** say NFL props have sent nothing since Nov 24 because "the 15-point CHECK holds them" ("every prop with
  a 4%+ edge was CHECK"). In the candidate log, **no NFL prop reached 4% at all** since the 0.15 weight. The cause is the arithmetic in F1,
  not CHECK: removing CHECK would open the lane only to 45-point disagreements.
- **Research 24b** (best weight 0.00 at the first read, on 199 props). On 587 current-version props it is now +0.21, with a range from
  −0.10 to +0.60. I agree with its honest reading ("may add nothing"). The point estimate has moved up, but not enough to tell from zero.
  Decision 0036's 0.15 sits inside the range, so the weight is not wrong; it just cannot produce bets.
- **Research 06** ("probabilities honest on seasons it never saw"). I agree for the tails and for every stat but pass attempts and
  completions, which are 3-5 points high in every season 2024-2026 (F4). Its held-out scores are slightly flattered by perfect
  teammate-absence knowledge (F6).
- **Decisions 0040 and 0044** keep NFL props staked. That was Kylor's choice and is not mine to reopen. The honest status, though, is that
  the lane cannot act on it (F1). The props model's own gate on its card already says **NOT PASSED**, while STATUS says staked.
- **Research 33** (NFL blend gain +0.0017 ± 0.0020 on 1,032). My number is consistent: +0.0010 on 786 at the first read. I agree with it.

## 6. Seen in passing (other models)

- **NBA props:** the same arithmetic as F1 applies (weight 0.25, with a 7% Pinnacle margin in research 18), so a prop needs roughly a
  30-point gap, always CHECK. The `prop_close` gap in F3 applies to NBA too, and so does the "at most 0" STATUS text.
- **NBA props `calibrate_props`:** this is the re-centring NFL lacks. It is a template for proposal 5.

## 7. Method

- **Scripts** (all in `scripts/critique-nfl-props/`, run with `UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python -I`):
  - `q.py`: ad-hoc read-only queries on the copy.
  - `forward.py`: the forward test at first and last read, all versions and the current version. It gives the best weight on a grid
    from −0.5 to 1.0 with a game-level bootstrap (300 draws), calibration, the 5%+ disagreements, and splits by stat, by line band and
    for the CHECK zone.
  - `script_path.py`: the script-fed playbook number from `playbook_candidates`.
  - `lean.py`: log-odds fit with an under lean, model weight on top, bootstrap (200 draws). The first run had a grid bug of mine; it was
    fixed and re-run, and only the fixed numbers are reported.
  - `tails.py` and `tails_report.py`: walk-forward distribution check, 2024, 2025 and 2026, rebuilt as `props.Model` does.
- **Data:**
  - `prop_evals`: NFL, Nov 22 to Dec 2, 43,690 reads; 786 graded player-stat-games over 21 games, 587 of them on the current version
    (16 games).
  - `playbook_candidates` and `playbook_picks`/`playbook_grades`: NFL props.
  - nflverse weekly stats and injuries 2018-2026; the games file with closing lines.
- **Variants:**
  - Declared before looking: first read and last read × all versions and current version; with and without an under lean; one tail grid.
  - Descriptive splits: 11 stats, 3 line bands and the CHECK zone.
  - **With 11 stats, one or two looking good is expected by luck.** Touchdowns (weight +0.9 / +0.67, n=74) and attempts (+1.0, n=25)
    are leads, not findings.
  - Nothing was tuned.
