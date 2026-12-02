# Critique: NBA player props (`nba-props`), Dec 2, 2026

Independent review: code read line by line, every number below re-run from a read-only copy of `engine.duckdb` (taken 14:44 MT Dec 2)
and from the ESPN box scores on disk. Nothing live was changed. Scripts: `scripts/critique-nba-props/`.

## 1. Verdict

- **No edge over the market.** On 2,495 graded props (69 games), the model adds nothing measurable to Pinnacle, and at any weight the data
  allows (0 to about 0.45), it could never clear Pinnacle's prop price, let alone Wagerhouse's Bet Builder.
- **Keep it tracked, not sent.** Decision 0052's call is right; a few of its numbers are not (finding 6).
- **Very sure** it cannot beat the price as built; **fairly sure** of the exact weight (somewhere 0 to 0.15, noise either way).

## 2. Findings, worst first

### F1. The model has no usable information beyond Pinnacle (method)

| Test (graded NBA props, first read, Nov 22 to Dec 1) | n | Pinnacle log loss | Model | Live 0.25 blend | Best weight |
|---|---|---|---|---|---|
| One row per player, stat and game | 2,495 | 0.6842 | 0.6960 | 0.6840 | 0.15 (90% range 0.00 to 0.48) |
| One row per player, stat, game and **line** (decision 0052's count) | 2,796 | 0.6844 | 0.7017 | 0.6851 | 0.03 |
| Same, last read before tip | 2,796 | 0.6846 | 0.7018 | 0.6856 | 0.00 |
| What the lane actually blends (re-centred, game-script-scaled chance in `playbook_candidates`) | 2,144 | 0.6839 | 0.6972 | 0.6847 | 0.01 |
| Walk-forward: weight refitted each day on earlier days only | 1,921 | 0.6835 | 0.6950 | 0.6839 (re-centred, live path) | refit 0.12 to 0.27; scored 0.6836 |

Lower log loss is better.

- Live 0.25 blend against Pinnacle alone, one row per prop: **+0.14 ± 1.19** thousandths of log loss (bootstrap clustered by game). That is
  a tie: the model neither helps nor hurts measurably.
- Walk-forward stacking (a fitted intercept, Pinnacle slope and model slope) also ties: −0.21 thousandths.
- **Why no weight can work:**
  - Pinnacle's NBA prop margin is about 7% (research 18), so a bet needs about 3.5 points of win chance beyond Pinnacle's fair price plus the 4% edge bar.
  - At the most optimistic weight (0.15), that takes a 50-point gap between the model and Pinnacle. 75 of 2,495 props had a gap of even 20 points.
- **The tracked disagreements lost:**
  - Every 5%+ gap, frozen at first sight (`prop_paper_picks`), went **476-483, −63.8 units** at the price shown: −6.6% a bet, luck ±3.2%. It claimed an 8.9% edge.
  - 10%+ gaps did worse: 128-138, −10.5% a bet.
- **Cost:** none in money since Nov 25 (no sent picks; see F7). The five sent picks (Nov 23-24, at the old 0.5 weight) went 3-2, +0.7
  units, closing-line value −2.3 to −3.5% each. Pinnacle never moved on any of them, so all of that is the price paid.

**One faint signal, not bettable.** Pinnacle drifts toward the model between our first and last read.
- The slope of Pinnacle's move on the model's gap is **+0.066 ± 0.006** (same line, 3,256 props). This survives a control for Pinnacle's
  first price simply settling back toward 49%; that control's own slope is +0.085.
- A 10-point gap earns about 0.7 points of chance by the close, against a 3.5-point margin.
- The standard error is not clustered by game, so the real one is probably two to three times larger.

### F2. When a teammate is out, the minutes go to the wrong players (method)

The model hands a missing regular's minutes to every teammate in proportion to his minutes (`nba_props.py:104-120`, `:173`). It fits that
term separately per stat (`fit`, `:196-212`). In the live fit (`data.nosync/models/nba_props_2027.json`):

- **Minutes term (r_min):** 0.25 for points and pts+reb+ast, 0 for rebounds, assists and threes. So the same player gets more minutes in
  his points projection than in his rebounds projection.
- **Usage term (r_use, more production per minute):** 0.25 for assists only.

What the box scores say (fit on 2023-24 and 2024-25, checked on 2025-26 and 2026-27, the two seasons the fit never saw):

| Who | Extra minutes per unit of vacated share (r_min) | n (checked seasons) |
|---|---|---|
| Starters (28+ minutes) | **−0.017 ± 0.008**: they get none | 7,101 |
| 15-28 minute players | **+0.145 ± 0.009** (+0.233 in the fit seasons) | 11,805 |
| Only one regular out (all players) | −0.034 ± 0.020: no redistribution at all | 9,430 |
| Two or more out | +0.077 ± 0.006 | 9,476 |

Production per minute does rise when shots are vacated. This is checked on the unseen seasons, against what the live model uses:

| Stat | Rise per unit of vacated usage share | Live r_use |
|---|---|---|
| Points | +0.113 ± 0.011 | 0 |
| Assists | +0.182 ± 0.020 | 0.25 |
| Threes | +0.161 ± 0.045 | 0 |
| Rebounds | +0.038 ± 0.013 | 0 |

- The 0.25 minutes term on points is standing in for a per-minute effect, applied to the wrong players.
- **Example:** Nikola Jokic pts+reb+ast over 48.5 on Nov 30 was raised **+21%** because five teammates were out. A starter at his minutes
  ceiling gets almost no extra minutes from that, only some per-minute lift.
- **Cost:** not measurable against Pinnacle. Props with a teammate-out note are 434 props: best weight 0.11, gain −0.09 ± 2.86 thousandths.
  Their tracked 5%+ disagreements went 104-118, −28.8 units, −13% a bet (luck ±6.7%).

### F3. The history test gave the teammate-out terms better inputs than live ever has (method; a look-ahead in the backtest)

- In history, "out" means a regular with no minutes in the box score (`history`, `:142-144`). That counts late scratches and coach's
  decisions known only at or after tip.
- Live, "out" means Out or Doubtful on the reporter relay, the official report or ESPN at the read (`NbaInjuries`, `:280-316`).
- On the 138 team-games with graded props this season, the live list at the **last read before tip** compared with the box-score rule:
  - **65** matched;
  - **74** were out by the box score but not in the live list (Joel Embiid Nov 25, Damian Lillard Dec 1, Kyrie Irving Nov 27, Josh Hart Dec 1);
  - **42** were in the live list but are not counted by the box rule (mostly longer absences that the three-game regular rule has already dropped).
- The live list itself is accurate: 2 of 126 listed players played (Zion Williamson 38 minutes Nov 30, Anthony Black 19 minutes Nov 29).
  It is incomplete when the read happens; hourly reads are often hours before tip.
- So research 08's "news" gain (for example points Brier 0.2414 → 0.2378 on touched games) was measured with knowledge of who sat that
  the live model only has about half of.
- Research 18 called this leak small; on this evidence it is not.

### F4. The news-timed props test does not test the news (method: the code does what its docstring says, not what the idea needs)

- The idea (research 18, decision 0025): a regular is ruled out, the model moves his minutes and shots to teammates, Pinnacle hasn't
  moved yet, so bet the **teammates' overs**.
- The code (`news_props.py:115-141`) logs any prop with an "out:" note whose re-centred chance beats Pinnacle by 4%, on either side.
  It never asks whether the news is what created the gap.
- Result: **11 of the 18** news picks are **unders** (Derrick White, Jayson Tatum, Payton Pritchard, Stephon Castle, De'Aaron Fox and
  others), driven by the model's general disagreement with Pinnacle. The news note moved those projections only +2% to +7%.
- **Record: 6-12. Closing-line value −0.1 points on 18. Pinnacle had moved toward us before we logged: 0.0 on 16.**
  - 13 of 18 had exactly 0 closing-line value. Pinnacle did not touch the line in 6 or 9 later reads.
  - 3 picks were logged 8 minutes before tip, so there was no later read at all.
- Most picks fired "2 minutes after the news". That is the first time our injury reader logged the status, not when it was announced
  (`first_out_signal`, `:49-83`).
- Research 35 found Pinnacle prices NBA absences within minutes on spreads. The props data agrees: there is no window here.

### F5. The lean to unders comes from which players get props, not from the model's middle outcome (method)

- Live, the model's average projection is unbiased: actual minus projection is +0.17 points, +0.15 assists, −0.03 rebounds, −0.01 threes,
  +0.11 pts+reb+ast.
- Its middle outcome sits below Pinnacle's line: −0.68 on points, −1.27 on pts+reb+ast. Outcomes went over that middle outcome 54.3%
  (points, n=766) and 55.2% (pts+reb+ast, n=297).
- In the box scores for the same season (2026-27, unseen by the live fit), starters' middle outcomes are well placed: 50.3% over on points
  (n=2,055), 49.4% on pts+reb+ast.
- The difference is the players Pinnacle chooses to post. Prop players beat their recent minutes by **+0.51 ± 0.18** minutes (+1.16 with a
  teammate-out note); all eligible players since Nov 22 beat theirs by +0.11 ± 0.16. Pinnacle is pricing role changes the model cannot see.
- Re-centring (decision 0025, `calibrate.py`) fixes the average: the lane's chance averages 48.8% over, against Pinnacle 49.1% and 47.7%
  actual. It adds no information (best weight 0.01 on the lane's own number). It patches the symptom, not the cause.

### F6. Decision 0052's evidence is partly misstated (record keeping)

- **The tracked disagreements:** 0052 says 959 went **485-474, −36.8 units**. The engine's own `props.paper_record` on the same 959
  says **476-483, −63.8 units**, and my independent grading agrees. The verdict is the same, but the loss was almost twice as large.
  0052's "12.4% claimed edge" is 8.9% in the table. The script behind 0052 was not committed, so I could not find the difference.
- **"Best weight about 5%"** depends on how props are counted:
  - per line (2,796): 0.03;
  - per prop (2,495): 0.15, with a 90% range of 0 to 0.48.
  - "0.25 predicts worse than Pinnacle alone" holds per line (0.6851 against 0.6844). Per prop it is a tie (+0.14 ± 1.19 thousandths).
- **"2,796 against the 300-pick yardstick"** overstates the evidence. The props come from 69 games over 10 days, and props in one game
  move together. The clustered error on the blend's gain (±1.2 thousandths) is as large as any edge a props model could plausibly have.

### F7. While "staked" at weight 0.25, the lane could not issue a pick without a CHECK clear (method, an interaction of two settings)

- At weight 0.25 a prop needs about a 24 to 30 point gap to show a 4% edge. A 15-point gap already triggers CHECK
  (`playbook.py:577`, `check_points.prop 0.15`).
- Since Nov 25: **2,852** candidate rows. 6 reached a 4% edge, and **0** of those were under the CHECK line. All B grades in the lane's
  history are from Nov 23-24 at weight 0.5.
- So the lane's money record is those five picks. From Nov 25 to Dec 2 the lane was silent by construction, not losing.
- No cost; worth knowing when the lane is described as "failing".

## 3. What holds up (checked, no need to re-check)

- **Vig removal:** `odds/math.py:29` is proportional. Checked by hand on Donovan Mitchell pts+reb+ast 36.5: −122/−108 → 0.5142/0.4858, as stored.
- **The blend, edge, limit and grading**, checked by hand on Mitchell under 36.5 (Nov 23) and Ausar Thompson over 4.5 assists (Nov 24):
  - **Blend and edge:** 0.4838 + 0.5 × (0.6303 − 0.4838) = 0.557, against 0.517 needed at −107, gives +4.0%, matching the message.
  - **Price/handicap split:** "−3.3% from the price, +7.3% from our handicap" in the message is correct.
  - **Limit price:** −116.
  - **Profit:** graded at the limit price (0.5 × 100/117 = +0.427 units for Mitchell).
  - **Closing-line value:** Pinnacle's no-vig close minus the chance the price needed (−0.0334). This always includes the price, so a prop
    Pinnacle never moves shows about −3%.
- **No look-ahead in the live record.** Box scores load only when a game is final (`nba_data.py:121`). The model is built from games
  already on disk. Every back-to-back was flagged on the morning's first reads: 246 of 246.
- **Training discipline:** the live parameters are fitted on seasons before 2026-27 and frozen (`load_params`). The outcome distribution
  uses only earlier seasons. The re-centring live uses only props already graded.
- **Grading:** a player with no minutes is void; pushes are skipped; candidate outcomes are a went-over flag (`playbook.py:1078`).
- **Projections are unbiased** on live props (F5). History on 2026-27 runs about 0.8 points high on points for all players, but about right
  for starters, who are the prop players.
- **Out lists name the right team.** I checked the unusual names in the news picks: Paul George BOS, DeMar DeRozan DEN and Kasparas
  Jakucionis MIL are all on those teams in this season's box scores.

## 4. Proposals

| # | Proposal | Kind | Test that would prove it | Run? |
|---|---|---|---|---|
| P1 | Correct decision 0052's numbers (476-483, −63.8 units; weight 0.03 per line, 0.15 per prop; 69 games) and commit the script behind it | Record fix | n/a | Numbers re-run here |
| P2 | News-timed props: log only the side the news pushes (teammates' overs, or the player's own under if his role shrinks), and only when the change the news makes to the chance (with news minus without) is 4+ points by itself | Method (changes what the test is; needs Kylor's yes) | Same pass bar (closing-line value above +4 on 100). Expect very few picks; the Pinnacle-moves-first evidence (F4, research 35) says it will likely fail | Not run (too few cases to replay: 18) |
| P3 | Teammate-out terms by role: no extra minutes for starters; 15-28 minute players absorb about 0.15 to 0.23; one minutes term shared by every stat; a per-minute term per stat (about 0.11 points, 0.18 assists, 0.16 threes, 0.04 rebounds) | Tuning (needs Kylor's yes) | Walk-forward squared error on 2025-26 and 2026-27 against the current model, then the blend weight on live props it never saw. Pass only if the weight is above 0 by 2 standard errors clustered by game | Components measured (F2); not run end to end |
| P4 | Refit the teammate-out terms on the live out lists the engine now stores (each prop's note, plus the official report since Nov 22), not on box-score absences | Method (removes F3's look-ahead) | After about 60 days of stored lists: the history-style Brier gain recomputed with live lists only | Not run (needs the data to accumulate) |
| P5 | A concrete way back for the lane: daily walk-forward blend, gain above 0 by 2 game-clustered standard errors on 200+ games, **and** enough props with an edge over the price at that weight to matter | Lane rule (decision note) | As stated; today the gain is −0.03 ± about 1 thousandths on 69 games | Run on today's data: fails |

My honest read on P3 and P4: they would make the model a better box-score model. Nothing in F1 or F5 suggests they would get it near
Pinnacle, which already sees role changes, news and its own customers' money.

## 5. Where I disagree with earlier research or decisions

- **Decision 0052:** agree with the call (tracked, not sent). Disagree with three numbers (F6): the record, the "about 5%" weight
  (it depends on how props are counted) and how much 2,796 props prove (69 games).
- **Research 08:**
  - "The injury and minutes terms add a little": measured with perfect knowledge of who sat (F3), and the proportional split is wrong for
    starters (F2).
  - "The Under lean comes from the shape of the distribution": not on the evidence. History places starters' middle outcomes correctly.
    The lean comes from the props Pinnacle posts (F5).
- **Research 18 and decision 0025 on news-timed props** ("the thin prop market does not pass news through quickly"): no support live (F4).
  I agree with research 35 that Pinnacle is faster than our relay. Pinnacle's prop prices did not move after our news picks because they
  were already set.
- **Decision 0025's re-centring:** it does what it says (it removes the average lean). Its premise, that fixing the lean would expose
  value, does not hold: after re-centring the best weight is 0.01.
- **Research 24b** (NBA best weight 0.15-0.20 on 574 props): consistent with my per-prop 0.15 at the time. The decline since is the sample
  growing, not the model changing much: version pad49988a's per-prop best weight is 0.09.

## 6. Seen in passing (other models)

- `nfl-props`: at weight 0.15, a 4% edge needs about a 40-point gap, but CHECK fires at 15. As with NBA (F7), NFL props can only reach B
  through a CHECK clear.
- All props lanes: prop closing-line value includes the price paid (decision 0036), so a prop Pinnacle never moves reads about −2 to −3.5%.
  The −1.5% review line is a harsh bar by design; worth saying on the scorecard.
- `nba-total` / `nba-spread`: the live out list catches about half the absences by the last read before tip (F3). Any NBA who's-out input
  tested on box-score absences (research 36) has the same optimism.

## 7. Method

- **Data:**
  - a read-only copy of `engine.duckdb` (14:44 MT Dec 2): `prop_evals` NBA, 38,582 rows, 34,172 graded, Nov 22 21:32 to Dec 2 21:32 UTC,
    two model versions; `playbook_candidates`, `playbook_picks`/`playbook_grades`, `prop_paper_picks`, `news_prop_picks`, `alerts_sent`;
  - ESPN box scores on disk: 4,269 games, Oct 24 2023 to Dec 1 2026, 89,036 player-game records.
- **Scripts** (all in `scripts/critique-nba-props/`, run with `UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python <script> <db copy>`):
  - `retest_0052.py`: fixed weights two ways, game-clustered bootstrap, daily walk-forward (weight, stacking, live re-centred path),
    17 subsets, Pinnacle-move slopes, flat 5%+ bets.
  - `lane_numbers.py`: the lane's own blended chance, the settling-back control, the tracked disagreements graded, the CHECK interaction,
    every news pick.
  - `history_checks.py`: middle-outcome placement on 2026-27; teammate-out minutes and per-minute terms (fit 2024+2025, check 2026+2027);
    live out lists against box scores; prop players' minutes against the pool.
  - `b2b_staleness.py`: back-to-back flags against box scores.
  - `missed_outs.py`: live out lists against box-score absences, both ways.
- **How many variants:**
  - 5 ways of scoring the blend (per prop, per line first, per line last, lane's own number, walk-forward with 4 schemes);
  - **29 subset looks for an edge** (17 in the re-test, 12 breakdowns of the tracked disagreements). The best-looking were rebounds (best
    weight 0.33, gain +1.07 ± 1.75; tracked 97-82, +1.4% a bet, luck ±7.5%). One of 29 looking like that is expected by chance; none is
    a finding.
  - The history checks (H1 to H5) were declared in each script's docstring before running.
- **Limits:**
  - There are no free historical NBA prop lines, so the verdict against the market rests on 10 days and 69 games. History can test the
    model's pieces, not an edge.
  - Bootstrap errors cluster by game. The Pinnacle-move slope errors do not, and are understated.
