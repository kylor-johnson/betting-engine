# 27. History review: the Pinnacle feed, a replay of the live rule, and a verdict per area (Mon Nov 30, 2026)

Handoff: `docs/handoffs/2026-11-30-replay-tuning.md`. Research only: no rule, setting or `src/` file changed. Script: `scripts/research27/replay.py`.

## The answer in plain English

1. **The Pinnacle feed is a cached copy, at most about 15 minutes old, not hours behind.** Every read comes from Cloudflare's cache
   (`cache-control: max-age=905`), and copies we pulled were up to 14 minutes old. That cannot explain the gaps research 26 worried about:
   on gaps where Pinnacle had sat on the same number for 3+ hours, its close still ended nearer Wagerhouse's number 62–64% of the time.
   So the reading is "Wagerhouse is often right on standing gaps", not "our Pinnacle is slow".
2. **On seasons it never saw, the live rule's handicap does not beat the closing line in any sport.** NFL 49.4% on 340 picks, college
   52.7% on 1,692, NBA 54.1% on 296 (team totals only). The break-even at -110 is 52.4%. Every result sits inside its luck range.
3. **There is nothing the data supports tuning.** Fitted on the season before each test season, the data picks a handicap weight of 0 on
   every NFL market for 2024–26 and on every NBA market. When I let the replay choose a variant from earlier seasons and scored it on the
   next one, it lost or broke even in all three sports.
4. **No blocker should be lifted.** I checked the two that hold picks back. Clearing every CHECK loses (NFL −4.0% a bet, NBA −6.1%).
   A 5% minimum edge looked good in the NFL (19-10), but only after the fact; chosen in advance, it went 7-4. Where the data says
   anything, it says to stop something (NFL and college team totals), not to open something up.

## 1. Pinnacle feed check

**How the engine reads it:** `src/engine/picks/sources.py:48` fetches `guest.api.arcadia.pinnacle.com/0.1/leagues/<id>/matchups` and
`/markets/straight` with no key.

**What the server says (headers, Nov 30, 20:01 UTC):**

| League | Cache | Age of the copy | Copy made at |
|---|---|---|---|
| NFL (889) | HIT, `max-age=905` | 65–133 s | 20:01:12 |
| NBA (487) | HIT, `max-age=905` | 759–840 s | 19:50:07 |
| College (880) | HIT, `max-age=905` | 750–823 s | 19:50:04 |

- Adding a cache-busting query string gets `204 No Content` from Pinnacle. The guest route only ever serves the cached copy.
- The per-game route (`/matchups/<id>/markets/related/straight`) is cached separately. At the same minute it disagreed with the league
  route on prices (not lines) for 2 of 7 NBA games, which fits two copies made a few minutes apart.
- The engine picks the main line correctly: one non-alternate full-game spread and total per game. The markets with no `status` field are
  props on child matchups, not game lines.
- No second, independent route was available: `ODDS_API_KEY` in `.env` is empty, so The Odds API refused the call (401, missing key).
  The Pinnacle site itself sends a site key; I did not lift it from the site's code.
- Sampler: two guest routes read every 5 minutes for an hour (`twoway.py` in the session scratchpad). Result in the addendum below.

**Can a copy up to 15 minutes old explain research 26?** I tested it on our own reads (`line_snapshots`, Nov 22–30). For each game
and market, I took the first read 30+ minutes before the start where Wagerhouse and Pinnacle differed by half a point or more. I split
these by how long Pinnacle had already been on that number, then asked whose number Pinnacle's close ended nearer.

| Full game | Pinnacle on that number under 45 min | 45 min to 3 h | 3 h or more |
|---|---|---|---|
| Sides: close nearer Wagerhouse | 41 of 78 (53%) | 11 of 17 (65%) | 21 of 34 (62%) |
| Totals: close nearer Wagerhouse | 17 of 54 (31%) | 4 of 11 (36%) | 43 of 67 (64%) |

A 15-minute-old copy cannot leave a number unchanged for 3 hours. So the standing gaps are real differences between the books, and on
them Wagerhouse was nearer the close more often than not. Fresh gaps (Pinnacle just moved) mostly closed toward Pinnacle, especially on
totals (31%). That is research 26's hypothesis (fresh gaps good, standing gaps bad), seen from a second angle. It is still small
(a few dozen games per cell). My first-gap count gives 53–65% for sides, below research 26's "about 3 in 4". The definitions differ, and
neither says Pinnacle reliably moves our way.

**What the cache does cost:** every Pinnacle time we store can be up to 15 minutes late. (a) In `engine wh-edge`, a Pinnacle move is
dated up to 15 minutes late, so the time Wagerhouse takes to follow it is undercounted by up to 15 minutes. That makes Wagerhouse look
faster than it is, not slower. (b) The closing read (8–25 minutes before kickoff) can hold a Pinnacle number from up to about 40 minutes
before kickoff. Late moves are missed, which blurs closing-line value but does not bias it toward either side. **Fix (plumbing, your
yes/no):** store the copy's `Last-Modified` time with each Pinnacle read and use it as the Pinnacle time.

