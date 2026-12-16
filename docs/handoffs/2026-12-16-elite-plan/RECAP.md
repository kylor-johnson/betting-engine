# Recap of the Dec 16 elite plan, for the outside reviewer

Written Dec 16, 2026 (Mountain time), after all nine items were built, committed and pushed to `kylor-johnson/betting-engine` `main`
(76b3d95..663e981). The plan you are reading against is `PLAN.md` in this folder. Every number below comes from a decision note or a
commit named beside it; read those for the detail.

## Read this first: your review read a stale copy

Your review read GitHub `main` as of Dec 14 08:18 MT (76b3d95). The local repo was 40 commits ahead, and it was not pushed until tonight.
So the review never saw:
- research 40-42;
- decisions 0061-0067. These include quarter-Kelly teaser sizing (0062), the move test as step one back to money (0063) and a build freeze
  to about Jan 4 (0066).

That is why it counted 341 commits, 60 decisions and 39 research notes, and why it said "no Kelly". Everything is on GitHub now.
Item 0 below adds a line to the daily check so this cannot recur silently.

## How your claims held up (verified Dec 16, before any change)

| Your claim | Verdict |
|---|---|
| Walk-forward, pre-registered, leakage caught | Confirmed |
| CLV against Pinnacle's close is the scorecard | Confirmed, with a flaw: sides and totals ignored Pinnacle's closing *price*. Fixed in item 1 |
| Lead 1, underdog teaser legs 79.2% since 2018 | Confirmed by an independent recount: 2018-now 269/339 = 79.4%; 2015-now 352/447 = 78.7%. Break-even is 72.4% |
| Lead 2, NFL QB news desk | Overstated: a hypothesis with plumbing, not results. Item 4 found it had fired 6 times and gone 2-4 |
| Gap 1: NFL spread weight -0.43 ± 0.14; NFL totals weight 0 in 6 of 8 seasons | Confirmed by re-runs: -0.416 ± 0.14 on 871 games; totals 0 in 6 of 8 |
| Gap 1: live 40-38, +0.28u | Confirmed and understated: playbook picks alone were -1.3% ± 0.8 CLV after the price, worse than zero beyond luck |
| Gap 1: lanes stayed staked after failing their tests | Confirmed (0049, reversed the same day by 0054) |
| Gap 2: no grading on the closing price; no results check | Confirmed; both fixed in item 1 |
| Gap 3: `season = max(...)`, `valid_clear` word list, NBA box scores refresh only with props | All three confirmed, all latent; fixed in item 2 |
| Gap 4: clean clone fails 2 tests | Confirmed (missing data files); fixed in item 2 |
| Gap 5: process outgrew the edge, doc drift | Confirmed, plus more drift (STATUS mixed two CLV scales); items 1, 2, 7, 8 |
| Gap 6: data limits | Confirmed. Other books are read since Dec 3 (Action Network), which item 5 uses |
| Gap 7: flat staking, no Kelly, no caps | Partly wrong: teasers already used quarter Kelly (0062). Caps and correlation built in item 6 |

Also found: prop CLV dropped every prop whose closing line moved (mostly losers). The Dec 2 review proposals 2-4 had never been built.

## The plan in one paragraph

The model core does not beat the market. The tests say it adds nothing over Pinnacle's own line. The only lane with an evidenced edge is
underdog-only NFL 2-team 6-point teasers at Wagerhouse's flat -110. That edge comes from Wagerhouse's teaser pricing, not from
handicapping. So the plan:
1. makes the scoreboard honest;
2. writes the money bars down before the data arrives;
3. fixes the latent bugs;
4. puts guards on the one money lane;
5. builds staking and a hard stop in shadow;
6. shrinks the process;
7. cuts what loses.

Kylor set the money rules: no bankroll figure; a $50 unit in every sport once a lane is proven; a 20% maximum loss. That makes the
bankroll a notional 50 units, a unit 2%, and the hard stop 10 units ($500).

Kylor's binding notes:
- work the items in order;
- stop for his review after items 1 and 6;
- no push until he says so;
- correct the power calculation;
- grade teasers at the bet-time line;
- do the cuts in their own commit.

A standing rule from mid-session: **additive only.** New columns rather than overwritten values, every change proven against a database
copy, nothing working broken.

## Item by item

### Item 0: one source of truth (7f1e246)

