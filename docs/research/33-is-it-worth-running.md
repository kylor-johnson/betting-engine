# 33. Is the engine worth running? (Dec 1, 2026, Mac mini)

Asked by Kylor, Dec 1: "this thing has become worthless now... please be adversarial and push back if needed." Handoff:
`docs/handoffs/2026-12-01-is-it-worthless.md`. Read-only: nothing live changed. Scripts: `scripts/research33/`. Data: a copy of the
MacBook's last database (`Personal mac-mini move 2026-12-01/betting_data/engine.duckdb`, written 11:08 MT Dec 1, jobs stopped 11:26).
The Mac mini has no `data.nosync` of its own yet and runs no engine jobs, so that copy *is* the engine's latest state.

## The half page

**Do this: make the engine a small NFL underdog-teaser lane plus a tracker. Send only teaser tickets built from underdog legs (+1.5 to
+2.5, teased to +7.5 to +8.5). About 1 to 2 tickets a week at 1 NFL unit ($50). Expect roughly +$3 to +$10 a ticket if history holds, and
swings of ±$250 over the rest of the season. Your time: placing 1 or 2 tickets a week.** Everything else keeps being tracked, not sent,
or goes to tracked at its review date.

Why, in plain words:
- **You're half right.** The engine isn't worthless *since* Nov 30. As a picker it was worth nothing *before* Nov 30 too. Every playbook
  pick since Nov 23, graded against Pinnacle's close after Wagerhouse's price: **−1.2% (luck range ±0.9) on 58 picks**, −2.3 units on 67
  decided. Nov 30 didn't break it. It stopped sending bets that were losing to the close.
- **The idea the charter rests on doesn't hold.** "Wagerhouse is slow to follow news" was supposed to be the edge. Tested directly
  two ways, it isn't one. The tracked lane that bets Wagerhouse when it's off Pinnacle is at **−2.4% (±0.7) on 96**: below zero by more
  than luck. Chasing Pinnacle's moves while Wagerhouse is still on the old number is **−0.3% (±0.7) on 117**. When we catch Wagerhouse
  late, its old number is worth about 1.5 points of win chance. Its −110 price costs 2.4. So rebuilding the engine around news speed
  is not supported.
- **One thing beats break-even by more than luck: underdog teaser legs.** 266-70 (79.2%) since 2018, 79.5% in 2023-26, and 78.3% in
  2015-17, a stretch research 32 never looked at. Break-even is 72.4%, and the luck range (74.7-83.6%) clears it. Favorite legs fell
  to 63.6% in 2023-26. Today's tickets mix both kinds.
- **Push-back on the sessions before me:** nine reviews in two days argued about which losing lanes to send. None put the Wagerhouse lag
  test in the headline, and it is the one test that decides what the engine is.

**Telegram under this plan:** underdog-only teaser tickets (about 1 to 2 a week until the playoffs), the 9am recap, system lines.
College spreads and totals and props keep sending until their review dates (rule 7), then most likely move to tracked.

**Your one decision:** send underdog-only teaser tickets now instead of mixed tickets? Yes or no. This can't wait for the Jan 5 review
date: the regular season ends Jan 3, so waiting means no test until next September.

## 1. Live evidence by lane (Nov 23 to Dec 1), ranked by evidence

"CLV" = closing-line value after Wagerhouse's price, one scale (`playbook.clv_after_price`): Pinnacle's closing chance of the bet minus
the chance the price needed. The luck range is 2 standard errors. "Needed" = picks before a true +1% would clear luck (from each lane's
own spread). `scripts/research33/lanes.py`.

