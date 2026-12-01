# 32. What the best bettors do, how the games changed, and where the engine stands (Nov 30, 2026)

Asked by Kylor, Nov 30: "deep research here ... make sure this model isn't getting off the rails or drifting", then "make sure the deep
research accounts for new ways the sports are being played ... 4th downs, NBA load management", then "if you think there are better ways to
make this an edge, keep going." Read-only: nothing live changed. Sources: `32a-sources-pro-bettors.md`, `32b-sources-game-changes.md`.
Scripts: `scripts/research32/`.

## The half page

**Is the model off the rails?** The model itself isn't. Its settings haven't been tuned since Nov 25. **The money rules have drifted.** In 8
days, which lanes get sent flipped back and forth four times: everything tracked (0025), everything sent (0026, 0035), props tracked (0038),
every pick sent (0040), most lanes tracked (0044). Each flip followed a few days of results. No pro on your list works that way. Fix:
**no lane changes state again until its written path-back date** (Jan 5 NFL, Jan 12 college team totals, Jan 15 NBA). Bugs can still be fixed.

**Is 55% realistic?** It is the ceiling, not the floor. The best-documented operations (Kyrollos, Starlizard) make about 1-3% on what they
bet, which is 53-54% at −110. 55% sustained is the very top of anything credible, and 58%+ is tout territory. Telling a true 55% from luck
takes about 1,450 bets. The old "send everything" version went 32-34 (48.5%), so it was nowhere near the bar.

**What the pros do that we do, and what we don't:**

| Pro method | Engine today |
|---|---|
| Treat the sharp price (Pinnacle) as right; bet only a specific gap | Yes: every pick is priced against Pinnacle's no-vig line |
| Judge yourself on closing-line value after your book's vig | Yes since 0044: CLV after the price, one scale |
| **Bet early, before the line moves** | **No.** The early-week NFL lane has issued 0 picks since Nov 24 because of a bug (below). Most picks go out in the last 6 hours, and those do worst |
| Bet right after news, before the market | Partly: the NFL news picks and the NBA news-props test |
| Shop lines across books | No: one book. That is a hard limit; every −110 vs −105 costs about 1.2 points of win rate |
| Small fixed stakes, quarter-Kelly or less | Yes: 1 unit or half a unit, about 1-2% of a $2,500 roll |
| Never chase, pass when there's no edge, log everything | Logging yes. Not chasing: **this is where we slipped** (the flips above) |

**Four things found today, best first:**
1. **Bug: the early-week NFL lane can never fire.** It reads the public ratings Sunday night through Tuesday morning. The ratings site
   doesn't post the new week until Tuesday or Wednesday, so the lane only sees last week's games (tonight: 15 of 16 match nothing). This is
   the one lane built on the pros' "bet the opener" method, and research 24 found the line moved toward the ratings 69.5% of the time.
2. **Teasers: the underdog legs carry it; the favorite legs lose.** Since 2018, underdog legs (+1.5 to +2.5) won 78.6% (250 of 318). Favorite legs
   (−7.5 to −8.5) won 68.9% (102 of 148), and 63% since 2024. Break-even is 72.4%. Two independent counts agree. Fewer tickets, better tickets.
3. **Timing: late picks lose.** Picks first issued in the last 6 hours before the start: −1.7% CLV after the price on 23 picks. Picks issued 3+
   days early were about even. The samples are small, but this matches what every pro says.
4. **The games changed, and the market priced most of it.** NFL scoring came back after the 2024 kickoff rule, and the closing total
   has been 1.3 points low since then (overs 53%, not enough to bet blind). NBA rest, back-to-backs and star absences land at about 50% against the
   close, so the market prices load management. NBA scoring this season is about 8 points a game below last season's, which explains why
   the NBA script runs high. Key number 3 hasn't faded; 7 has a little.

**What I'd do (each needs your yes; the first is a bug fix):** fix the early-week lane, test underdog-only teasers on paper beside the
live ones, and add a "first issued" timing test. Hold every lane's state until its path-back date. Details in §5.

---

## 1. The pros on your list, checked

Full notes with links: `32a-sources-pro-bettors.md`. None of the four has an audited public record. What's documented is how they work.

- **Tony Bloom (Starlizard).** A data company prices soccer, mostly Asian handicap, and bets the gap through syndicates. The profit comes from scale
  on a thin margin (reported 1-3% of turnover, from a weak source). The "£600m a year" figure is an untested court claim. Lesson: price the market
  and bet only the gap. We can copy that; the scale we can't.
- **Steve Fezzik.** The only two-time SuperContest winner (2008, 2009; 52-29-3 in 2009). On 85 picks against a field of about 350,
  someone hits about 65% by luck, so the wins prove contest skill, not a betting edge. His stated method: weekly NFL power ratings adjusted in
  points for injuries; bet early because late value is small; "the market is usually closer than we want to admit." No published teaser
  system from him was found.
- **Teddy Covers.** "I'm making numbers" and getting "the best of the number". There is no verifiable record; the 70% claims are marketing.
  Treat him as a media handicapper.
