# 28. Independent review of the live picks and the method (Mon Nov 30, 2026)

Handoff: `docs/handoffs/2026-11-30-independent-review.md`. Review only: nothing in `src/`, `ops/`, `config.yaml`, `adjustments.yaml`,
`CHARTER.md` or `PLAYBOOK.md` changed, and no lock was taken. Scripts: `scripts/research28/`. Data: a copy of `engine.duckdb` taken Nov 30,
about 2:25 pm MT. I wrote sections 1 to 3 before opening research 27.

## The short answer

**The 8% loss is mostly luck. But that does not mean the engine is winning: the closing line says it is about break-even to slightly
losing, and one lane (NBA) is clearly broken.** Also, a bug has quietly switched off teasers, the one lane history supports.

- **Too early, and mostly luck:** 31-34, −2.20 units on 32.5 staked (−6.8%). At this volume the luck range is ±7.9 units, about ±24% of
  what was staked. A week cannot tell an 8% loser from a 3% winner.
- **What the close says:** I put every market on one scale: was the bet worth money at Pinnacle's last number, after Wagerhouse's price?
  The answer is **−1.3% a bet** (±0.9, 55 picks). The true loss rate is more like 1 to 2% than 8%, and it is not yet a winning engine.
- **Clearly not working: NBA spreads, totals and team totals.** Down 2.43 units, and the close agrees: 0 of 14 graded NBA picks beat it,
  −4.0% a bet. All 10 NBA team-total picks were overs. The NBA script scores teams about 2 points higher than the market this season, and
  this season's scoring went down. History shows the same thing (section 3). This is the one lane where the money and the close both say no.
- **Not working, by history: NFL spreads, totals and team totals.** On the 2023-26 seasons, when the market moved, the script moved the
  other way. Its best weight is −0.35 (±0.11): following it made the number worse than ignoring it. The live NFL record (+0.86 units on 12)
  is too small to argue with 1,682 team-games.
- **The one thing that might be working: college spreads.** The close moved toward the pick on 8 of 9 college sides where it moved at all.
  History gives the college script a small positive weight (+0.07 ±0.03), the only positive weight in any sport. That is still only about
  break-even after the price (+0.5%). It is worth watching, not betting bigger.
- **A bug to fix (a plain bug, allowed under decision 0041):** since Nov 25, every NFL teaser ticket has gone out as "PAPER, DO NOT
  BET". Decision 0041 set `game_cap_units: 0` to mean "no cap". `picks/teasers.py:121` reads that 0 as a $0 cap, so every ticket fails
  it. Three tickets were sent unstaked and no lane-change line went out. Wong teasers are the only lane with years of history behind them
  (75.8% legs, 2023-26, against 72.4% needed).

**Per lane, in one line each** (details in section 5):

| Lane | My opinion |
|---|---|
| NFL spreads/totals/team totals | **Track, don't send.** The script is worse than nothing on 2023-26. |
| College spreads | **Keep staked, too early.** Look again at 60 graded sides. |
| College totals | **Keep staked, too early** (5 picks). Look again at 60. |
| College team totals | **Track, don't send.** 7 of 18 had no Pinnacle close to grade against; after the price they were −1.8%. |
| NBA spreads/totals/team totals | **Track, don't send, now.** Loss and close agree. I disagree with research 27 on team totals. |
| NFL props | **Too early** (4 graded, 2 with a close). Look again at 50. |
| NBA props | **Too early** (4 graded, all four lost to the close). Look again at 50. |
| NFL Wong teasers | **Keep staked, and fix the cap bug** so they are actually staked again. |

## 1. Every live pick, graded against the method

Source: `playbook_picks` + `playbook_grades`, the `teaser_*` tables, and the "You" column of `docs/lanes/TRACKER.md`. Script:
`scripts/research28/live_review.py` (roll-ups and compliance), `scripts/research28/pick_table.py` (the appendix table, one row per pick).

### Did each pick follow the playbook as written at the time?

I checked five things on each of the 73 staked picks:
- **Blend arithmetic:** our number = market + weight × (own − market) + news.
- **Minimum edge:** 3% for full-game picks, 4% for props.
- **CHECK distance**, by sport.
- **One full-game position per game.**
- **A "don't bet past" number on every pick.**

70 of 73 follow the method exactly. Three exceptions:

1. **Tennessee Titans +15 (NFL, Nov 24):** the script was 3.6 points from the market, past the 3-point CHECK. The agent cleared it with
   "nothing else found" (`docs/cards/decisions/2026-11-23-nfl-checks.yaml`). The playbook says "nothing found" is a hold. It should not
   have been sent. It lost (−0.5 units). The close moved our way 1.5 points.