| Rank | Lane | Sent? | Record | Units | CLV after price | Needed |
|---|---|---|---|---|---|---|
| 1 | Wagerhouse trailing Pinnacle (L1), all | tracked | 46-46-4 | n/a | **−2.4% (±0.7) on 96**: below zero beyond luck | 45 |
| | of which fresh gaps / standing gaps | tracked | 8-6-1 / 38-40-3 | | −1.6% (±1.5) on 15 / −2.5% (±0.8) on 81 | |
| 2 | All playbook picks pooled | sent (57 of 58) | 33-35 | −2.26 | **−1.2% (±0.9) on 58**: below zero, just past luck | 46 |
| 3 | NBA team totals | sent (now tracked) | 3-7 | −2.20 | −3.4% (±2.6) on 9 | 60 |
| 4 | College team totals | sent (now tracked) | 9-9 | −0.16 | −1.8% (±1.5) on 11 | 24 |
| 5 | College sides | sent | 7-8 | −0.82 | +0.5% (±1.8) on 15 | 50 |
| 6 | College totals | sent | 3-2 | +0.36 | −2.9% (±2.4) on 5 | 29 |
| 7 | NFL team totals | sent (now tracked) | 3-1 | +0.91 | +2.6% (±1.5) on 4 | 10 |
| 8 | NFL / NBA props | sent | 4-4 | +0.28 | −2.1% / −2.8% on 2 / 4 | n/a |
| 9 | NFL first halves and team totals (D1b) | tracked | 4-4 | n/a | −2.2% (±1.3) on 8 | 14 |
| 10 | College openers | tracked | 27-24 | n/a | line moved +0.01 points toward us (±0.36) on 52 | |
| 11 | NFL teasers | sent | legs 4-2; tickets 1-2, one open | −1.00 | underdog legs 3-2, favorite 1-0: too few | 300 legs |
| — | Early-week NFL (F1), college team totals with level fixed (T1), NFL news picks | tracked / sent | 0 graded | | nothing yet: F1 was fixed Nov 30; T1 has no rows because Wagerhouse hasn't posted college team totals since Dec 1 (Pinnacle has, 336 reads), not a bug; NFL news picks have never fired | |

By how early a full-game pick was first issued: under 6 hours −1.4% (±1.1) on 25; 6-24 hours −3.8% (±2.8) on 7; 1-3 days +1.0% (±4.1)
on 6; 3+ days +0.3% (±1.8) on 13. Late is worse, but early is not positive.

Your own Wagerhouse wagers: the copy's `wagers` table stops at Nov 21, so I can't compare what you bet with what was sent. The tracker
reads them from the report directly.

**What the luck ranges say:** only two numbers in this table are outside luck, and both are negative: L1 and the pooled playbook. No
lane is positive beyond luck. Nobody could have told a winning lane from a losing one in eight days, and that's why the lanes
kept flipping.

## 2. The leads, and the test each one needs

| Lead | Evidence | Above luck? | What it needs | Cheapest test with no look-ahead |
|---|---|---|---|---|
| **Underdog teaser legs** (+1.5 to +2.5, total ≤ 49) | Closing lines, nflverse, regular season + playoffs: 2015-17 83-23 (78.3%), 2018-22 107-29 (78.7%), **2023-26 159-41 (79.5%, luck 73.8-85.2%)**, 2018-26 266-70 (79.2%, luck 74.7-83.6%). Break-even 72.4%. Live: 3-2. `scripts/research33/teaser_legs.py` | **Yes**, in every era, including the one research 32 didn't look at | Graded at Wagerhouse's number when frozen, not the close. Legs within a ticket and a week aren't independent. Wagerhouse must keep paying −110 | Already running: `teasers.by_kind` records underdog-only tickets at $0. Judge at 100 live underdog legs (about a season). Stop if under 72.4% at 100, or if Wagerhouse's price changes |
| Favorite teaser legs (−7.5 to −8.5) | 2015-17 81.4%, 2018-22 75.0%, **2023-26 42-24 (63.6%, luck 51.8-75.5%)** | No, either way. The trend is down, and research 32 ties it to the 2024 kickoff rule's scoring | — | Keep tracking at $0 |
| College totals ("81-61, 57.0%") | Research 29's replay of 2023-26, luck ±8.2%. Live sent: 3-2, −2.9% on 5 | No | 400+ picks at Wagerhouse's price | Keep tracked/staked as is; look at 60 graded (Jan 12) |
| Props | Forward test, first read only, to Dec 1: NFL blend vs Pinnacle log loss +0.0017 (±0.0020) on 1,032; NBA −0.0007 (±0.0019) on 2,470. NBA props where blend and Pinnacle disagree by 4%+: 109-91 (54.5%) vs Pinnacle's 50.4% (±7.1). `props_forward.py` | No. And **Wagerhouse's prop prices can't be read**, so "after Wagerhouse's price" can't be measured at all | Readable Wagerhouse prop prices, then 300+ | None available while Bet Builder is unreadable |
| L1 (Wagerhouse trailing Pinnacle) | −2.4% (±0.7) on 96 | **Yes, below zero** | — | Done. Research 26 showed it's the line moving, not the juice |
| Chase a Pinnacle move while Wagerhouse is stale (new test, `chase.py`; 3 move sizes × 3 sports × 2 markets, every cell printed in the script) | Pooled, move ≥ 0.5: **−0.3% (±0.7) on 117**; move ≥ 1.0: −0.7% (±0.7) on 97. Wagerhouse's old number was worth +1.6 to +1.7% at the moment we saw it: less than −110 costs | No | — | — |
| Same, only gaps worth 3%+ when seen | +1.8% (±1.9) on 13 (move ≥ 0.5); 3 with move ≥ 1.0 | No; a lead | About 100 | A $0 label on L1 (gap worth 3%+ at issue), judged at 100. Cheap, no new reads |
| Picks issued 3+ days early | +0.3% (±1.8) on 13 | No | 100+ | Already on the tracker (decision 0047) |
| NBA news-timed props | 18 graded, CLV −0.1% | No | — | Already tracked |

