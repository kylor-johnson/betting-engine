# 0069: The pre-registered "safe to bet" bars, and grading on Pinnacle's closing price

Date: 2026-12-16, MT. Replaces: the "+2.4% after the price" news bar in 0056 and the POV (it counted Wagerhouse's margin twice);
the scorecard's lane line from 0063 (now fixed columns, below). Adds to 0063's path back to money; does not replace it.
Source: `docs/handoffs/2026-12-16-elite-plan/PLAN.md` §2 and item 1. Kylor approved that plan on Dec 16 with five notes. His approval is
the "yes" for this build during 0066's freeze: nothing here changes a pick, a stake, a lane state or a threshold.

## The bars (signed before any pick they count was issued)

A lane that is not real money today goes to money only when **all five gates** pass on picks first issued on or after
**Dec 17, 2026, 00:00 MT** (`reports/gates.BARS_FROM`), then only with a decision note and Kylor's yes on a fixed review date:

1. **Scoring:** at least 95% of the lane's graded picks have a closing-line value on Pinnacle's priced close (below).
2. **Move test:** the close agrees with at least 0.20 of the model's disagreement, with the low end at least 0.05, on 100+ games first
   priced after the bars (every market in the lane).
3. **Money:** closing-line value after Wagerhouse's price at or above the lane's floor, with the low end above 0, on its minimum sample.
   Full-game lanes: 100 picks at a +1.0% floor. A true +1.0% edge passes about half the time, +1.5% about 92%, +2.0% almost always.
   Props: 300 at 0, once Wagerhouse's prop prices can be read.
4. **Results:** wins and units not below what the close expected by more than two standard deviations. A veto, never a pass.
5. **Drawdown:** simulated at the proposed stake when a lane is put forward: at most a 5% chance of a 10-unit drawdown in a season.
   Live: a new money lane pauses at -5 units in its first 50 picks; the hard stop is -10 units ($500) across all lanes (built in item 6).

**News desk bar** (corrected after Kylor's note 3): mean closing-line value after the price at least +1.0% and its low end above 0, on
n = max(30, ⌈(2.84 · sd / 2.4)²⌉) news picks, with sd measured on the first 30 (30 picks at sd 3.5, 36 at sd 5, 51 at sd 6). That gives at
least 80% power against a true +2.4%. The old bar passed a true +2.4% lane only half the time.

Lane by lane, with what kills each, the table is in the plan's §2. The charter points there instead of restating it.

## The scoring change (elite plan item 1)

- **Sides and totals** are graded on Pinnacle's closing price as well as its line (`picks/closing.py`). Take the no-vig chance from both
  closing prices; move the fair number along the landing table until that chance sits at the closing line; read our line off the same
  table. The result goes in a new column, `playbook_grades.clv_priced`, already after the price; `clv_chance` is kept for history.
  Before this, a bet into a -125 close counted as if the close were -110.
- **Props whose Pinnacle line moved** now get a closing chance (the Dec 2 review's proposal 3). Use the player-games near the closing
  line, or, when fewer than 100 sit there (yardage), every game within half to one and a half times the line, scaled to it (at least
  60). No table means no chance, never a guess. The same carry applies to the props paper record.
- **Teaser legs** (Kylor's note 4): each graded leg gets E_bet, the priced closing chance that the teased line he held covers, and
  E_close, the same for the closing line teased (what the 2015-2026 history held). Leg CLV = E_bet - E_close. The scorecard shows:
  - live legs won;
  - average E_bet and E_close, each with its luck range;
  - the history at closing lines;
  - legs that closed outside +1.5 to +2.5, counted separately.
- **New teaser review trigger:** on 30+ graded underdog legs, one Telegram review line when the average leg CLV is below 0 beyond luck
  and worse than -1 point. Only the difference is judged, never E_bet alone: the table under both runs low for these legs. Fitted on
  2015-2022, it expected 75.5% of 2023+ closing-line underdog legs to cover; 79.8% did. The same bias sits on both sides of a difference.
- **Back-fill:** every graded pick is re-priced on the next grading run (`playbook.reprice_grades`, `teasers.expect_legs`). Both fill
  only empty values.
- **One scale everywhere:** STATUS's lane record, the playbook record line, the tracker table and both picks pages now read the one-scale
  number. STATUS's NFL line had read "+2.7% on 9" from mixed scales; on one scale it is +1.5% on 9.
- **Scorecard lane line, fixed order:**
  - record;
  - closing-line value after the price on the priced close;
  - verdict;
  - results check (wins and units against what the close expected);
  - drawdown from the peak;
  - the gates counted since Dec 17;
  - judging date.

## What it moved (Dec 16 copy of the database)

| Group | Before | After |
|---|---|---|
| All playbook picks | -1.30% on 115 | -1.29% on 117 (±0.72) |
| Staked Nov 23-Dec 2 | -1.3% on 65 | -1.49% on 67 (±0.91) |
| College sides | -0.90% | -0.54% |
| NBA sides | -0.34% | +0.14% |
| NFL sides | -0.90% | -0.50% |
| NFL totals | -1.29% | -0.88% |
| NFL props (staked) | -2.08% on 2 | -6.55% on 4 |

The two props added back are the two losers whose line moved (the Dec 2 review predicted both negative: -4.3% and -17.7%).

Props paper suggestions, moved closes carried:
- NFL -2.64% ± 0.32 on 987 (312 carried);
- NBA -2.89% ± 0.17 on 2,042 (217 carried).

Cross-check: with the priced close switched off, the new code reproduces `scripts/research40/luck.py` exactly (-1.61% on 67 staked, 33.4
wins expected, ±8.1).

Tests: `tests/test_decision_0069.py`.