2. **Oklahoma City −13 (NBA, Nov 28):** 2.5 of its points came from an `adjustments.yaml` entry for Milwaukee's absences. The same agent,
   in its decisions file, called that size "my own estimate" and "not a reason" and marked the game Pass. Under the one-pick-path rule
   (decision 0027), the agent's Pass is only a $0 record, so the news number still produced a staked pick. It lost; the close did not move.
   **This is a hole in the method:** the agent can add a number it does not trust, and nothing lets its own Pass stop the pick.
3. **Golden State team total over 104:** a 0.25-point difference from the blend formula. It is a news entry, inside the NBA cap. Fine.

The other checks all passed. No pick was under its minimum edge, no game carried two full-game positions, and every pick had a "don't bet
past" number.

**Timing is not what the charter asks for.** The charter wants picks "early enough in the week that I'm the one holding the good number".
The median staked pick went out 6 hours before the start: 37 of 73 within 6 hours, and 27 a day or more ahead. Picks a day or more early
had the best close (+3.4% on 1-3 days and +2.7% on 3+ days, CLV as stored), but those are small slices and I did not test it.

### Where the edge came from

Each pick's edge has two parts. The **price part** is what it would have if our number were the market's: Wagerhouse's price against
Pinnacle. The rest is our **handicap**. On average the price part was **−1.1%** (55 picks with the split). So at the moment each pick was
sent, Pinnacle's number already said it was a slightly losing bet. Every bit of the claimed 4.2% edge came from the script disagreeing with
Pinnacle.

That matters because history gives those scripts a weight of zero (NFL, NBA) or close to it (college). Research 18 and 24 found this; I
found it again in section 3. Team-total prices make it worse: −115 to −125 at Wagerhouse needs 53.5% to 55.6% to break even.

### What Kylor did with them (tracker)

| | Count | Result |
|---|---|---|
| Picks sent (including teasers) | 77 | |
| Picks Kylor bet | 56 | |
| Wagers on those picks | 81 | 32-33, **−$132.05** |
| Model at the stakes sent | | −$83.53 |

- His result is worse than the model's mainly because of size. He often bet 2 to 5 times the stake sent: UCLA +4.5 was $62.70 against
  $12.50, and the Minnesota-Wisconsin Over 37 was $48 against $12.50.
- One bet was past its limit (Phoenix team total).
- He also bet the opposite side on two NBA team totals (Clippers and Hornets unders, both wins).
- His own bets off the list: +$147.66.

### Roll-ups (47 slices; expect two or three to look good or bad by luck alone)

"Luck" is ±2 standard deviations of profit if every bet were a fair coin at its price. "CLV" is as stored: sides and totals are win
chance on the number, before the price; team totals and props are after the price (see the measurement note below).

| Slice | Picks | Record | Units | Luck ± | CLV as stored | Price part |
|---|---|---|---|---|---|---|
| All | 65 | 31-34 | −2.20 | 7.91 | −0.2% | −1.1% |
| College | 38 | 19-19 | −0.62 | 5.98 | +0.6% | −1.0% |
| NFL | 12 | 7-5 | +0.86 | 3.46 | +2.0% | +0.8% |
| NBA | 15 | 5-10 | −2.43 | 3.84 | −3.5% (0 of 14 positive) | −2.0% |
| Sides | 18 | 8-10 | −1.36 | 4.06 | +2.7% | −1.0% |
| Totals | 9 | 5-4 | +0.27 | 2.86 | +0.2% | −1.3% |
| Team totals | 30 | 14-16 | −1.38 | 5.33 | −2.0% | −1.0% |
| Props | 8 | 4-4 | +0.28 | 3.08 | −2.6% | n/a |
| Team-total overs | 19 | 8-11 | −1.80 | 4.13 | −3.3% (2 of 14 positive) | −1.9% |
| Team-total unders | 11 | 6-5 | +0.42 | 3.37 | +0.4% | +0.8% |
| Edge under 4% | 28 | 11-17 | −3.35 | 5.08 | −0.4% | −1.6% |
| Edge 5%+ | 13 | 8-5 | +1.28 | 3.58 | +1.2% | +1.0% |
| Picked < 6 h before | 35 | 16-19 | −1.80 | 5.85 | −1.2% | −0.6% |
| Picked 3+ days before | 14 | 7-7 | −0.32 | 3.65 | +2.7% | −1.4% |
| Blend weight 0.4 (team totals) | 28 | 13-15 | −1.36 | 5.16 | −2.1% | −1.0% |

- **By rule version:** settings `a146ff9648`, in force since Nov 24 23:07 UTC, carries 47 of the 65 picks: 21-26, −3.22 units, CLV −0.4%.
  The earlier settings hold 18 picks between them; nothing separates them.
- **No result is outside its luck range.** NBA comes closest: −2.43 against ±3.84.
- **Teasers:** 4 tickets, 1 staked: Packers +8 / Steelers +8.5, lost. Six legs are graded, 4-2. Three tickets were made paper by the bug
  above.