Variants I tried: lanes, 1 pass over stored results; chase, 9 cells × 2 markets plus 2 pooled and 2 big-gap rows; teasers, 2 kinds × 3
eras (all printed); props, 2 sports × 1 rule. The 3%+ gap row is the best of 4 summaries, so treat it as a lead only.

## 3. What the engine should be (question 3)

| Option | Money | Your time | Evidence |
|---|---|---|---|
| (a) Keep as is: a tracker that sends rarely | About 1-4 bets a week through Dec 19, mostly mixed teasers plus a few college picks, at about −1% CLV: roughly break-even to a slow loss | Minutes a week, the Mac mini running 24/7, a research run on your Claude plan 1-3 times a day | None positive |
| **(b) Narrow to underdog teasers + tracker (recommended)** | 1-2 tickets a week × $50. If legs win 74.7-83.6%, a ticket returns +6% to +33% (+$3 to +$17); at 79%, about +$10. Luck over the 5-6 weeks left: ±$250 | Placing 1-2 tickets a week; one switch | The only lead above luck |
| (c) Rebuild around news speed (NBA injury news vs Wagerhouse's lag) | Unknown, likely negative | Days of building, and it would need much faster reads than now | **Against it:** L1 −2.4%, chase −0.3%, NBA news props −0.1%, Wagerhouse's lag worth less than its price |
| (d) Stop | $0 | None | Gives up the teaser lead and the honest record-keeping |

(b) is also the honest answer to "something worth betting most weeks": the evidence supports about one small bet a week, not a slate.
If that isn't worth it to you, (d) is the right call, not (a). The research runs and the six-lane machinery cost your time and
attention and haven't shown a positive edge anywhere.

## 4. The previous session's four points, proved or refuted

1. **"It never had a demonstrated edge": confirmed.** The pooled live record is −1.2% (±0.9) after the price. The history replays were
   below zero for the NFL and NBA scripts (research 29).
2. **"The losing parts were cut, the rest is thin": confirmed.** It's thinner than stated: college sides, the best sent lane, are +0.5%
   (±1.8) on 15, and research 29 has them 56-59 on 2023-26 history. The NFL news path has never fired.
3. **"The vetting standard is worth something": agreed.** Timestamped picks graded against the close are why this note can say anything
   at all.
4. **"It's a product question": agreed, and here's the answer.** The data supports a one-lane product. And one correction: the charter's
   only stated hypothesis (Wagerhouse is slow) is now tested and fails after the price. It should no longer be the reason to run anything.

## 5. The outside ideas, one line each

**Logan Armstrong's NFL post.** His page (football.armchairlogan.workers.dev) shows no record in its text. It says the public record
starts in Week 8, counts only picks saved before kickoff, and calls betting lines "comparison only". The figures are from your paste.
- 42-14 picking winners: **nothing new.** The Vegas favorite alone wins 66.4% (2,031-1,028, 2015-26 regular season). On 56 games that's
  about 37-19, ±7 by luck, so 42-14 is within luck of always taking the favorite. `favorites.py` confirms the handoff's table exactly.
- 28-28 against the spread: **that's the bettable number, and it's below the 52.4% needed.** Already what our scripts do (and fail at).
- "35-5 when it picks a team by 3+": **the engine already does this** (A/B/C grades by size of disagreement). Research 29 found that
  small disagreements are coin flips. A straight-up record by margin bucket isn't a bet without the moneyline price.
- Backup QBs: **already done** (news path, QB 2.5-2.7 points measured). It has never fired because Sunday and Monday injuries land
  before next week's lines exist.
- Weather: **tested and failed** (wind and weather models off, PLAYBOOK §9).

**NBA handicapper leaderboards (Betfirm and the others).** Read today: betfirm.com/handicappers says "Only handicappers in profit make
the list". Records are "picks sold and graded on SportsCapping", the same company that sells the picks. No audit, no timestamp policy,
no price basis and no closing-line value appear on the page. Profit is in dollars at an unstated price. The top 30-day records
(59.3% on 189, 59% on 183, 56.8% on 227) are what chance produces among hundreds of sellers, and the list removes every loser by design.
betfirm.com/betting-tools is 13 free calculators (no-vig odds, Kelly, EV and others), with nothing we lack.
- Move fast on lineup and rest news: **tested, fails at Wagerhouse after the price** (sections 1 and 2; research 32: the NBA close prices
  rest).
- Pace and matchup by area of the floor: **tested and failed** (NBA script, research 16 and 29).
- Size of disagreement: **already done** (grades).
- Timestamped records: **already done**, and they're the only thing on these pages worth copying.

Per your rule, none of these is an input or a reason for a pick.

## 6. Decision note for Kylor's yes or no

> **0048: Teaser tickets from underdog legs only, now (2026-12-0X)**
>
> Replaces: decision 0047 item 2's "not before Jan 5 2027" for underdog-only tickets. Names CHARTER drift guard rule 7 (a lane's state
> holds until its review date) and decision 0047 rule 4.
>
> Why the date can't wait: the NFL regular season ends Jan 3 2027. Waiting for Jan 5 means the only lane with evidence above luck can't
> be bet or tested live until September 2027. The evidence isn't a few days of results: underdog legs won 78.3% (2015-17), 78.7%
> (2018-22) and 79.5% (2023-26) on closing lines, each above the 72.4% break-even, and 2015-17 is a stretch the proposal never looked at
> (research 33 §2).
>
> What changes: teaser tickets pair underdog legs (+1.5 to +2.5, total ≤ 49) only. Favorite legs (−7.5 to −8.5) are still frozen and
> graded, tracked, not sent, as `teasers.by_kind` already does. A ticket is still 1 NFL unit at −110. The NFL stop still counts tickets.
> Nothing else changes: no other lane, weight, threshold or read time.
>
> Kill rules: underdog legs below 72.4% at 100 live legs → back to tracked and a review. Wagerhouse's 2-team 6-point price worse than
> −110 → stop sending until a session re-prices it.