- **Spanky Kyrollos.** The best documented. He started with software finding middles across books, then bots chasing steam across hundreds of
  accounts. Margin 1-2% on very large volume; limited or banned at many books. His stance: "we assume the market number is correct."
  The speed-and-many-books part can't be copied at one retail book. The stance can, and the engine already uses it.

**Methods.** CLV is the accepted process measure, but no primary study proves it predicts profit; a widely quoted "r = 0.85" has no source.
One NBA dataset (Whelan) found only the top tenth of bets by CLV made money, because the book's margin eats a small CLV. That is why
**CLV after the price** (0044) is the right number. Staking: quarter Kelly or less, and no named pro has a documented rule. Props and niche markets
are called softer because limits are low, but that's commentary, not measured.

## 2. How the games changed (and whether the market caught up)

Full notes: `32b-sources-game-changes.md`. My own re-counts: `scripts/research32/eras.py`, `nba_eras.py`.

**NFL**
- **Fourth downs:** the go rate rose from 12% (2015) to about 20% (2021), then 23% in 2025. On 4th-and-1 it went from 43% to 76%. Two-point
  tries are flat at about 9-10% of touchdowns.
- **Key numbers:** 3 still lands about 15% of games (14-17% each season since 2018). 7 fell from about 9.3% to 7.9% since 2023, while 6, 8 and
  2 rose. The 3-to-7 band a Wong teaser buys did not shrink (38.5% before 2018, 39.1% since).
- **Kickoff rule (2024, touchback to the 35 in 2025):** the average start after a kickoff moved from about the 25 to the 30-31. Scoring went
  from 43.5 (2023) to about 46. **The market lagged:** the closing total was 1.26 points under the actual score in 2024-26, and overs won
  381 of 719 (53.0%, ±3.7). That is not enough to bet blind at −110 (52.4% needed). It does mean a totals model must use this
  season's scoring level, not older seasons'.
- **Home field:** the market gives about 1.5-1.8 points, and results have bounced between −0.1 and +2.7 since 2019. The engine's 1.7 is right.
  2026 so far: home teams covered 44% (178 games), which is noise until it lasts.