### Measurement note: the stored CLV is on two different scales

`clv.py` scores sides and totals as win chance on the number with the price left out. Team totals and props are scored after the price
(`playbook.grade_all`).

So the handoff's "sides CLV +2.7%, team totals −2.0%" compares numbers on different scales. At −110, a side needs about +2.4% before the
price just to break even. On one scale (after the price) the picture is:

| | Picks with a close | Worth at the close, after the price | Beat the close |
|---|---|---|---|
| All | 55 | **−1.3%** (±0.9) | 18 |
| College sides | 15 | +0.5% (±1.8) | 8 |
| College team totals | 11 | −1.8% (±1.5) | 2 |
| College totals | 5 | −2.9% | 1 |
| NFL (all markets) | 10 | +1.0% (±1.8) | 7 |
| NBA (all markets) | 14 | **−4.0%** (±1.0) | **0** |
| Props (both sports) | 6 | −2.6% | 0 |

**Proposal (reporting only):** show this one-scale number on the tracker and the record, next to the existing one.

## 2. What a week can show

- **Money:** telling a 55% bettor from a 52.4% coin at −110 takes about 1,500 picks per lane. The ±24% luck band only shrinks to about ±5%
  near 500 picks. **No lane's money result will mean anything this season.**
- **The close is faster.** The one-scale CLV above varies about ±3.3% from pick to pick. So about **45 picks per lane** tell a +1% lane
  from a −1% lane. The research 18 yardstick (+2.4 before the price on 100 full-game picks) is reachable by mid-January for college. It is
  reachable for NBA only if NBA keeps going.
- **Outside the luck range:** nothing in money. In closing-line value, one lane: **NBA, 0 of 14 positive.** The chance of that with no
  real problem is about 1 in 4,000 if each pick is a coin flip on the close. It is less extreme than that, because 10 of the 14 are team
  totals priced at −115, so they start below zero unless the line moves. And the line did not help: on the 7 NBA team totals with a
  close, it moved against us 4 times and our way twice, −0.57 points on average.

## 3. History, within reason

Script: `scripts/research28/history.py`.

**Method:**
- For each test season, I fit each sport's live script (the same ridge and features as `src/engine/models/*_script.py`) on earlier seasons
  only, and predict team points.
- I compare the prediction with the closing number (`implied`).
- I tried two training windows: every earlier season (what the live model does), and only the two seasons before ("the game changed").
- 6 variants in all, nothing chosen.

**What "weight" means:** the unclipped best weight on our number. Above 0 means it helps. 0 means it adds nothing. Below 0 means it points
the wrong way.

### NFL: the game has changed, and the script got worse with it

Our own play-by-play (`data.nosync/raw/nflverse/pbp_*.parquet`):

| Season | 4th-down go rate | 4th & 1-2 between the 30s | Kickoff touchbacks | Drive after a kickoff starts at own |
|---|---|---|---|---|
| 2015-17 | 12.4-12.8% | 33-36% | 56-58% | 22-25 |
| 2018-22 | 14.8-20.8% | 43-57% | 58-61% | 25 |
| 2023 | 19.6% | 56% | 73% (fair-catch rule) | 24.7 |
| 2024 | 20.0% | 61% | 64% | **29.4** (new kickoff) |
| 2025 | 23.3% | 66% | 21% | 30.0 |
| 2026 | 19.8% | 59% | 16% | 29.8 |

- **Closing totals ran low after the kickoff change.** In 2016-23, actual points per team matched the market within ±0.5. In 2024, 2025
  and 2026, teams scored 1.1, 0.6 and 0.7 points more than the market implied. Overs at the closing total went 53.9%, 51.9% and 52.8%
  (`nfl_overs.py`), against 44-47% in 2021-23.
- **That is not a bet:** 52.9% over three seasons is break-even at −110, and it was found after the fact.
- **The rule changes:** I name them from our own data above. I did not open a league source in this session, so the rule names (2023
  fair-catch rule, 2024 dynamic kickoff) are unlinked.

The script, team points (the input to every NFL full-game market):

| Seasons tested | Team-games | Weight (all earlier seasons) | Weight (last 2 seasons only) | When the gap is 3+ points |
|---|---|---|---|---|
| 2018-2022 | 2,206 | +0.02 ± 0.08 | +0.04 ± 0.08 | 222-224 |
| **2023-2026** | 1,682 | **−0.35 ± 0.11** | **−0.19 ± 0.09** | 111-116 |
| 2024-2026 | 1,208 | −0.28 ± 0.12 | −0.13 ± 0.10 | 93-89 |

**Verdict: the pre-2023 seasons no longer apply.** Training only on recent seasons does not rescue the script; it is still negative.