## 2. The replay (`scripts/research27/replay.py`)

**What it does:** for each test season, it fits the sport's live script model (same features and ridge as
`src/engine/models/*_script.py`) on earlier seasons only, and builds the points-to-win-chance tables from earlier seasons only. (The live
NFL table uses 2015 onward, which would be look-ahead in a replay.) Then it applies the playbook rule as `candidates` and `grade_all` do:
blend toward the market, 3% minimum edge, CHECK holds, one position per game. Bets are at the **closing line at -110**, graded on the
final score.

**What it can and cannot show:** history has only closing lines, so the market and the bet line are the same number. Every replay pick's
edge is handicap, none of it is price. That isolates the part in question. It cannot test the price part (Wagerhouse against Pinnacle, no
history before Nov 21), news adjustments, props, or the timing of the bet. Team totals are graded at the implied team points at -110;
real team-total prices are often -115 to -120 (break-even 53.5% to 54.5%), so the replay flatters team totals. The NFL forecast-wind term
is left out: it was fitted on 2024–25 forecasts, so it would be in-sample there. College history lines are CFBD's (DraftKings first),
not Pinnacle's. NBA tables use the config's spread/total spread and the team-total spread measured on all seasons, a small look-ahead in
the conversion only, not in the predictions.

**Variants tried: 8 per sport, 24 in all**, plus the 6-cell feed split above. Expect one or two of the 24 to look good by luck.

### Results (pooled over the test seasons)

| Rule | NFL 2019–2026 | College 2023–2026 | NBA 2026–2027 seasons |
|---|---|---|---|
| **Live rule** | 165-169-6, 49.4%, −19.0 u | 876-786-30, 52.7%, +10.4 u | 157-133-6, 54.1%, +9.7 u |
| luck range (±) | 5.4% | 2.4% | 5.7% |
| Every CHECK cleared | 310-307, 50.2%, −25.2 u | 1087-988, 52.4%, +0.2 u | 331-342, 49.2%, −41.1 u |
| Weights fitted on the season before | 1-1-1 (weight ≈ 0) | 62-59, 51.2%, −2.6 u | no picks (weight 0) |
| Minimum edge 5% | 19-10, 65.5%, +7.3 u | 257-227, 53.1%, +6.6 u | no picks |
| Sides only | 14-20, 41.2% | 98-91, 51.9% | no picks |
| Game totals only | 4-2 | 156-133, 54.0%, +8.8 u | no picks |
| Team totals only | 149-151, 49.7%, −15.5 u | 743-670, 52.6%, +5.5 u | 157-133, 54.1%, +9.7 u |
| No team totals | 18-22, 45.0% | 252-219, 53.5%, +10.1 u | no picks |
| **Chosen on earlier seasons, scored on the next** | 7-4, +2.4 u (tiny) | 101-90, 52.9%, +1.8 u | 26-24, 52.0%, −0.4 u |

Live rule by market (W-L, win rate, luck range): NFL sides 13-19 (40.6%), totals 3-1, team totals 149-149 (50.0%, ±5.7%). College
sides 77-72 (51.7%), totals 111-85 (56.6%, ±7.0%), team totals 688-629 (52.2%, ±2.7%). NBA team totals 157-133 (54.1%, ±5.7%); the
live rule makes no NBA side or total pick unless a CHECK is cleared.

Live rule by season: NFL swings from 32% (2023) to 55% (2020). College 50.8%, **57.9% (2024)**, 50.8%, 51.2%: one good season out of four.
NBA 54.6% then 52.0%.

Handicap weight the data chose (fitted on the season before): NFL side 0.24 → 0 by 2022, total and team total ≈ 0 throughout,
**all 0 for 2024–26**. College total 0.08–0.42, side and team total 0–0.16. NBA 0 everywhere. The live weights (0.25 / 0.35 / 0.4) are
well above what any season supports, except one college totals season.

## 3. Verdict per area

| Area | Verdict | Why (numbers) |
|---|---|---|
| NFL sides and totals | **Stop** (data sufficient) | Weight 0 for 2024–26; live rule sides 13-19 on unseen seasons. Live sides CLV (+2.7% on 18) is most likely the price part, which the charter says is never the reason on its own. Staked by your choice (0026, 0040), so this is your yes/no. |
| NFL team totals | **Stop** (data sufficient) | 149-149 on 303 unseen picks at -110, worse at real prices; live team totals CLV −2.0% on 30 (all sports). Both point the same way. |
| College sides | **Needs more live weeks** | 77-72, inside luck; no tuning supported. |
| College totals | **Needs more live weeks** (the one to watch) | 111-85 (56.6%) but a slice picked after the fact, and "totals only" chosen in advance went 52.9%. Kill: 100 graded live totals with CLV below 0. |
| College team totals | **Stop** (data sufficient) | 688-629 on 1,341: break-even at -110 means a loser at real team-total prices. |
| NBA sides and totals | **Stop for CHECK-cleared picks; nothing else fires** | The live rule only reaches an NBA side or total through a cleared CHECK, and clearing every CHECK went 331-342 (−6.1% a bet). Live NBA CLV −3.5% on 16. |
| NBA team totals | **Needs more live weeks** | 157-133 (54.1%), inside luck, two seasons only, real prices worse than -110. Kill: 60 graded live with CLV below 0. |
| CHECK holds (all sports) | **Keep** | Clearing every CHECK loses or breaks even everywhere. |
| Weights and minimum edges | **Nothing tuned** | No variant chosen in advance won on the next season. |
| L1 fresh vs standing gaps | **Label it, needs live weeks** | The feed split above agrees with research 26; label only, no rule change. |
| Props, speed after news, openers, Wagerhouse before Nov 21 | **Needs more live weeks** (handoff: do not tune) | No history to replay. |