College spreads and totals and props are **not** in this note. They show no positive evidence (section 1), but their review dates
(college at 60 graded, about Jan 12; props under decision 0040) come soon and the cost of waiting is a few half-unit bets at about −1%. Rule 7
applies to them as written.

## Method notes

- `lanes.py` opens a throwaway second copy (some engine readers run CREATE TABLE IF NOT EXISTS). `chase.py` points the landing tables at
  copied nflverse and CFBD caches through `R33_DATA`.
- Side effect to know about: my first `chase.py` run, before I set `R33_DATA`, let the engine download `nflverse_games.csv` into a new
  `data.nosync/raw/` in this folder (2.2 MB, Dec 1 13:15). That's the only file in it. `restore_personal_on_mini.sh` moves an existing
  `data.nosync` aside to `data.nosync.mini-backup-<time>` before restoring, so the restore still works; delete that backup afterwards.
- Pinnacle reads are a Cloudflare copy up to about 15 minutes old (research 27). That blurs the chase test toward zero, but not by the
  2.4 points that −110 costs.

## Addendum (Dec 1, later): Logan Armstrong's site, read properly

Kylor asked whether I'd actually read the page and its "How it works" tab. The first read only got the page shell: the projections and
the record load by script. Second pass: the site's own public data feed (`/api/state`, the same JSON the page draws from; saved and
graded by `scripts/research33/logan_grade.py`, 72 locked, graded games, Weeks 8-12 of 2026).

**What "How it works" says the model is:** the feed's prediction policy is "Single selected baseline with fixed ±0.1-point offsets; no
averaging". The tab says the team ratings, unit comparisons and form "describe the matchup; they do not produce the projected score", and
that "Small fixed score adjustments are cosmetic." So the projected score is one outside forecast moved by a tenth of a point. The matchup
pages are context drawn around it. Every graded game names one source (61 unnamed, 10 "Provisional estimate", 1 with two).

**Graded at the Vegas line locked at kickoff:**