The holds in the checks files show why. The NFL script works from each team's play-by-play history and "the usual starter". When it is
far from the market, the reason is usually a quarterback change or a cluster of injuries the market already has: Willis on IR, Richardson
named starter, Maye out (`2026-11-23-nfl-checks.yaml`). **A gap from this script is mostly the model not knowing something.**

### NBA: this season's scoring fell, and the script did not

| Season (ESPN label) | Points per team, actual | Market | Script minus market | Weight | When the gap is 4+ points |
|---|---|---|---|---|---|
| 2024-25 (2025) | 113.5 | 113.1 | −1.46 | −0.12 ± 0.06 | 355-395 |
| 2025-26 (2026) | 115.0 | 114.9 | +0.61 | −0.04 ± 0.06 | 326-302 |
| **2026-27 (2027, to date)** | **112.4** | 113.1 | **+2.02** | −0.25 ± 0.14 | **53-81 (39.6%)** |

- **A level problem.** The ridge is fitted on last season's higher scoring. This season it sits about 2 points a team (4 a game) above
  the market, while games are landing below the market.
- **The live candidates show it too.** Over all A/B/C candidates, our NBA game totals sat 4.0 points above the market and the results
  landed 5.9 below. The direction was right on 11 of 39.
- **Era:** all our NBA data (2023-24 on) is after the player participation policy, so no NBA season in the data is "too old". The problem
  is the opposite: one season is too few to set a level. The script still cannot see who sits tonight (charter).

### College: the only small positive

| Seasons tested | Team-games | Weight | When the gap is 4+ points |
|---|---|---|---|
| 2023-2026 | 8,804 | +0.07 ± 0.03 | 1,021-1,007 |
| 2025-2026 | 4,570 | +0.04 ± 0.04 | 466-478 |

- **Era:** 2021-26 is the data we hold, and all of it is after the portal and NIL. Research 23 already showed weeks 1-4 fail since the
  portal.
- **Plays per game:** the 2023 clock rule shows as lower scoring. Points per team fell from 27.6 (2021) to 26.0 (2026), and the market
  tracked it within half a point. I did not open a rule source in this session.
- **The positive weight is real but small.** It is about the size research 23 found as "openers move toward our number 0.3-0.4 points".
  It agrees with the live college sides moving our way (+0.43 points on average, 8 of 9). It is a fifth of the 0.25-0.4 the live blend
  uses. So the live edges (4%+) are mostly the blend overstating a real but small signal.

**Does history change a verdict?** Yes, for two lanes:
- It **hardens** NFL full-game from "weight 0" (research 15 and 24) to "negative in the current era".
- It **explains** the NBA live failure: a level that went stale this season, not bad luck.

## 4. Red team of research 27 (read after sections 1-3)

### Where I agree

- **NFL spreads, totals and team totals: stop.** My era split makes the case stronger than research 27's pooled 2019-26 replay: the
  script is negative on 2023-26, not just zero.
- **College team totals: stop.** Its 52.2% at −110 is a loser at −115 to −125. Live, 7 of 18 had no Pinnacle team-total close, so the
  charter's own scorecard cannot grade them.
- **College spreads and totals: needs more weeks.**
- **CHECK holds: keep.** The Titans clear above shows what one bad clear looks like.

### Where I disagree

1. **NBA team totals.** Research 27 says "needs more live weeks" (replay 157-133, 54.1%, pooled over two seasons). I say track them, don't
   send them, now:
   - Its pooled replay hides that the script went stale *this* season: +2.0 points a team, 39.6% at 4+ gaps.
   - Live, every NBA team total was an over, and none beat the close.
   - The handoff asked for the lane where loss and close agree. This is the only one.
2. **"Live sides CLV +2.7% is most likely the price part."** The numbers say the reverse. The sides' price part at issue was −1.0%:
   Wagerhouse was *worse* than Pinnacle when they were sent. The line then moved our way, about +1.4 points of win chance from send to
   close. The handicap, mostly college, did that. It is still only +0.5% after the price, so the conclusion barely changes, but the
   reason does. And the NFL part rests on one NFL side, so the NFL stop should rest on history, which it can.
3. **"The NBA live rule only reaches a side or total through a cleared CHECK."** Not live. Both live NBA sides came without a CHECK.
   Oklahoma City came from a news number the agent itself would not stand behind. Stopping CHECK-cleared NBA picks would not have stopped
   either. The fix is to stop NBA full-game, or to let the agent's Pass stop a news-driven pick.

### What research 27 missed

- **The teaser bug.** The lane with the best historical case is off, and no lane-change line went out. Research 27's "no blocker should be
  lifted" did not see this one.