- **Wong teaser legs by era** (total 49 or lower; break-even 72.4% at Wagerhouse's −110):

| Seasons | All legs | Underdogs +1.5 to +2.5 | Favorites −7.5 to −8.5 |
|---|---|---|---|
| 2018-2023 | 76.3% (279) | 78.9% (180) | 71.7% (99) |
| 2024-2026 (new kickoff) | 74.3% (187), range 67.9-80.7% | 78.3% (138) | **63.3% (49)** |

   This is 2 splits on one question (favorites against underdogs), already flagged in research 14. Favorites have been under break-even for 9 seasons
   in a row as a group, but each split is wide (±7 points). Underdog legs are the edge.

**College**
- Scoring fell from 58.2 (2016) to 52.8 (2026), with the 2023 clock rule cutting about 4.5 plays a game. College totals models should train on 2023+.
- **The transfer portal** cut national returning production by about 23 points since 2021. That fits research 23, where preseason priors made
  weeks 1-4 worse. Shrink preseason priors harder and switch to this season's data sooner.
- **12-team playoff:** in the 2024 first round, home teams went 4-0 against the spread and all four bye teams lost (8 games: an anecdote, not a rule).
  There is no systematic data on bowl opt-outs; price the opt-out when it's announced. The engine's December bowl window (decision 0034) already
  does this.

**NBA**
- **Scoring:** from 100 points a team (2014-15) to about 115 (2025-26). Threes went from 22 to 37-38 a game; pace has been flat since 2019. This season
  (2026-27) is about 8 points a game below last season in our data (225 against 233). The market's October totals were 3.5 points high and caught up by
  November. **That is the "script runs about 2 points a team high" problem from research 29: the season level moved.**
- **Load management:** stars missed 10.6 games a season in the 1990s and 23.9 in the 2020s. The 65-game award rule hasn't clearly
  changed that. Against the close, in our 4,254 games:

| Situation (2025-27) | Home covers |
|---|---|
| Home on 2nd night of back-to-back, away rested | 48.5% (324) |
| Away on 2nd night, home rested | 51.0% (343) |
| Home missing a 28+ minute regular, away not | 50.4% (448) |
| Away missing one, home not | 49.1% (452) |
| Any star out: game went over | 52.3% (1,038) |

   These absences are taken from the box score, so they include late scratches the bettor couldn't know about. Even with that head start, nothing
   beats the close. **The close prices rest and absences.** The only NBA room left is the minutes between an injury report and the line moving,
   at the report times (5 p.m. local the day before; 11 a.m.-1 p.m. on game day). That is what the news-props test lane tries.
- Results spread wider around the line than the engine's `margin_sd` of 12 says (13.7-14.1 points). That setting only drives alerts and
  bet grading, not pick edges (picks use measured landing tables), so it's a fix for accuracy, not a cause of losses.
- **Home court:** about 1.7 points now (2.4-3.1 before 2020). Home teams covered 47-51% against the close every season.

## 3. Our own live data against the pros' rules

`scripts/research32/timing.py`, every graded playbook pick (sent and tracked), CLV after the price:

| First issued before the start | All sports | College | NBA |
|---|---|---|---|
| Under 6 hours | **−1.7% ±1.1 (23)** | −2.3% ±1.0 (14) | −3.3% ±1.1 (5) |
| 6-24 hours | −3.8% ±2.8 (7) | | −5.5% ±2.2 (5) |
| 1-3 days | +1.0% ±4.1 (6) | | |
| 3+ days | +0.3% ±1.8 (13) | −0.1% ±2.0 (11) | |

4 time windows × 3 sports, 49 picks: a lead, not a result. It matches the pros: late value is small, and the late number is the sharpest.

Paper lane L1, "Wagerhouse trailing Pinnacle", is the closest thing to steam-chasing at one book. Its CLV after the price is below zero in all three sports, with the 95%
range below zero (NFL −3.6%, college −1.8%, NBA −2.5%). Wagerhouse isn't slow enough to chase. Kyrollos's method needs many books.

**The early-week lane bug (F1, `picks/paper_lanes.py` `log_f1`).** The window is Sunday 5 p.m. to Tuesday 6 a.m. Mountain. The saved ratings files
(`data.nosync/raw/tracker/NFL_*.csv`) switch to the new week between Tuesday 8 a.m. and Wednesday 5 p.m. (Nov 24 → Nov 25). On Nov 30 the file still
listed week 13's played games, and 1 of 16 matched an upcoming game (Monday night). Issued since Nov 24: 0. Fix options for a build session:
(a) move the window to the first read after the new week appears through Wednesday night, or (b) use the file's `lineopen` column and our
own opener copy instead of waiting. Research 24's 69.5% test should be re-run on whichever window is chosen. Either way it's a bug fix, not tuning.

**NBA news-props test lane:** it is showing edges of 20-30% on some unders (for example De'Aaron Fox under 15.5 at +108: +29.8%). No real prop is mispriced
that much, so the projection is probably over-reacting to who's out. It's a $0 lane at 0-3 so far. Check the redistribution before its 100-pick verdict.

## 4. Drift check

- **Model settings:** unchanged since 0041 (Nov 25). Good.
- **Lane states (the money):** 0025 → 0026 → 0035 → 0038 → 0040 → 0044 in 8 days, plus 0045 six minutes after the review that proposed it
  (research 31). This is the drift. Each step was reasoned, but the samples behind them were days, not seasons.
- **Charter wording:** "at most 1 unit a game" is still on the card and in the charter, although 0041 removed it (research 31). It's a text fix.
- **What the pros would say:** decide the rule, set the sample size, and don't look again until you reach it. The 0044 path-back table already
  does this. The gap is that no rule stops a session from proposing a new lane state before those dates. Suggested charter line (needs Kylor):
  *"A lane's state changes only on its path-back date, or for a bug, or a tripped stop."*

## 5. Better ways to an edge, ranked (none built)

| # | What | Why | Cost | Kind |
|---|---|---|---|---|
| 1 | Fix the early-week NFL lane (F1) | The pros' core method; history says the line moved toward the ratings 69.5% | none: it's $0 until it earns a yes | bug fix |
| 2 | Paper lane: underdog-only Wong teasers, beside the live tickets | Underdogs 78.6% since 2018; favorites below break-even | none on paper. If it holds, fewer tickets at a higher hit rate | test, then money rule |
| 3 | Record "hours before start" on every pick and show CLV by timing on the tracker | Tests §3 properly; if late picks keep losing, send only picks issued 24h+ early | none | measurement |
| 4 | NBA: re-run picks after each injury-report window, and flag picks made before the game-day report | Load management is priced at the report, so the edge is only in that window | some read time | test |
| 5 | NFL totals: check the script's scoring level against the post-2024 level (season-to-date, like T1) | The market was 1.3 points low for three years; our script must not be lower still | none | test |
| 6 | College: shrink preseason priors harder (2027 season) | Portal era; already the 2027 forward test in research 23 | none | 2027 |

**Not worth doing:** chasing Wagerhouse moves after Pinnacle (L1 says no), blind overs, NBA rest or back-to-back angles, middles and arbs at one book.
Line shopping is the biggest edge we don't have. A second book would be worth more than any model change here, but that's your call, not a model change.

## 6. Answers in one line each

- **Off the rails?** The model isn't. The money rules flip-flopped; freeze them until the path-back dates.
- **55%?** It's the ceiling of what's real. Judge it on CLV after the price, and on about 1,500 bets, not one week.
- **New ways the games are played?** NFL scoring is back and the market was slow on totals. The fourth-down revolution didn't kill key number 3. Load
  management is priced by the close. NBA scoring fell this season. Teaser favorites have stopped working; underdogs haven't.
- **Better edge?** Bet earlier (fix F1, measure timing), keep teasers to underdogs, and work the NBA injury-report window. A second book beats all of them.
