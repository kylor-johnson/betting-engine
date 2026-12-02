# Review of the eight model critiques (Dec 2, 2026, stage 2)

Read-only database copy taken 16:19 MT, plus ESPN's public odds for one game. Every critique's headline number was re-run (section 6).
Nothing live was changed.

## 0. First: Caleb Williams' "Questionable to Active" (Jaguars at Bears, Thursday)

**Verdict: a bug, and the +2 points for Chicago are not real news. It cannot send Bears −3 this week. It can do the same on other games.**

- **The timeline.** ESPN listed Williams Questionable Nov 26 16:02 MT (an X-ray after the Detroit win). The listing went back to Active
  Dec 2 14:32 MT ("full participant in Wednesday's practice").
- **The downgrade never counted.** The engine sized the downgrade at −2 for Chicago. It is under 2.5 points, so it never reached the model
  (`picks/playbook.py:889`). After 6 hours `apply_news` skipped it as "priced" (`:331-336`). The card line "the model counts the starter
  out instead" is false for every entry under 2.5 points.
- **The return counted in full.** It is fresh and Pinnacle hasn't moved since, so `apply_news` added +2 to Chicago's margin and +1.5 to
  the total (`:358-366`).
- **Net effect:** our number moved 2 points toward Chicago (Bears −2.3 became −4.3), though nothing about the game changed.
- **Did Pinnacle move toward Jacksonville after the downgrade?** We can't see it directly. Our first stored Pinnacle read of this game is
  Nov 30 07:02 MT, four days later.
  - What we do have points the other way. DraftKings opened Bears −2.5 (ESPN's open line) and was −3.5 at our first read. Pinnacle was −4
    from Nov 30 to Dec 2 morning.
  - So the market moved toward Chicago, not away, while Williams was listed Questionable. Nothing suggests the market ever priced him out.
  - Pinnacle's move from −4 to −3 came at 11:32 MT Dec 2. That is toward Jacksonville, but three hours *before* the Active news, so it
    isn't about Williams.
- **Can Bears −3 go out on a later read?** No.
  - **The moved-against rule.** It compares Pinnacle's first stored read (−4) with its latest (−3): 1 point against Chicago, which blocks
    it (`:1561-1575`). It would let the pick through only if Pinnacle went back to −3.5 or −4. A full practice makes that plausible.
  - **The slot rule settles it anyway.** The game's staked slot is held by Jaguars +3 (half a unit, sent 11:32 MT, before the news).
    Its tracked slot is held by Jaguars +3.5. A new pick of either kind is skipped (`:989-993`).
- **Where it can still bite this week.** Two games have both slots free:
  - **Bengals at Browns.** Burrow is Questionable (−2.3, never counted). If he goes back to Active, the engine adds +2.3 for Cincinnati at
    full size.
  - **49ers at Giants.** Mac Jones' "Active to Questionable" is being applied right now as −1.7 for San Francisco and −1.2 on the total.
    The Giants +6.5 pick it feeds is held by CHECK.
- **The fix (a bug fix).** An engine quarterback entry should count only the change from the last state that was actually counted, by the
  market or by the model. A downgrade that was never counted makes the later return worth 0. Make the card line say what the code does.
  - **Test:** replay Williams. The Nov 26 entry, a Dec 2 Active, and no Pinnacle move must add 0 to the margin and total.

## 1. For Kylor (plain English)

- **NFL spreads (staked): move to tracked, not sent; keep QB news picks staked.** On 842 games it never saw (2023-26), the model made
  the line *worse*. The picks it would have staked went 6-23. Expect a loss of about 5% of each stake.
- **NFL game totals (staked): move to tracked, not sent.** The tested weight is zero in 6 of 8 seasons, and the staked-style picks went
  22-34 in 2023-26. Its closing-line value can look good while it loses, so the closing-line review may never warn you.
- **NFL props (staked, but silent since Nov 24): call it tracked.** No money changes. At its weight it cannot reach the 4% bar.
- **College spreads and totals (staked): move to tracked, news picks still staked.** Neither beats the close: spreads +0.03, totals
  +0.12 ± 0.13. Totals only ever bet overs on low totals, a coin flip in history. The cost is small, about −0.01 to −0.02 units a pick.
- **NBA spreads, totals and props: keep tracked.** No edge in any test. Spreads can't even make a pick of their own.
- **Teasers:** not reviewed; no critique covered them.
- **Bug fixes worth making now** (they don't need your yes):
  - the Williams-type phantom news (section 0);
  - an NFL team still on its backup the week after he takes over is rated as if the starter were back. That's 11 teams, 1.2 to 3.9
    points each;
  - closing-line value: props whose line moved drop out of it (both losing staked NFL props are missing). Separately, side and total
    grades ignore Pinnacle's closing price. That follows the written method, so changing it is your call;
  - a CHECK clear that says "nothing explains the gap" in other words still clears;
  - two traps for later: next August's college opening weeks run on last season's numbers, and NBA box scores update only while NBA props
    are graded.
- **Money questions:**
  1. NFL spreads and totals back to tracked, news picks still sent? Today's Jaguars +3 (half a unit, $25) would have been tracked at $0.
  2. College spreads and totals tracked, news picks still sent? UCLA at Indiana Over 39.5 (half a unit, $12.50) would have been tracked.
  3. NFL props renamed tracked? Nothing changes in money.

  Each of these jumps a review date (NFL Jan 5, college about Jan 12), so under your hold-until-review rule each needs a decision note
  you ask for.

## 2. Per model: each finding graded

Confirmed = I re-ran it or read the code and it holds. Plausible = it fits the evidence but isn't proven. Wrong = it doesn't hold.

### NFL spread
- **F1, worse than useless 2023-26: confirmed.** `wf.py` re-run: −0.429 ± 0.143 (842 games); 2019-22 +0.025 ± 0.124. Replay
  2023-26: let-through 6-23, held 48-39. Research 34's "about 0" is wrong for 2023-26.
- **F2, live `qb_pts` ≠ training: confirmed by code.** Training (`nfl_qb.py:87-93`) marks out any game the established starter misses.
  Live, `qb_pts` is set only through `qb_out` from news entries of 2.5+ points (`playbook.py:889, 910-913`). The per-team sizes (11 teams)
  are not re-run. Bug fix.
- **F2b, a Questionable starter is never counted: confirmed** (section 0).
- **F3, ESPN tag changes counted as unpriced news: confirmed for the mechanism, plausible for the rate.**
  - The Williams and Mac Jones rows are on today's card.
  - "2 of ~10 led Pinnacle" is a small sample.
  - Requiring a reporter post is method: tuning.
- **F4, the QB-news path has never been first at Wagerhouse: plausible.** It rests on 3 clear cases. It is the right question to keep
  measuring before trusting research 34's "the edge is being first".
- **F5, CHECK doesn't sort picks: confirmed but weak.**
  - Let through 26-35 against held 113-104 pooled. The difference is inside luck, so the safe reading is "CHECK neither protects nor
    selects".
  - The `valid_clear` hole is confirmed (`playbook.py:389-400`: a word list). Bug fix.
  - "A research-agent hold has no force on a non-CHECK pick" is confirmed as how the code works. Changing it is method: tuning.
- **F6, a partly priced entry is counted by neither news nor model: confirmed by code.** `qb_out` doesn't apply decision 0051's "partly
  priced = priced" rule. Bug fix.

### NFL total
- **F1, weight 0, live rule loses: confirmed.**
  - Walk-forward weight 0 in 6 of 8 seasons (0.21 in 2022, 0.057 in 2023).
  - Live rule 69-80; 2023-26 22-34, unders 3-14.
- **F2, closing-line value flatters it: confirmed.**
  - From the opener: slope +0.212 ± 0.029. Closing-line value +0.79 ± 0.31 points while the record is 65-65.
  - Against the score: −0.24 ± 0.22.
  - This is the most useful shared finding. A closing-line review alone is not a safe alarm for these models.
- **F3, the over lean comes from shrinkage: plausible.** The mechanism is consistent; the cost isn't separable.
- **F4, team totals the same, worse prices: confirmed.** Matches research 28.
- **F5, wind under-applied: plausible, about 2 standard errors.** Changing it is tuning.
- **F6, moved-against note vs code: confirmed.** Fix the wording (a bug fix). Moving the reference point to "first priced" would
  *loosen* the rule: Bears −3 would pass it. That is tuning.
- **F6b, a QB absence can count twice in a total: confirmed by code.** `qb_out` turns the backup on from the spread entry while
  `apply_news` adds the unpriced total entry. Bug fix.

### NFL props
- **F1, can't fire at 0.15: confirmed.**
  - Since the weight change (15:51 MT Nov 24), 0 candidates reached 4%.
  - The 5 above 4% from Nov 24 are all earlier that day.
  - Research 29's "CHECK holds them" is wrong: it's the arithmetic.
- **F1b, STATUS says "at most 0 a game and 0 a week": confirmed.** Bug fix (the wording).
- **F2, little over Pinnacle: confirmed.** `forward.py` re-run: best weight +0.21, range −0.15 to +0.50. 5%+ disagreements 126-122,
  −7.2 units at the first read; 132-138, −14.5 at the last.
- **F3, closing value skips moved lines: confirmed.** `prop_close` returns no chance when the line differs (`playbook.py:1932`). Allen
  and Smith (both losses) have no closing chance in `playbook_grades`. Bug fix.
- **F4, attempts and completions run high: plausible** (not re-run). Tuning.
- **F5-F6: plausible.** Minor.

### College spread
- **F1, no information beyond the close: confirmed.** Slope +0.027 (2,525 games); 3+ point gaps 669-653. Research 29's +0.10 was
  pooled with totals.
- **F2, early-season live path ≠ tested path: confirmed by code.**
  - Live takes `season = max(...)` (`playbook.py:816`) and has no 2-game filter. The tests do (`college_script.py:157`).
  - The same `season = max` is at `:786` (NBA) and `:896` (NFL).
  - Whether NFL and NBA actually misfire depends on their row builders. Plausible there; test before their next openers. Bug fix.
- **F3, the market's QB discount looks like an edge: plausible.** Measured cost is about the vig. Proposal 4 (don't build a college QB
  input) is sound: even perfect news lifts the slope only to +0.055.
- **F4, the DraftKings opener is a look-ahead: plausible, good hygiene.** It matters for any opener test, including this review's use of
  the ESPN DraftKings opener in section 0. That is why I treat −2.5 as "some time before Nov 30", not as a dated move.
- **F5, Bovada as the close: confirmed** (`college_script.py:33`). It makes the test easier, so the verdict stands.

### College total
- **F1, weight 3-8 times too high: confirmed.** 0.120 ± 0.129 pooled; FBS against FBS 0.039 ± 0.170; 2026 0.039.
- **F2, overs on low totals: confirmed.** Below a 48.5 close: 57-54, all overs. 54.5 and up: 51-27, mostly unders, which the live lane
  rarely makes.
- **F3, "drift to the middle" is what wins: plausible at best.**
  - The no-model rule (256-197) reproduces.
  - But the critique's own joint regression gives the league-average term +0.004 ± 0.094: no more information than the model.
  - It is one of about 11 looks. I would not open a lane on it (their P3) unless you want a $0 curiosity.
- **F4, overs don't move the line: confirmed.** −0.01 on 706.
- **F5, a total staked when its side is 24 points off: plausible.** One game; the principle is sound. Tuning.
- **F6, bowl season untested: plausible.** +1.96 points over the close in history.
- **CollegeFootballData's spread sign flip on UCLA at Indiana: not checked.**

### NBA spread
- **F1, can't make a side alone: confirmed.** 334 of 334 picks that reached 3% were held by CHECK; it takes 6.76 points to clear.
- **F2, anti-informative: confirmed.** −0.115 ± 0.059; 1,083-1,162.
- **F3, the level is built in, not a typo: plausible.** Same as the NBA total's F2.
- **F4, box scores refresh only through props grading: confirmed** (`nba_props.py:497`; no scheduled job runs `nba-history`). A latent
  bug.
- **Section 5, the Jan 15 path back can't test the script on spreads: confirmed by F1's logic.**

### NBA total
- **F1, no edge: confirmed.** Slopes −0.131, −0.003 by season. Raw 3+ gap 357-408 and 348-365.
- **F2, level plus possessions: plausible.** The offensive-rebound part is untested.
- **F3, simple rules: confirmed nothing beats luck.**
- **F4, opener lead: confirmed as a line-move signal, not a bet.** +1.84 and +0.98 points our way. At the opener: 52.2% raw, 54.2%
  level-corrected, which is 1 of 16 variants. An opener lane needs your yes, since it changes the read schedule.
- **F5: the same latent bug as NBA spread F4.**

### NBA props
- **F1, nothing beyond Pinnacle: confirmed.** +0.28 ± 1.26 thousandths at 0.25 (their +0.14 ± 1.19 on an earlier copy); walk-forward
  −0.03.
- **F2-F3, teammate-out split and box-score look-ahead: plausible.** Not re-run.
- **F4, news-timed props don't test news: confirmed.** 6-12 on 18; closing-line value −0.001.
- **F6, decision 0052's numbers are wrong: confirmed.** The engine's own record is 476-483, −63.8 units, not 485-474, −36.8. The verdict
  is unchanged; correct the note.
- **F7, silent by construction: confirmed.** 0 of 2,876 candidates could reach B without a CHECK clear.

## 3. Shared findings (one fix, many models)

1. **The fixed blend weights are the problem in every sport.** Side 0.25, total 0.35, team total 0.4 and props 0.15 or 0.25 are all
   unsupported. Every model's fitted weight is about 0 or below. Most of each message's claimed edge is this pull.
   - Lowering the weights is tuning, and at honest weights almost no script-only pick could be sent.
   - So the real choice is the money switches in section 1.
2. **Picks come from a narrow band just under CHECK.** NFL sides sit 2.5-3 points off, NFL totals 3-4, college totals are low-total
   overs, and NBA sides and all props can't fire. The staked picks are a selected slice that history says is no better than the rest.
3. **Closing-line value has three flaws:**
   - side and total closes ignore Pinnacle's closing price (`playbook.py:1871-1874`). That matches the written method (CLAUDE.md:
     sides and totals graded "on the line"), so it is a method gap, not a bug. A side bet into a −125 close is credited as if it were
     −110;
   - props drop moved lines, which breaks the method's "no-vig closing chance" for props (a bug);
   - stats models can earn positive closing-line value while losing (NFL totals; NBA totals and props drift toward the model by about
     0.07-0.2).

   Fix the props gap as a bug. Pricing the side and total close is tuning. Add a results check (the slope of result against our gap) beside the closing-line review.