- `CHECKS.md`, the daily check, now prints how many commits local `main` is ahead of GitHub. It is information only, never a failing check.
- The push stayed Kylor's call; he gave it tonight.

### Item 1: honest scoring and the pre-registered bars (decision 0069; e87e499, follow-up c7f99d0)

**The bars.** A lane that isn't money goes to money only when all five gates pass on picks first issued from Dec 17, 2026 00:00 MT
(`reports/gates.BARS_FROM`):
1. 95% of its graded picks have a priced-close CLV;
2. move test share ≥ 0.20, low end ≥ 0.05, on 100+ games priced after the bars;
3. CLV after the price ≥ the lane's floor with the low end > 0 (full-game lanes: 100 picks at +1.0%);
4. a results check that can veto, never pass;
5. drawdown: ≤ 5% chance of a 10-unit drawdown in a season.

**The news bar was corrected (Kylor's note 3).**
- The old "+2.4% after the price" counted Wagerhouse's margin twice. It passed a true +2.4% lane only half the time.
- New bar: mean ≥ +1.0%, low end > 0, on n = max(30, ⌈(2.84·sd/2.4)²⌉) picks. That gives ≥ 80% power at a true +2.4%.

**Scoring changes** (all in new columns; old values kept):
- **Sides and totals** are graded on Pinnacle's closing price as well as its line (`picks/closing.py`, `playbook_grades.clv_priced`). The
  no-vig chance comes from both closing prices; the fair number moves along the landing table; our line is read off it.
- **Props whose line moved** are carried to our line through the player's game distribution, instead of being dropped.
- **Teaser legs (note 4):**
  - E_bet is the priced closing chance that the teased line Kylor held covers;
  - E_close is the same for the teased closing line, which is what the history held;
  - leg CLV = E_bet - E_close;
  - a new review line fires on 30+ underdog legs when leg CLV is below 0 beyond luck and worse than -1 point.
- **One CLV scale everywhere.** STATUS's NFL line read "+2.7% on 9" from mixed scales; on one scale it is +1.5%.
- **The scorecard** has fixed columns: record, priced CLV, verdict, results check, drawdown, gates counted since Dec 17, judging date.

**What it moved** (Dec 16 copy):

| Group | Before | After |
|---|---|---|
| All playbook picks | -1.30% on 115 | -1.29% on 117 (±0.72) |
| Staked Nov 23-Dec 2 | -1.3% on 65 | -1.49% on 67 |
| NFL props (staked) | -2.08% on 2 | -6.55% on 4 (the two losers whose line moved are back) |

Cross-check: with the priced close switched off, the new code reproduces `scripts/research40/luck.py` exactly.

Follow-up c7f99d0: the back-fill was changed to write only the new column, never an existing value. Tests: `tests/test_decision_0069.py`.

### Item 2: bugs, fixtures and drift (decision 0070; 21bdc8f)

1. **Fresh clone:** `tests/conftest.py` supplies a bell-curve college table when the CollegeFootballData cache is missing. A copy with no
   `data.nosync` passes 487 of 487.
2. **CHECK clears:** more "found nothing" phrases, so the Titans +15 clear is now held. The structured field (`market_assumes`) already
   existed.
3. **Each game's own season** (`playbook.game_season`), with each model's minimum games (NBA 3, college 2). Today's 66 games came out
   identical before and after.
4. **NBA box scores** download from the NBA pass itself. `engine check` warns when they are more than 36 hours old in season.
5. **A backup QB's second and later starts:** the live script now uses the same rule as training (`established_out`). It moved 9 of 16
   NFL numbers this week by 1.9-4.5 points. Those lanes are $0, and teasers don't use the model.
6. **Wording:**
   - "at most 0" now reads "no cap";
   - the wind model's line prints its latest check;
   - decision 0052's numbers are corrected in place.

Tests: `tests/test_elite_item2.py`, `tests/test_doc_drift.py`.

### Item 3: teaser kill rules on one path (decision 0071; 0892314)

`teasers.review_events` runs four rules. Each runs in its own guard and sends a Telegram line once. Code never switches the lane
(0057).

| Rule | What fires it |
|---|---|
| (a) price | A graded 2-team 6-point ticket paid other than -110: STOP. Today all 8 graded tickets since Nov 23 paid -110 |
| (b) pooled | History plus live underdog legs, low end below 72.4%: REVIEW |
| (c) 0048 | 100 live underdog legs below 72.4%: REVIEW |
| (d) bet time | Item 1's rule: REVIEW |

Not built, said plainly in the note:
- **(e) account limiting:** nothing read-only shows it;
- **(f) the hard stop:** that is item 6.

Tests: `tests/test_elite_item3.py`.

### Item 4: the news desk (decision 0072; bd5db6a)

**The plan's premise ("0 news picks") was wrong.** The desk fired 6 times (2 NFL, 4 NBA) and went 2-4, with CLV after the price -3.8%
on 5. Nobody saw it because the news split lived only in the Telegram text.

The 9 NFL QB events:
- first in 2: both were Burrow "limited in practice", and Pinnacle was right both times;
- behind in 5;
- neither in 1;
- 1 bug: a post saying "Kyle McCord will start" was filed under Willis and read as Willis playing.

Changes:
- new columns `playbook_picks.news_edge` and `news_led`, written at issue. Old rows are back-filled from their messages, empty cells
  only. A column diff showed no stored value changed in 6 tables;
- `player_news.names_player`: a headline must name the player, or the post isn't his signal;
- a news line on the scorecard.

Tests: `tests/test_elite_item4.py`.

### Item 5: multi-book steam test, pre-registered (research 43; 06d884f)

**Question:** when FanDuel, BetMGM, bet365 and BetRivers move and Wagerhouse hasn't, is Wagerhouse's stale number worth money against
Pinnacle's priced close?

**Prior:** it fails.

**Trigger** (fixed; `scripts/research43/steam.py`):
- the US median of 3+ books moves ≥ 0.5;
- Wagerhouse is unchanged and ≥ 0.5 better in the move's direction;
- the start is ≥ 30 minutes away;
- first trigger per game and market only.

**Graded** at Wagerhouse's number on the next read, because Kylor places by hand.

**Test set:** from Dec 17 00:00 MT. Dec 3-16 was used once, for counts only: 100 triggers, about 50 a week.

**Stop:** 150 triggers or Feb 15, 2027.
- Fewer than 60 by Feb 15: too rare, dropped.
- 60-149 by Feb 15: continue to 150 or Apr 20.

**One look.** `--final` refuses to run before the stop. No re-cuts.

**Pass:** average > 0 with the low end > 0. That earns only a $0 lane.

**Expected look:** around Jan 7. Cite hash 06d884f in the result note.

### Item 6: quarter-Kelly staking, in shadow (decision 0073; fdc561d)

**The rules.** `src/engine/picks/staking.py` writes each new pick's would-be stake to a new table, `shadow_stakes`. It never touches a
live row.
- **Stake** = min(grade cap, ¼ Kelly × 50 units). The edge is the **lane's low end** of priced CLV, not the pick's claimed edge. The
  stake is rounded down to a half unit.
- **Caps:**
  - 1 unit a game, across every market and teaser leg;
  - 3 a day and 8 a week;
  - a shared cause (the same news event, or the same game's script) counts as one exposure, and a second bet on it goes at half size.
- **Hard stop:** -10 units since Dec 17, across all lanes.
- **Lane pause:** -5 units within a new money lane's first 50 picks.

**Dry run from Dec 1** (copy):
- the 3 teaser tickets get 1 unit, as they did live;
- all 64 model picks get $0, because every model lane's low end is -2.0% to -2.7%.

**Simulation** (20,000 seasons, at the pessimistic 75.1% leg rate and 1 unit): the hard-stop chance is 0.1% on 12 tickets, 1.7% on 30,
6.2% on 60. That matches 0062.

Real money is still governed by 0041, 0062 and the NFL 10-unit stop until Kylor switches the shadow rules on.

Tests: `tests/test_elite_item6.py`.

### Item 7: a smaller process (decision 0074; 6efd5ff)

**Fixed review dates.** A lane's state changes only on Jan 5, Feb 15, Apr 20 or Sep 1, when a stop or kill rule trips, or for a bug.
First looks:
- NFL team totals and the news desk: Jan 5;
- NFL sides and totals, college, NBA full-game, NFL props and teasers: Feb 15;
- NBA props: Apr 20.

Every first look moved later or stayed put; none moved earlier. The rolling 28-day re-looks and the pick-count triggers are gone.

**Scorecard and pages:**
- every scorecard line ends with its review dates;
- PLAYBOOK-RECORD dropped its mixed-scale "as stored" column.

**Charter:**
- Money points at the five gates;
- the $50 unit applies once a sport's lane passes;
- the maximum loss is 10 of 50 units;
- drift guard 7 is rewritten around the fixed dates;
- new guard 8: research only as a committed pre-registration against a gate, and no new lanes before Feb 15 except research 43 and
  research 42's test W.

Kept, against the plan's letter, with the reason in the note: STATUS's record column and PLAYBOOK-RECORD's results table.

Tests: `tests/test_elite_item7.py`.

### Item 8: cuts (decision 0068; 663e981, its own commit)

All of these were $0 lanes; no money changed. `git revert 663e981` undoes every cut, and each has its own switch back.

| Cut | How | Why |
|---|---|---|
| L1 paper lane (Wagerhouse trailing Pinnacle) | `models.paper_lanes.l1: false` | -1.6% to -2.9% after the price, beyond luck, in every sport |
| D1b paper lane (NFL halves, team totals) | `models.paper_lanes.d1b: false` | -2.0% (-2.8 to -1.1) |
| NBA news-timed props | `playbook.news_props.enabled: false` | Pinnacle prices NBA news in about 10 minutes |
| College team totals as picks | new `College.off_markets: [team_total]`; graded C, still priced and logged | Lose at -115/-125. T1 kept as the path back |
| Props as picks | new `props_issue: false`; still priced and logged | Move test 0.02 NFL, 0.05 NBA, against 0.20 |
| Monday weight learning | new `playbook.freeze_weights: true` | A moving benchmark isn't one. The one learned weight (NBA team totals 0.0) is kept, not reset |

Two deviations from the plan:
- **Props were not switched off with `sports.<S>.props: false`.** That would also stop prop candidates being logged, which blinds the
  move test. A separate issue switch was added instead.
- **CHECK runs on $0 lanes were not cut.** No clean switch exists, and an unresearched CHECK pick is held as C, so cutting them would
  change which tracked picks are issued.

**Proof.** The old and new config ran through the same code on two copies of the database, with the last 3 days removed and re-run at
the same moment:
- the only pick difference is one $0 college team total;
- L1's 6 paper picks are gone;
- F1, T1 and every logged candidate are identical;
- the cut lanes' history stays on their pages.

Tests: `tests/test_elite_item8.py`.

## State at 663e981

- **Tests:** 515 pass. `engine check`: all 14 checks pass.
- **Real money:** NFL underdog-only 2-team 6-point teasers, 1 unit ($50) a ticket, at -110 only. Nothing else.
- **$0 and graded:** sides, totals and team totals in NFL, NBA and college football (college team totals priced but not issued); the
  news desk; F1 and T1 paper lanes; college openers.
- **Logged only:** props (for the move test), college basketball (research 42 test W), the steam test, shadow stakes.

## What's open, and when

| Date | What | Kill or pass |
|---|---|---|
| ~Jan 7 | Steam test final look (150 triggers) | §2 of PLAN.md and research 43 |
| Jan 5 | News desk timing look; NFL team totals | Behind ≥ first: park the desk as a log |
| Feb 15 | Most lanes' first look under the five gates; teasers re-checked | Expected: no model lane passes |
| Apr 20 | NBA props | Same |
| ~mid-2027 | 100 live underdog teaser legs | 0048 and 0071 rules |

Known limits, not fixed:
- Wagerhouse account limiting can't be detected read-only.
- Wagerhouse's prop prices can't be read, so no prop lane can pass gate 3.
- The model core shows no signal beyond Pinnacle. The move test is ≤ 0.07 everywhere against a bar of 0.20.

## How to verify

```
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run pytest -q        # 515 pass
uv run engine check                                          # 14 pass
uv run engine scorecard                                      # lane lines, gates since Dec 17, review dates, shadow line
uv run python scripts/research43/steam.py <db copy> --count-only   # trigger counts only; --final refuses until the stop rule
git show 663e981 --stat                                      # the cuts alone
```

To red-team this work, the places most likely to hide a mistake are:
1. the priced-close carry in `picks/closing.py`, especially props at yardage lines;
2. E_bet versus E_close on legs that closed outside +1.5 to +2.5;
3. the shared-cause grouping in `staking.apply_caps`.