- **Two CLV scales mixed** in research 26, the handoff, and research 27's verdict table.
- **Era.** Pooling NFL 2019-26 and NBA across seasons blurs exactly the change Kylor asked about.

### Is the replay fair to the live engine?

Mostly. It bets at the close at −110, so it gives the live engine no credit for price or timing. But live, the price part is *negative*
on average (−1.1%), team totals pay −115 to −125, and half the picks go out within 6 hours of the start. So live does no better than the
replay on price, and only slightly better on timing. Could a lane do better live than on paper? Only through being early: college sides
picked days ahead, and teasers. That is the case for keeping those two.

## 5. Opinion per lane

Nothing here changes anything. Each line is a yes/no for Kylor. Under decision 0041 the bug fix is the only change allowed without a new
decision.

1. **NFL spreads, totals and team totals: track, don't send.**
   - Why: the script's weight on 2023-26 is −0.35 ± 0.11 (1,682 team-games), and its big gaps are mostly news it cannot see.
   - Option if Kylor wants NFL picks: send an NFL full-game pick only when sourced, unpriced news makes it (the college "news pick" path).
     Tracked first; kill if CLV after the price is below 0 at 40 picks.
2. **College spreads: keep staked as is; too early.**
   - Look again at 60 graded college sides (about Jan 12, end of the extra bowl runs).
   - Keep if CLV after the price is above 0. Track only if it is below −1%.
3. **College totals: keep staked; too early** (5 picks). Same 60-pick look, same numbers.
4. **College team totals: track, don't send.** History is break-even at −110 and live prices are −115 to −125. Seven of 18 cannot be
   graded on the close.
5. **NBA spreads, totals and team totals: track, don't send, from now.**
   - Why: both money and the close agree (0 of 14), and the script's level is 2 points a team high this season.
   - Bringing them back needs a re-fit on this season's level, checked on games it never saw. That is tuning, so it needs Kylor's yes
     under 0041.
6. **NFL props: too early.** Look again at 50 graded. Track only if CLV after the price is below 0 by then. Research 24b's best weight at
   the first read was 0.00, so expect this to be hard.
7. **NBA props: too early.** Same 50-pick look. All 4 graded lost to the close, and the known under-lean (research 24) is still there.
8. **NFL Wong teasers: keep staked; fix `teasers.py:121`** to skip the per-game cap when `game_cap_units` is 0, as `playbook.py:1038`
   already does. Add a test, and name the three tickets made paper in the fix note. Judged at 300 legs as decided.
9. **Method hole: a news number the agent marks Pass can still make a staked pick** (Oklahoma City). Proposal: a news entry counts only
   if the agent did not Pass the same game and market. A yes/no.
10. **Reporting:** add CLV after the price (one scale) to the tracker and the record. No pick changes.

---

## Appendix: every staked pick and teaser ticket

- Kylor's column is from `docs/lanes/TRACKER.md`.
- "CLV after price" is on the one scale from section 1. It is blank where Pinnacle had no close.
- The price part and handicap part are blank for picks made before `price_edge` was stored (Nov 24).
- Generated by `scripts/research28/pick_table.py`.