| Test | Record | Luck range | Verdict |
|---|---|---|---|
| Straight up | 51-21, 70.8% | ±10.7 | **Worse than the Vegas favourite on the same games: 43-12, 78.2%** |
| Picks a team by 3+, straight up | 41-7 | — | Same side as Vegas in **40 of 40** with a line; the favourite went 35-5 in them. His "35-5" is the Vegas favourite's record |
| Against the spread | 28-28, 50.0% | ±13.4 | Below the 52.4% needed |
| ATS by disagreement with Vegas | <1: 11-10; 1-2: 7-8; 2-3: 4-6; 3+: 6-4 | ±22 to ±31 | Nothing; no trend |
| Totals | 30-24, 55.6% | ±13.5 | Inside luck; 54 games |

**Answer to "this is where we get to, it just needs validating":** the *page* is where the engine's board should get to: one
projected score per game, the matchup context beside it, the line, and a record of picks frozen before kickoff. The engine already
builds all of that: the NFL script's projected team points, the matchup and luck blocks, frozen picks graded against the close. What
neither has is the part that makes money. His projections don't beat the line (28-28), and the engine's NFL projections lost to the close
in every variant on 2023-2026 (research 29). This page validates the format. It's no evidence on the method. Nothing to copy into the
model. The board's look could copy it later; that costs no money and is Kylor's call.

## Addendum 2 (Dec 1): Billy Walters is a primary method source, and outside pages are data points

Kylor, Dec 1: "do not only use this one source as the model to refer, just another data point along with originals like billy walters
(which should be referenced in this model as that was a primary source etc)". So Logan's site, the Betfirm leaderboards and Sharp are
each **one data point to red-team**. The model's primary method sources are the originals: **Billy Walters** first, then Benter and
Voulgaris (research 00, 01, 14, 14a). Walters' public material is his book's ESPN excerpt, Covers' summary and his own site
(14a §1). Every point is [ASSERTED]: he shows no audited record, and he claims 57% in the NFL.

Each Walters principle, where it sits in the engine, and what testing found:

| Walters principle | In the engine | Tested? |
|---|---|---|
| Power ratings give a predicted score you compare to the line; slow updates (90% old, 10% latest game) | NFL/college/NBA game scripts; market-implied ratings; the early-week NFL lane (public ratings against the opener) | Ratings, pace and EPA models and the scripts lost to the close (research 02-04, 15, 16, 23, 29). The early-week lane was fixed Nov 30 and has no grades yet |
| Player values: a QB about a touchdown, top non-QBs 2.5-3 points, most players about zero | News path: a starter out moves our number by what Pinnacle hasn't priced; NFL QB 2.5-2.7 points as the market actually moves (research 14), college about 4 (21, 22) | Live; the NFL path has never fired. Walters' 7 is the whole player against a replacement. The 2.5-2.7 is what's left to bet after the news, so the engine uses that |
| Injury clusters (pass catchers, defensive line, offensive line, secondary) | NFL script adjustment | Tested, no held-out gain, off (research 17) |
| Home field is shrinking (about 2.5, under 1 lately) | Already in Pinnacle's line; not added by hand (no double counting) | Not tested on its own |
| Key numbers 3, 6, 7, 14 | Every price and every closing-line value goes through landing tables built from real results; Wong teasers cross 3 and 7 | **The engine's only lead above luck, underdog teaser legs, is a key-number play** (§2) |
| Bet favorites early, underdogs late | Tracker shows results by how early the pick was issued (decision 0047) | **New test W2, college 2021-26** (`walters_tests.py`, 4,662 games): spreads drift toward the underdog, not the favorite (−0.15 points ±0.08). Favorite at the opener 49.1% (±1.5), underdog at the close 50.1% (±1.5). Fails in college; NFL opening lines aren't in free history |
| Upgrade a team that just lost by 19+ | Not in the engine | **New test W1:** next game against the close, NFL 2015-26 292-260 (52.9%, ±4.2), college 2021-26 776-726 (51.7%, ±2.6). Inside luck, under break-even in college. Not adopted |
| Watch the market-leading books (Pinnacle, Circa) | Pinnacle is the reference for every pick and every grade | Built |
| Unit = 1% of bankroll, 3 units at most | A = 1 unit, B = half | Matches |
| His edge also came from information and a betting network (14a) | — | Not something a free-data engine can copy |

What this adds to the recommendation: nothing changes it. The one Walters principle the data backs here, key numbers, is the one the
underdog-teaser lane rests on. The principles that need private information or paid data can't be reproduced. The ones we could test
(ratings, clusters, the 19-point bounce, favorites early) don't beat the close on free data.