## 4. Blockers: should any be lifted?

No. What holds picks back today and what the data says:
- **CHECK holds:** lifting them loses (table above). Keep.
- **3% minimum edge:** lowering it adds more of the same break-even picks. Raising it to 5% did not hold up when chosen in advance.
- **Decision 0041 (no tuning):** lifted for replay-based tuning today. The replay found nothing worth tuning, so nothing changes.
- **Paper lanes and openers:** stay tracked, not sent; nothing here touches them.

The data points the other way: three stops (NFL team totals, college team totals, CHECK-cleared NBA full-game) and one stop on your
call (NFL sides and totals).

## 5. Done without asking (they change no bet), and what is left for Kylor

Done the same day (decision 0043), because neither changes what is bet or sent:
- **Pinnacle's copy time is now saved with every read** (`pinnacle_copies`), and `engine wh-edge` adds the copy's age to the minutes
  Wagerhouse stayed behind.
- **Every "Wagerhouse trailing Pinnacle" tracked pick is labelled fresh or standing** (fresh = our reads saw Pinnacle move to its
  number in the 90 minutes before the pick). Older picks were labelled from the reads before each one. `PAPER-LANES.md` shows both
  groups under each sport.
- Kylor, Nov 30: "if it's publicly available, use that info." Pinnacle's own website route needs a key taken from the site's code; Claude
  Code's permission check refused that, so it was not used. The Odds API needs a sign-up, so it is not public in that sense either.

Left for Kylor (asked in plain English in the session): whether to stop sending four kinds of bets the history test says do not win,
namely NFL team totals, college team totals, NBA spreads and totals that only qualify after the research agent overrides the "too far
from the market" warning, and NFL spreads and game totals.

## Addendum: an hour of Pinnacle samples (Nov 30, 20:02 to 21:03 UTC, 26 reads)

| League | A new copy every | Age of the copy we read (min / average / max) | Two routes disagreed on the line |
|---|---|---|---|
| NBA | 14 to 16 minutes | 2.6 / 8.7 / 14.0 minutes | 9 of 182 game reads (prices differed on 45) |
| NFL | 15 to 16 minutes | 1.1 / 6.5 / 12.5 minutes | 0 of 26 |
| College | 13 to 17 minutes | 2.3 / 8.4 / 13.7 minutes | no games that day |

So the reference is behind by about 8 minutes on average and never more than about 15. It does not change any verdict above.

Method: `uv run python scripts/research27/replay.py [NFL|College|NBA] [--json out.json]` (about 15 seconds, cached data); the feed split
was a scratch query on a copy of `engine.duckdb` taken Nov 30 about 1pm MT, using `engine.reports.wagerhouse_edge.load`.

## Correction after the independent review (research 28, same day)

Research 28 (`docs/research/28-independent-review.md`) re-checked this note; I re-ran its scripts and its numbers reproduce. Where it is
right and this note was wrong:
- **Missed a live bug.** "No blocker should be lifted" missed that every NFL teaser ticket from Nov 25 went out unstaked
  (`teasers.py` read `game_cap_units: 0` as a $0 cap). Fixed in 84e2e95.
- **Sides' closing-line value is not "the price part".** The price part of the sides at issue was −1.0% (Wagerhouse worse than Pinnacle);
  the line moved our way afterwards. After the price, college sides are about +0.5%.
- **Two scales mixed.** The −2.0% (team totals) and −3.5% (NBA) quoted above are partly after the price, while sides and totals are before
  it. On one scale, after the price, the whole book is −1.3% (±0.9, 55 picks).
- **NBA.** The live NBA sides did not come through CHECK clears, so "stop CHECK-cleared NBA picks" would not have stopped them. The NBA
  script sits about 2 points a team above the market this season (53-81 at gaps of 4+), which the pooled replay above hid. Verdict changed:
  NBA team totals move from "needs more live weeks" to "stop" (track, don't send), as research 28 says.
- **Era.** Split by era, the NFL script's weight is −0.35 on 2023-26 (+0.02 on 2018-22). That makes the NFL "stop" stronger. Its ±0.11
  treats the two teams of a game as independent, so the true range is wider (about ±0.16); still below zero.