| Day (UTC) | Sport | Pick | Price | Hrs before | Edge | Price part | Handicap part | Method | Result | Units | CLV after price | Kylor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-23 22:51 | NFL | Washington Commanders team total under 24 | -105 | 2 | 4.2% |  |  | followed | W | +0.48 | +1.1% | bet: same number, stake $20.5 vs $25 sent, 2 wagers on it |
| 11-23 22:59 | NFL | Ja'Marr Chase under 0.5 Touchdowns | +123 | 2 | 4.4% |  |  | followed | W | +0.56 | -2.0% | not bet |
| 11-23 22:59 | NFL | DeVonta Smith under 64.5 Receiving Yards | -114 | 71 | 4.1% |  |  | followed | L | -0.50 |  | bet: as sent |
| 11-23 23:16 | NBA | Donovan Mitchell under 36.5 Pts & Rebs & Asts | -108 | 2 | 4.1% |  |  | followed | W | +0.43 | -3.3% | bet: same number, price -110 vs -108 sent, stake $54.5 vs $12.5 sent, 2 wagers on it |
| 11-23 23:16 | NBA | Coby White under 1.5 Threes Made | +146 | 1 | 4.0% |  |  | followed | L | -0.50 | -2.7% | bet: as sent |
| 11-24 00:02 | NBA | Brook Lopez over 12.5 Points | +118 | 1 | 5.8% |  |  | followed | L | -0.50 | -3.0% | bet: as sent |
| 11-24 00:02 | NFL | Josh Allen over 244.5 Passing Yards | +148 | 73 | 4.0% |  |  | followed | L | -0.50 |  | bet: as sent |
| 11-24 00:02 | NFL | Under 42.5 | -110 | 138 | 4.1% |  |  | followed | W | +0.45 | +0.0% | bet: same number |
| 11-24 00:33 | NFL | Stefon Diggs under 4.5 Receptions | +109 | 1 | 5.1% |  |  | followed | W | +0.48 | -2.2% | bet: same number, price +105 vs +109 sent |
| 11-24 00:33 | NFL | Tennessee Titans +15 | -110 | 137 | 4.0% |  |  | CHECK cleared on "nothing else found" (playbook: nothing found is a hold) | L | -0.50 | +4.2% | bet: same number |
| 11-24 14:02 | NBA | John Collins over 1.5 Threes Made | +182 | 10 | 4.6% | -2.3% | +6.8% | followed | W | +0.81 | -2.3% | bet: as sent |
| 11-24 14:02 | NFL | Under 48 | -110 | 59 | 3.3% | -1.0% | +4.3% | followed | W | +0.45 | +3.6% | bet: same number, stake $10 vs $25 sent |
| 11-24 18:32 | College | Washington St -2.5 | -110 | 101 | 7.3% | +1.8% | +5.4% | followed | W | +0.45 | +5.9% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-24 18:32 | College | South Florida -6.5 | -110 | 98 | 5.4% | -2.4% | +7.8% | followed | W | +0.45 | +0.7% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-24 18:32 | College | Akron +7.5 | -110 | 70 | 5.4% | +0.9% | +4.5% | followed | L | -0.50 | -2.4% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-24 18:32 | College | Over 38.5 | -110 | 94 | 4.1% | -2.4% | +6.5% | followed | W | +0.45 | -6.2% | bet: same number, stake $36.6 vs $12.5 sent, 3 wagers on it |
| 11-24 18:32 | College | Over 37 | -110 | 78 | 4.4% | -0.1% | +4.5% | followed | L | -0.50 | -2.4% | bet: same number, stake $48 vs $12.5 sent, 4 wagers on it |
| 11-24 19:32 | NBA | Orlando Magic team total over 105 | -115 | 4 | 3.7% | -1.7% | +5.3% | followed | L | -0.50 | -3.2% | not bet |
| 11-25 15:02 | NBA | Los Angeles Clippers team total over 111 | -115 | 10 | 3.4% | -3.8% | +7.2% | followed | L | -0.50 | -4.8% | bet: same number, stake $50 vs $12.5 sent, 2 wagers on it |
| 11-25 15:02 | NFL | Under 55.5 | -110 | 27 | 3.2% | -1.3% | +4.5% | followed | L | -0.50 | -3.6% | bet: same number |
| 11-25 16:02 | NBA | Charlotte Hornets team total over 112.5 | -115 | 8 | 3.3% | -3.5% | +6.8% | followed | L | -0.50 | -8.5% | bet: same number, stake $50 vs $12.5 sent, 2 wagers on it |
| 11-25 16:14 | College | Over 39.5 | -110 | 84 | 4.1% | -1.8% | +5.9% | followed | L | -0.50 | -3.5% | not bet |
| 11-25 16:14 | College | Rutgers +3 | -110 | 77 | 4.1% | -5.1% | +9.2% | followed | L | -0.50 | +1.3% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-25 16:14 | College | Stanford +7.5 | -110 | 76 | 4.2% | +0.0% | +4.2% | followed | W | +0.45 | +0.9% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-25 16:14 | College | Boston College +25.5 | -110 | 73 | 3.2% | -0.9% | +4.1% | followed | L | -0.50 | +1.6% | not bet |
| 11-25 16:14 | College | Over 40 | -110 | 52 | 3.0% | -1.9% | +5.0% | followed | W | +0.45 | +1.2% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-25 16:14 | College | Middle Tennessee St -3 | -110 | 75 | 3.6% | -2.1% | +5.7% | followed | W | +0.45 | -2.4% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-25 16:14 | College | Virginia +3 | -110 | 76 | 3.4% | -2.9% | +6.3% | followed | W | +0.45 | +1.7% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-25 17:02 | College | Bowling Green -3 | -110 | 75 | 3.0% | +0.7% | +2.3% | followed | L | -0.50 | +1.8% | not bet |
| 11-26 01:32 | College | Northwestern -2.5 | -110 | 64 | 5.2% | +0.7% | +4.5% | followed | W | +0.45 | +9.5% | bet: same number |
| 11-26 17:38 | NFL | Dallas Cowboys team total under 29.5 | +110 | 4 | 5.7% | +4.2% | +1.5% | followed | L | -0.50 | +3.9% | bet: same number |
| 11-27 16:12 | NBA | Memphis Grizzlies team total over 109 | -115 | 9 | 4.4% | -1.7% | +6.1% | followed | W | +0.43 | -5.3% | bet: same number, stake $24 vs $12.5 sent, 2 wagers on it |
| 11-27 16:12 | College | Wyoming +3.5 | -110 | 25 | 4.6% | -1.7% | +6.3% | followed | L | -0.50 | -2.4% | bet: same number |
| 11-27 16:12 | College | Iowa team total over 22.5 | -115 | 1 | 4.4% | -3.9% | +8.3% | followed | W | +0.43 | -3.9% | bet: same number |
| 11-27 16:38 | College | Ohio +3.5 | -110 | 0 | 4.2% | -2.6% | +6.8% | followed | W | +0.45 | -3.4% | bet: same number |
| 11-27 16:38 | College | Memphis team total under 42.5 | -105 | 4 | 4.6% | -1.4% | +6.0% | followed | W | +0.48 | -0.9% | bet: same number |
| 11-27 18:32 | College | Texas A&M team total over 14.5 | -105 | 6 | 4.2% | -3.2% | +7.4% | followed | L | -0.50 | -3.1% | bet: same number, stake $25.1 vs $12.5 sent, 2 wagers on it |
| 11-27 18:32 | College | Air Force +7 | +100 | 3 | 3.2% | -3.5% | +6.6% | followed | L | -0.50 | +0.0% | bet: same number |
| 11-27 19:32 | College | Utah team total under 45 | +100 | 6 | 3.1% | -1.1% | +4.2% | followed | L | -0.50 | -1.3% | bet: same number, stake $30.25 vs $12.5 sent, 3 wagers on it |
| 11-27 23:32 | NBA | Over 222 | -110 | 0 | 3.5% | -0.5% | +4.0% | followed | L | -0.50 | -5.4% | bet: 0.5 points better |
| 11-28 02:02 | NBA | Golden St Warriors team total over 104 | -115 | 0 | 3.5% | -3.5% | +7.0% | followed | L | -0.50 |  | bet: 10.5 points better, price -123 vs -115 sent |
| 11-28 04:02 | NBA | Washington Wizards team total over 107.5 | -115 | 18 | 3.0% | -1.7% | +4.7% | followed | L | -0.50 | -6.9% | not bet |
| 11-28 15:02 | College | UCLA +4.5 | -110 | 5 | 3.8% | -2.2% | +5.9% | followed | L | -0.50 | -2.4% | bet: same number, stake $62.7 vs $12.5 sent |
| 11-28 15:02 | College | Kentucky team total under 26.5 | -115 | 2 | 5.6% | -1.3% | +6.9% | followed | W | +0.43 | -1.7% | bet: same number |
| 11-28 16:02 | College | Sam Houston St team total over 14.5 | -110 | 3 | 3.5% | -2.4% | +5.8% | followed | W | +0.45 |  | not bet |
| 11-28 16:02 | College | Arkansas St team total over 24.5 | -115 | 4 | 3.3% | -3.5% | +6.8% | followed | L | -0.50 |  | bet: same number |
| 11-28 16:02 | College | Liberty team total under 33.5 | +125 | 3 | 6.5% | +5.6% | +0.9% | followed | L | -0.50 |  | bet: same number |
| 11-28 16:02 | College | Arkansas team total over 16.5 | -125 | 2 | 4.1% | -1.9% | +6.0% | followed | L | -0.50 | -1.2% | bet: same number |
| 11-28 16:02 | College | Maryland team total over 21.5 | +130 | 4 | 7.5% | +6.5% | +1.0% | followed | W | +0.65 |  | bet: same number |
| 11-28 16:02 | College | Georgia Tech team total over 9.5 | -120 | 4 | 5.0% | -2.6% | +7.6% | followed | L | -0.50 | -5.5% | bet: same number |
| 11-28 16:02 | College | South Carolina team total under 22.5 | +120 | 4 | 3.7% | -3.6% | +7.3% | followed | W | +0.60 | -3.9% | bet: 0.5 points better, price -110 vs +120 sent |
| 11-28 16:02 | College | Central Florida team total over 21.5 | -120 | 3 | 6.1% | -2.4% | +8.6% | followed | W | +0.42 | -2.5% | bet: same number |
| 11-28 16:36 | College | East Carolina -2.5 | -110 | 1 | 4.6% | +1.4% | +3.2% | followed | L | -0.50 | -2.4% | not bet |
| 11-28 16:36 | College | Boise St team total under 49.5 | -115 | 6 | 4.8% | -3.5% | +8.3% | followed | W | +0.43 |  | bet: same number, price -105 vs -115 sent |
| 11-28 16:36 | College | Kansas St team total over 24.5 | +100 | 2 | 3.3% | +0.0% | +3.3% | followed | L | -0.50 |  | not bet |
| 11-28 16:36 | College | Notre Dame team total under 39.5 | -105 | 0 | 3.6% | +2.3% | +1.3% | followed | L | -0.50 | +2.3% | not bet |
| 11-28 17:11 | College | Auburn team total over 17.5 | -115 | 7 | 3.4% | -1.6% | +5.0% | followed | W | +0.43 | +2.2% | bet: same number, price -120 vs -115 sent |
| 11-28 17:45 | College | Utah -2.5 | -110 | 151 | 5.5% | -2.4% | +7.8% | followed | open |  |  | not bet |
| 11-28 18:32 | College | Over 47 | -110 | 6 | 3.0% | -1.7% | +4.7% | followed | W | +0.45 | -3.5% | bet: 0.5 points worse |
| 11-28 22:32 | NBA | Oklahoma City Thunder -13 | -110 | 2 | 3.4% | -2.4% | +5.8% | +2.5 pts of news from an adjustment the agent itself called not a reason (Pass) | L | -0.50 | -2.4% | bet: same number |
| 11-29 02:07 | College | Oregon St team total under 27.5 | +120 | 1 | 4.3% | +4.5% | -0.2% | followed | L | -0.50 |  | not bet |
| 11-29 15:02 | NFL | Indianapolis Colts team total over 17.5 | -115 | 3 | 6.1% | +0.1% | +6.0% | followed | W | +0.43 | +1.4% | bet: same number |
| 11-29 16:02 | NFL | Cincinnati Bengals team total under 30 | +100 | 2 | 3.1% | +2.0% | +1.1% | followed | W | +0.50 | +3.9% | bet: same number |
| 11-29 16:02 | NBA | Toronto Raptors team total over 110.5 | -115 | 7 | 3.8% | -2.8% | +6.6% | followed | W | +0.43 | -2.1% | bet: same number, stake $24.5 vs $12.5 sent, 2 wagers on it |
| 11-29 16:02 | College | Buffalo +8 | -110 | 145 | 4.6% | -1.0% | +5.6% | followed | open |  |  | not bet |
| 11-29 16:02 | College | Wake Forest +3 | -110 | 145 | 3.1% | -3.4% | +6.5% | followed | open |  |  | not bet |
| 11-29 16:02 | College | Georgia -9.5 | -110 | 149 | 3.2% | -2.4% | +5.6% | followed | open |  |  | not bet |
| 11-29 16:02 | College | Over 39.5 | -110 | 153 | 4.3% | -2.4% | +6.7% | followed | open |  |  | not bet |
| 11-29 17:32 | NBA | Miami Heat +1 | -110 | 3 | 3.7% | +3.0% | +0.7% | followed | W | +0.45 | -2.4% | bet: same number |
| 11-29 18:32 | NBA | Phoenix Suns team total over 113 | -115 | 3 | 3.3% | -3.2% | +6.4% | followed | L | -0.50 | -3.4% | bet: 0.5 points worse, PAST THE LIMIT, stake $22.5 vs $12.5 sent, 2 wagers on it |
| 11-30 03:32 | College | Georgia Southern -3 | -110 | 116 | 3.6% | -2.0% | +5.5% | followed | open |  |  | not bet |
| 11-30 20:02 | NBA | Detroit Pistons team total over 110.5 | -115 | 4 | 3.1% | -3.3% | +6.4% | followed | open |  |  | not bet |
| 11-30 21:02 | NBA | Sacramento Kings team total over 113 | -115 | 6 | 4.0% | +1.8% | +2.2% | followed | open |  |  | not bet |
| 11-23 22:51 | NFL | Teaser Green Bay Packers 8.0 / Pittsburgh Steelers 8.5 | -110 | | | | | staked 1 unit | legs L/W | | | |
| 11-25 21:02 | NFL | Teaser Washington Commanders -1.5 / Seattle Seahawks 8.5 | -110 | | | | | sent as PAPER by the cap bug (teasers.py:121, cap 0 read as $0) | legs W/W | | | |
| 11-28 01:40 | NFL | Teaser Los Angeles Chargers 8.0 / San Francisco 49ers 7.5 | -110 | | | | | sent as PAPER by the cap bug (teasers.py:121, cap 0 read as $0) | legs L/W | | | |
| 11-30 19:02 | NFL | Teaser Los Angeles Rams 7.5 / Cincinnati Bengals -1.5 | -110 | | | | | sent as PAPER by the cap bug (teasers.py:121, cap 0 read as $0) | legs open/open | | | |

## How to re-run

```
cp data.nosync/engine.duckdb /tmp/r28.duckdb
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research28/live_review.py /tmp/r28.duckdb
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research28/pick_table.py /tmp/r28.duckdb
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research28/history.py
UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research28/nfl_overs.py
```

Variants and slices: 47 live roll-up slices, 16 one-scale CLV slices, 9 candidate cells, 6 history variants (2 windows × 3 sports), 1
descriptive overs table. Nothing tuned.
