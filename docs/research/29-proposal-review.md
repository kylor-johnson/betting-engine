# 29. Independent review of the six proposed lane changes (Mon Nov 30, 2026)

Handoff: `docs/handoffs/2026-11-30-proposal-review.md`. Review only: nothing in `src/`, `ops/`, `config.yaml`, `adjustments.yaml`,
`CHARTER.md` or `PLAYBOOK.md` changed, and I took no lock. Scripts: `scripts/research29/`. Data: a copy of `engine.duckdb` taken Nov 30 at
about 3:50 pm MT.

## What to do (read this on your phone)

**Say yes to four, yes with a change to two, and none of them is a plain stop.** Every paused lane keeps running as a tracked pick, graded
every day, with a written test that turns it back on.

| # | Proposal | My call | In one line |
|---|---|---|---|
| 1 | NFL spreads/totals/team totals: track, don't send | **Change** | Track the model's NFL full-game picks. Still send an NFL full-game pick when sourced news (a starting QB out) is what makes it. The code already does this for college. |
| 2 | College team totals: track, don't send | **Accept, and track a fix beside it** | At Wagerhouse's real price they only break even. One fix looks promising (correct the model's scoring level each week), but it isn't proven, so track it. |
| 3 | NBA spreads/totals/team totals: track, don't send | **Accept** | I tried three fixes. None works on games they never saw. The model sits too high this season, and correcting that leaves no edge at all. |
| 4 | A news number the agent marked Pass can't make a staked pick | **Accept** | Cheap: 1 pick in 7 days. It matters more once NFL relies on news picks (item 1). |
| 5 | Closing-line value after the price, one scale | **Accept** | Reporting only. |
| 6 | Daily check for a staked lane issuing only $0 picks | **Accept, worded tighter** | Fire when a staked lane's last 2 picks or tickets were both $0, not "nothing for days". |

**The part you need to know before saying yes: the engine gets quiet, and NBA goes almost silent.** The handoff says NFL would keep props
and NBA would keep props. In practice, **neither props lane has sent a pick since Nov 24**. Every prop with a 4%+ edge since then
disagreed with Pinnacle by 15+ points of chance, so it was held as CHECK. What Telegram would carry next week:

| Sport | Last 7 days (sent) | Next week, if you say yes to my version |
|---|---|---|
| NFL | 12 picks + 4 teaser tickets | Teaser tickets (about 1 to 4) + 0 to 2 news picks (the Watson-out entry today is the kind) |
| College | 44 picks | About 4: only 11 games are posted for championship week (69 last week). Bowls bring more from mid-December |
| NBA | 17 picks | **About 0.** Props are held by CHECK, and NBA news sizes are not measured, so no news path. The 9am recap still lists every tracked NBA pick |

That is the honest cost. These lanes either lost on every season the model never saw (NFL, NBA) or break even at the price you actually
get (college team totals). Quiet is cheaper than sending them. Nothing is deleted: each paused lane keeps issuing and grading picks at $0,
and section 4 says exactly what turns it back on.

The teaser bug fix (84e2e95) landed at 2:57 pm MT. Today's Rams +7.5 / Bengals −1.5 ticket went out at 12:02 pm MT, before the fix, so
it is still marked "PAPER, DO NOT BET". Resending it is your call.

---

## 1. Each proposal: the case against, my opinion, the evidence

Sources: live picks in `playbook_picks` + `playbook_grades` + `teaser_tickets`; candidates in `playbook_candidates`; the one-scale
closing-line value from research 28 §1; history from `scripts/research29/fixes.py` (section 2).

### Proposal 1: NFL spreads, totals and team totals: track, don't send

**The best case against it.**
- The NFL is the sport the playbook was built around (PLAYBOOK §5: "the full method above").
- It is the only sport whose live closing-line value is *positive* after the price: +1.0% (±1.8), 7 of 10 beat the close (research 28).
  Live record 7-5, +0.86 units. Stopping it means stopping the one lane the close currently likes.
- Research 28's story for why history is negative ("its big gaps are mostly news it cannot see") suggests a fix, not a stop. Feed the news in
  and the script might be fine.

**Why I still say track the model's picks.**
- The live NFL positives came mostly from Wagerhouse's price, not the handicap. The best closing-line value was on Cowboys team total
  under 29.5 (+4.2% price part, +1.5% handicap) and Bengals team total under 30 (+2.0% price part). The charter says a price gap alone is
  never a reason. Ten picks can't outweigh 2,826 team-games of history.
- **The "news it cannot see" story is wrong for history, and that matters.** In history the NFL script *does* know who started: its
  `backup_qb` input is built from the real starter (`src/engine/models/script.py:159`). I re-ran it on games where both teams started
  their usual quarterback. It still lost: weight −0.11 (±0.09), live rule 73-93 (44.0%). So the script isn't missing news. It has no edge
  over the closing number in this era.
- The playbook itself has this rule (§4): "a principle whose picks lose against the closing number is cut to zero weight." History has
  done that test thousands of times over.

**My change: send NFL full-game picks only when news makes them.** In `config.yaml` that is `NFL: full_game: paper, news_picks: true`.
The code already supports it (`playbook._paper_or_staked`, `is_news_pick`): the pick goes out only when sourced news that Pinnacle hasn't
priced is what takes it over the minimum edge. The news sizes are measured: a starting QB out moves the line 2.5 to 2.7 points
(research 14). It is untested as a pick rule (no timed news in history), so it is your choice, like decision 0035, not a result. It needs
proposal 4, or one news number the agent doesn't trust can make a pick (Oklahoma City −13 was exactly that).

- **What it costs you:** about 8 of last week's 12 NFL full-game picks (all 4 props and 4 teaser tickets stay). Last week those 8 went
  5-3 (+0.81 units). Expect that to look like a mistake some weeks.
- **What it saves:** history says −8.5% a bet at −110 (133-145, 2019-26, luck ±5.9%). At half a unit ($25), last week's 8 picks would cost
  about $17 a week on average.

### Proposal 2: College team totals: track, don't send

**The best case against it.**
- On seasons it never saw, the live rule's college team totals beat −110: 519-457, 53.2% (luck ±3.1%). That is the biggest sample of any
  lane.
- A narrow fix helps (section 2): correct the model's scoring level each week from games already played. Then at −115 they went 336-261,
  56.3% (needs 53.5%, luck ±4.0%), +5.2% a bet, winning in 3 of 4 seasons.
- They are a third of college volume (18 of 44 last week). Stopping them cuts college in half in the busiest college month.

**Why I accept the stop, and track the fix beside it.**
- The live engine already measures the edge at Wagerhouse's real price. At that price the live rule breaks even: at −115 it went 333-289,
  53.5%, exactly break-even.
- The level fix is promising but not proven:
  - 56.3% is inside its luck range.
  - It was picked from 2 college variants × 3 prices.
  - One of its four seasons (2025) lost: 72-73.
  - History's team totals are *implied* from the spread and total on CFBD (DraftKings) lines, not real posted team totals.
- Live, 7 of the 18 had no Pinnacle team total, so the charter's own scorecard can't grade them. Live after the price: −1.8% (±1.5,
  11 picks).

- **What it costs you:** about 18 picks a week in the regular season, fewer in bowls. Last week 9-9.
- **What it saves:** the replay says about +0.1% a bet at −115 and worse at −120 to −125, before you count the ungradable ones. Roughly
  nothing either way. The real gain is not staking a lane the charter can't grade.

### Proposal 3: NBA spreads, totals and team totals: track, don't send

**The best case against it.**
- 15 picks in one week is tiny. The playbook's own rule waits for 4 weeks and 40 picks before cutting a principle (§4).
- The previous season says the opposite: the live rule's NBA team totals went 121-102 (54.3%) in 2025-26 on games the model never saw.
- Fixing the scoring level is exactly the kind of narrow fix the handoff asked about.

**Why I accept it.**
- I tried the level fix, walk-forward, on this season (section 2). It works as a fix: the gap to the market goes from +2.25 points a team
  to +0.26. Every pick stops being an over.
- But with the level fixed, nothing is left. Weight on this season: −0.35 (±0.26). The live rule goes 11-10. And the "good" 2025-26
  season falls from 54.3% to 50.0% (118-118) once its level is fixed too.
- So last season's apparent edge was the level drifting the right way by accident. It was never the handicap.
- A cap on how far an NBA team total may sit above the market (2 points) leaves no pick at all at the 0.4 blend.
- The one-week live result agrees: 0 of 14 beat the close, −4.0% (±1.0) after the price.

- **What it costs you:** about 13 NBA full-game picks a week. With props held by CHECK, **NBA sends about nothing.**
- **What it saves:** live −4.0% a bet on the close. At half a unit of $25, about $6 a week, small in dollars. The bigger saving is not
  training yourself to bet a lane the close says is broken.

I would not give NBA a news path yet. NBA news sizes are the agent's estimates (today's NBA entries in `adjustments.yaml` both say "size not
measured"). The only live NBA news pick was Oklahoma City, which the agent itself passed on. Parity note: NFL and college get news
picks because their QB sizes are measured (research 14, 21, 22). NBA gets none until its sizes are measured (section 4).

### Proposal 4: a news number the agent marked Pass can't make a staked pick

**The best case against it.**
- The agent's Pass rows were written for the old $0 path, often for reasons like "no lag to take" (`2026-11-28-nba.yaml`). They aren't
  always "I don't trust this number". A veto could suppress a good pick.
- A better fix is upstream: the agent shouldn't write an adjustment it doesn't stand behind.

**Why I accept it.** Across 73 staked picks, only 2 carried news (`scripts/research29/live.py`): Oklahoma City −13 (+2.5 points of news,
agent Pass, lost) and Golden State team total over 104 (+0.25, no decision row, lost). So the veto costs about 1 pick a week. It also closes
the one way an untrusted typed number becomes money. Under my version of proposal 1, news is the *only* NFL full-game path, so this guard
goes from nice-to-have to required. Do both: the code veto, and one line in `ops/agent_prompt.md` that says don't add an entry you'd Pass
on.

Wording: a news entry counts for nothing on a game and market the agent marked Pass in any decisions file dated on or after the entry's
`added` time. The pick may still go out on the script alone if it clears without the news.

### Proposal 5: closing-line value after the price, on one scale

**The best case against it.** Another number on the tracker, next to one that already confuses (research 28 found research 26 and 27
mixing the scales).

**Accept.** Show it in place of the mixed column, and label the old one "before the price (sides and totals only)". Every path back in
section 4 uses this number, so it has to exist.

### Proposal 6: a daily check for a staked lane that only issues $0 picks

**The best case against it.** "Only $0 picks for several days" fires on quiet stretches (NBA off nights, a college bye week, and now the
paused lanes). A check that cries wolf gets ignored.

**Accept, worded tighter:** fire when **the last 2 picks or teaser tickets of a lane marked staked were both $0**, naming the lane and the
`paper_reason`. No picks is not a failure; staked-lane picks coming out at $0 is. Against the record: it would have fired on Nov 28 at the
second paper ticket, not on Nov 30 when research 28 found it. Playbook picks had no all-$0 lane-days (`live.py`). Paused lanes are marked
paper, so they never trigger it.

## 2. Fix instead of stop? Walk-forward tests

`scripts/research29/fixes.py`. For each test season, the live script is fitted on earlier seasons only. A fix may only use games already
played that season:
- **level:** add the average of (market − ours) over this season's earlier games;
- **level_res:** the same, using results instead of the market;
- **cap2:** keep our team number within 2 points of the market;
- **recent:** fit on the 2 seasons before only;
- **usual_qb:** NFL games where both teams start their usual quarterback.

How the picks are made and graded:
- Picks use the live rule exactly as research 27's replay does: blend 0.25/0.35/0.4, 3% minimum edge, CHECK holds, one position per game.
- Bets are at the close at −110. Team totals are also run with the edge measured and graded at −115 and −120.
- Scoring starts after the first 64 (NFL), 400 (college) or 200 (NBA) team-games of each season, the same for every variant, so a level
  has something to learn from. Football is ordered by week. NBA is in build order, which is day by day.

**13 variants (NFL 6, NBA 5, college 2), each also at 3 team-total prices.** Expect one or two of these to look good by luck. "Luck" is the
95% range for a coin at break-even.

### NBA (test seasons 2025-26 and 2026-27 to date)

| Variant | Ours − market (2026-27) | Weight 2026-27 | Live rule, pooled | Team totals at −115 |
|---|---|---|---|---|
| live | +2.25 | −0.24 ± 0.20 | 135-117, 53.6% (luck ±6.2%) | 46-36, 56.1% (±10.8%) |
| level | +0.26 | −0.35 ± 0.26 | 129-128, 50.2% (±6.1%) | 37-43, 46.2% |
| level_res | +0.14 | −0.38 ± 0.26 | 140-130, 51.9% (±6.0%) | 39-39, 50.0% |
| cap2 | +1.08 | −0.36 ± 0.41 | no picks | no picks |
| level + cap2 | +0.07 | −0.49 ± 0.44 | no picks | no picks |

By season, live rule: 2025-26 121-102 (54.3%) and 2026-27 14-15. With the level fixed: 118-118 and 11-10. The live rule makes NBA picks
only on team totals here; sides and totals never clear without a CHECK. **No fix is supported.** The level is the visible symptom, and
underneath it there's no signal to save.

### NFL (test seasons 2019-2026)

| Variant | Weight (all) | Live rule, pooled | Team totals at −115 |
|---|---|---|---|
| live | −0.15 ± 0.08 | 133-145, 47.8% (±5.9%), −8.5%/bet | 56-54, 50.9% (needs 53.5%) |
| level | −0.16 ± 0.08 | 148-147, 50.2% (±5.7%) | 54-50, 51.9% |
| level_res | −0.13 ± 0.08 | 157-152, 50.8% (±5.6%) | 55-50, 52.4% |
| recent (2 seasons) | −0.07 ± 0.07 | 166-191, 46.5% (±5.2%) | 63-65, 49.2% |
| usual_qb | −0.11 ± 0.09 | 73-93, 44.0% (±7.6%) | 35-33, 51.5% |
| recent + level | −0.08 ± 0.07 | 157-168, 48.3% (±5.4%) | 56-57, 49.6% |

Live variant weight by season: 2019 +0.05, 2020 −0.16, 2021 +0.07, 2022 +0.05, **2023 −0.62, 2024 −0.17, 2025 −0.42, 2026 −0.34**
(each ±0.2 to 0.33). Nothing reaches break-even. A few −120 cells with fewer than 25 picks look good (recent 14-6), which is what luck looks
like at 13 × 3 cells. **No fix is supported. The news-only path can't be tested on history** (we have no timed news before Nov 21), so it
stays your choice, with a kill rule.

### College (test seasons 2023-2026)

| Variant | Weight | All markets | Sides | Totals | Team totals at −115 |
|---|---|---|---|---|---|
| live | +0.10 ± 0.04 | 656-577, 53.2% (±2.8%) | 56-59, 48.7% | 81-61, 57.0% | 333-289, 53.5% (needs 53.5%, ±3.9%) |
| level | +0.10 ± 0.04 | 632-569, 52.6% | 54-59 | 75-69, 52.1% | **336-261, 56.3% (±4.0%), +5.2%/bet** |

Level-fixed team totals at −115 by season: 2023 99-66, 2024 94-67, 2025 72-73, 2026 71-55. Without the fix: 81-80, 101-69, 77-83, 74-57.
**Promising, not proven: track it** (section 4).

Something neither review said: **college sides, which both reviews keep staked, are 56-59 in this history** (research 27 had 77-72
without the warm-up skip). Keeping them rests on the live close (8 of 9 moved our way, +0.5% after the price) and the small positive weight,
not on a replay win. I still say keep them: it's the only lane where live and history weights both point up. But the 60-pick look in
section 4 is a real test, not a formality.

## 3. Is the engine still useful afterwards?

From `playbook_picks` and `teaser_tickets`, Nov 23 22:51 to Nov 30 21:02 UTC (6.9 days). Next week's college count is from the Wagerhouse
lines already stored (`line_snapshots`: 11 college games Dec 4-6, against 69 the week before).

| Sport | Sent last week | Stops under proposals 1-3 as written | Under my version | Next week, sent |
|---|---|---|---|---|
| NFL | 12 picks + 4 tickets (1 staked) | 8 full-game | same 8, but news picks still go out | teasers (about 1 to 4) + news picks (0 to 2) + props (0 since Nov 24) |
| College | 44 | 18 team totals | same | about 4 sides and totals, more in bowl season |
| NBA | 17 | 13 full-game | same | **about 0** (props 0 since Nov 24, no news path) |

**Flag: NBA is left with nothing it is likely to send.** This isn't a parity failure: every NBA component is still running and tracked,
and the recap shows its tracked picks daily. But you'll go days without an NBA bet. The alternative is betting a lane at −4% on the close.
If you'd rather have *something* NBA on Telegram, there's one honest option: turn on NBA news picks (`NBA: news_picks: true`) with the
proposal-4 veto, staked at B. Know that the sizes are unmeasured and the one live example lost. I don't recommend it yet.

Props: the 15-point CHECK holds every prop with a 4%+ edge. Since Nov 24, all 9 such props (4 NBA, 5 NFL) disagreed with Pinnacle by 16 to
35 points of chance, so they were held. That's working as written, not a bug. It means "NFL keeps props, NBA keeps props" is close to
"nothing".

## 4. The path back for every paused lane (put this in the decision note, word for word)

Each paused lane is `paper` (issued, frozen and graded at $0, listed in the 9am recap as "tracked, not sent"). The number that matters is
closing-line value **after the price, one scale** (proposal 5). A lane comes back only with your yes in a new decision note, and only by the
test written here. A session may not shorten or swap the test.

| Lane | When to look | Comes back if | Stays tracked if | Retired (tracking stops) if |
|---|---|---|---|---|
| NFL full-game (model picks) | 40 graded tracked picks, or Jan 5 2027 (after week 18), whichever is later | CLV after the price above +0.5% on those picks **and** `fixes.py NFL` gives the 2026 season a weight ≥ 0 | Anything else | The 2027 season's weight is also below 0 |
| NFL news picks (sent under my change) | 20 graded, or Jan 5 2027 | Keep sending if CLV after the price ≥ 0 | | CLV after the price below −1% at 20, or the 10-unit stop trips: back to tracked |
| College team totals: live rule and level-fixed, both tracked | 60 graded **with a Pinnacle team-total close**, about Jan 12 (end of the extra bowl runs) | Either version's CLV after the price above 0 **and** ≥ 53.5% at the price taken. If both qualify, the level-fixed one comes back (it needs a code change and your yes, decision 0041) | Anything else | 2027 weeks 5+ replay of the level fix below break-even at −115 |
| NBA full-game | Jan 15 2027, then every 4 weeks | `fixes.py NBA` level variant gives 2026-27 a weight above 0 on 1,000+ team-games **and** 50 tracked picks with CLV after the price above 0 | Anything else | Season end with both still failing |

The 60-pick look on staked college sides and totals in research 28 stays as written. Keep if CLV after the price is above 0. Track only
if it is below −1%.

## 5. Drift: what must change in the same commit if you say yes

One session takes the lock, writes **decision 0044** (replaces: 0040 for these lanes, 0035 for college team totals, 0026 for NFL
full-game), and changes all of these together:

| File | Change |
|---|---|
| `config.yaml` `playbook.sports` | `NFL: full_game: paper, news_picks: true`; `NBA: full_game: paper` (news_picks stays false); College gets a new per-market switch, e.g. `paper_markets: [team_total]`; the comments above `sports:` rewritten (they still say "every lane is staked since decision 0040") |
| `config.yaml` `parity` | `game_script` notes for all three sports: what is staked, tracked, and why; NBA `player_value` says news sizes are not measured, so no news picks |
| `src/engine/picks/playbook.py` | `paper_markets` read in `_paper_or_staked` (code, with a test); the proposal-4 veto in `apply_news` (code, with a test) |
| `src/engine/checks.py`, `docs/lanes/CHECKS.md` | Proposal 6 as check 10 (with a test) |
| `src/engine/bets/tracker.py`, `engine playbook-record` | Proposal 5 column |
| `CHARTER.md` | "The lanes": drop "Today all six lanes are staked (decision 0040)…" and say which lanes and markets are staked, tracked or news-only; "What working looks like": add check 10; Money section **unchanged** |
| `PLAYBOOK.md` | §4 staked-lanes sentence; §5 NFL and NBA paragraphs; §9 rows for NFL full-game, NBA full-game, college full-game (team totals tracked), plus a row for the proposal-4 veto |
| `ops/agent_prompt.md` | "A Pass on a game cancels your own news entry for that game and market; don't add an entry you'd Pass on" |
| `ops/agent_prompt_nfl.md` | NFL full-game picks now come only from sourced, unpriced news, so QB and cluster news is the job |
| `ops/agent_prompt_nba.md`, `ops/agent_prompt_college.md` | Full-game tracked (NBA), team totals tracked (college) |
| `docs/lanes/STATUS.md` | Regenerated by `engine status`, never by hand |
| tests | `test_tuning_check.py`: the 0040 test changes to 0044 |

**Charter checks:**
- **Drift guard** item 3: switching off is an event (decision note, table, summary). Satisfied by 0044.
- **Drift guard** item 4: card sentences are generated from config. The new `paper_markets` switch must reach the card text
  (`shown_reason`).
- **Parity** (decision 0030): every sport's cells are updated in the same commit, and NBA's "no news picks" gets its reason.
- Locked decisions: none touched. The **money section is not changed**: units, A/B sizes and stops stay.

**The one Telegram lane-change line** (the system line the drift guard sends; under its money-state-only rule it should read close to this):

> Lane change (decision 0044): NFL full-game now tracked, not sent, except news picks; college team totals tracked, not sent; NBA
> spreads/totals/team totals tracked, not sent. Still sent: NFL teasers and props, NFL news picks, college spreads and totals, NBA props.
> Paths back: docs/research/29-proposal-review.md §4.

## How to re-run

```
cp data.nosync/engine.duckdb <scratch>/r29.duckdb
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research29/fixes.py [NFL|NBA|College]     # about 15 s a sport
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research29/live.py <scratch>/r29.duckdb
```

Variants: 13 history variants × 3 team-total prices, plus the live volume, news and $0-run tables. Nothing tuned or changed live.