4. **QB news (NFL):** the phantom (section 0), the 2.5-point floor, the partly priced gap and the double count in totals all live in
   `_live_nfl`, `qb_out` and `apply_news`. One coherent fix: every QB entry is counted once, by the market, the model or the news, never
   zero times and never twice.
5. **`season = max(...)`** on all three live paths: test before each sport's next opener.
6. **Over leans** in NFL, college and NBA totals come from shrinkage toward the average and fixed levels, not information.
7. **Pinnacle can be the stale book** (Miami +1, Nov 29): a "price edge" against a lagging Pinnacle is not an edge.

## 4. Proposals, in order

| # | Proposal | Kind | Test that proves it | Decision note |
|---|---|---|---|---|
| 1 | QB entries count once (section 0, shared 4): net out reversals of uncounted changes; `qb_out` uses 0051's partly priced rule; no double count in totals; the card says what the code does | Bug fix | Unit tests: the Williams replay adds 0; a partly priced starter-out turns the backup on; spread priced + total unpriced counts once | Fix note only |
| 2 | Live `qb_pts` matches training for a backup's 2nd+ start | Bug fix (it changes numbers both ways) | Live `qb_pts` = `nfl_qb.game_values()` for the same kind of game; list each game's gap before and after | Fix note |
| 3 | Props carry a moved closing line to ours (as `team_total_close` does) | Bug fix | Re-grade: Allen and Smith get negative chances | Fix note; re-state the tracker numbers |
| 3b | Side and total grades use Pinnacle's closing price as well as its line | Tuning (the written method grades on the line) | A side into a −125 close grades below one into −110 | Yes |
| 4 | `valid_clear` rejects "nothing explains / no absence" clears | Bug fix | Titans +15's clear must fail | Fix note |
| 5 | Wording: moved-against note; STATUS "no cap"; stale config comments; decision 0052's numbers | Bug fix | Status test on the wording | Fix note |
| 6 | College live path uses the game's season and the 2-game filter; check NFL and NBA the same way | Bug fix (before Aug 2027) | Fake rows from last season only → no number | Fix note |
| 7 | NBA box scores refresh on their own each NBA pass, with a staleness warning | Bug fix (latent) | Props off → yesterday's game still read | Fix note |
| 8 | NFL spreads and totals tracked, QB news picks staked | Money switch | Done: section 2 | Yes: drift guard, jumps Jan 5 |
| 9 | College spreads and totals tracked, news picks staked | Money switch | Done | Yes: jumps the ~Jan 12 look |
| 10 | NFL props tracked (no money change) | Money switch | Done | Yes |
| 11 | A results check beside closing-line value on the Monday scorecard | Tuning (review rule) | `15_open_to_close.py` shape on graded picks | Yes |
| 12 | NBA Jan 15 path back judged on the walk-forward weight, not tracked side picks | Tuning (review rule) | Section 2, NBA spread | Yes |
| 13 | ESPN-only QB status changes need a reporter or practice post to count | Tuning | `timing.py` on 30+ events | Yes |
| 14 | Optional $0 leads: NBA opener totals; college no-model totals | Tuning / new $0 lane | Their declared pass rules | Yes; low priority |

## 5. Not settled

- Whether the 11-team `qb_pts` sizes are right (not re-run; the direction is confirmed by code).
- The CollegeFootballData sign flip on UCLA at Indiana.
- Teasers: no critique covered them.

## 6. Method

- **Database:** a copy at 16:19 MT, read-only. ESPN's public odds for event 401873100 were fetched once.
- **Re-runs:** each critique's own scripts, through `scripts/critique-review/run_patched.py`, which sends the QB value cache to scratch:
  - `nfl-spread/wf.py`, `rule.py`;
  - `nfl-total/01`, `10`, `15`;
  - `cfb-spread/wf_side.py`;
  - `cfb-total/walk.py`, `v7_naive.py`;
  - `nba-spread/pooled.py`, `live_rule.py`;
  - `nba-total/a3_bets.py`;
  - `nba-props/retest_0052.py`, `lane_numbers.py`;
  - `nfl-props/forward.py`.

  Every headline number reproduced, within bootstrap noise or one more day of data.
- **My own queries:**
  - the Jaguars at Bears line history (every book, every read) and candidate log;
  - `injury_changes` for Chicago quarterbacks;
  - NFL and NBA prop candidates at 4%+ since each weight change;
  - the staked NFL props' closing grades;
  - which games hold slots.
- **Variants:** none of my own beyond those checks. I tested no model variant, so this review adds no extra looks to the critiques'
  counts.
