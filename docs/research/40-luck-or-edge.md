# 40. Luck or edge? The model and its tracked picks (Mon Dec 14, 2026)

Handoff: `docs/handoffs/2026-12-14-luck-or-edge.md`. Read and research only: no `src/`, `ops/`, config, weight, threshold or lane change.
Scripts: `scripts/research40/` (`luck.py`, `props_paper.py`, `gaps.py`, `teaser_cards.py`, `q.py`). Data: a copy of
`data.nosync/engine.duckdb` taken Mon Dec 14, 10:38 AM MT; generated files as of 10:32 AM MT (`TRACKER.md`), 10:02 AM (`PAPER-LANES.md`),
9:02 AM (`SELF-REVIEW.md`).

Two words used throughout:
- **Pinnacle** is the sharpest bookmaker in the world. It takes big bets from professionals and moves its line until they stop, so its
  last line before the start (**the close**) is the best free estimate of each team's true chance.
- **Closing-line value (CLV)** is how much better our bet was than that close, after the price we paid, in points of win chance. Above 0
  means the bet was worth money even if it lost. It is the scorecard because it settles in about 50 picks; wins and losses take thousands.

## The answer

**Nothing to do today. It's luck.** The tracked picks are 28-13-1 since Dec 2, but against Pinnacle's close they were worth −1.1% each
(luck ±1.1) after Wagerhouse's price. They won 28.5 games where the close expected 21.5. That gap is just outside the luck range (±6.5).
Half of it is seven straight totals overs in a fortnight when games broadly went over. Across about 200 cuts the repo and this note look
at, chance alone would put about 5 above luck. I found 3.

**Wagerhouse being slow is not what costs us CLV. Its −110 price is.** CLV is measured against Pinnacle, so a slow book helps. At the
minute we picked, Wagerhouse's number was better than DraftKings', FanDuel's, BetMGM's and Pinnacle's own on the same picks. The number
was worth +0.7%. Then −110 took 2.2%. Our handicap added nothing: Pinnacle's own line at the minute we picked had already priced
everything the model saw (−0.05%, ±1.0).

**The one real edge is the one you're already betting: underdog teasers.** It comes from how Wagerhouse prices them, not from out-handicapping anyone.

## Verdict per lane

"Wins the close expected" adds up Pinnacle's closing chance of each bet. More wins than that, with CLV at or below zero, means luck.
Units are at each pick's own size. The luck range is two standard errors either way.

| Lane | Verdict | The numbers | When it can be told apart |
|---|---|---|---|
| NFL spreads and totals | **luck** | 15-12-1, +1.04 u. CLV −0.3% on 28 (±1.4). Won 15.5, the close expected 14.3 (±5.3) | About 100 tracked picks with a close: at ~10 a week, mid-February, if the playoffs give enough games; likely not this season |
| NFL team totals | **luck** | Sent 3-1, +2.6% on 4 (±1.5). Tracked 4-4, −0.2% on 8 (±1.8). Self-review fit 0.18 (−0.66 to 1.03) | Same NFL clock. The Jan 5 look will have about 20 |
| College spreads and totals | **luck** | Sides 15-10, CLV −0.3% sent / −3.4% tracked. Totals 7-2 but −1.9% on 9: won 7 where the close expected 4.5 (±3.0) | Not this season (about 20 more before Jan 12). In 2027 |
| College team totals | **luck** | 10-9, −1.8% on 12. Research 27's replay: 688-629, break-even at −110, a loser at team-total prices | Already told: it loses at Wagerhouse's −115 to −125 |
| NBA full-game | **luck** | 17-15, +0.05 u. CLV −2.0% on 31 (±1.5). Team-total weight moved to 0 today | About 100 with a close: late February at ~9 a week |
| NFL props | **luck** | 978 paper suggestions (every model version): 489-489, −34.6 u at Pinnacle's price (luck ±63). CLV −2.7% (±0.2) | Already told apart: no edge |
| NBA props | **luck** | 1,858 paper suggestions: 940-918, −82.5 u at Pinnacle's price (luck ±82.5). CLV −2.7% (±0.1). Overs alone −3.0% on 445 | Already told apart: no edge |
| NFL underdog teasers (sent) | **something** | Live underdog legs 10-2 since Nov 23 (6-0 since Dec 1). At 79% the expected count is 9.5, so it's in line. History: 352-95 (78.7%) since 2015, above the 72.4% needed in every era. Wagerhouse still paid −110 on the Dec 7 and Dec 9 tickets | Live alone needs about 140 legs (2-3 seasons). The case rests on history plus a pricing reason (below) |
| Wagerhouse trailing Pinnacle (paper) | **luck** | 85-88. CLV −2.2% on 177 (±0.6): it loses beyond luck. Standing gaps −2.4% on 143 | Already told: it loses |
| └ of which fresh gaps | **too early** | 20-13. CLV −1.2% on 34 (±1.2); worth +1.5% on the number before the price | At best break-even. 150 graded is a season away |
| Early-week NFL (paper) | **too early** | 10-10, −0.7% on 20 (±1.3) | 150 graded: next season |
| NFL halves and team totals (paper) | **luck** | 7-11, −2.0% on 18 (−3.0 to −1.0) | Already below zero beyond luck |
| College openers (paper) | **luck** | Sides 26-14-1 (65%), but the line moved 0.10 points *against* us on average | The record is luck by its own measure |
| NBA news-timed props (paper) | **luck** | 17-20, CLV +0.1 points on 37 against a pass bar of +4 | 100 graded |

**How many picks before a real edge shows.** CLV per pick varies by about 3.5 points of win chance. A true +1% edge needs about 50 picks
to clear luck, and about 100 to show reliably. A true +2% needs about 13 and 25. On wins and losses alone it takes about 10,000 and
2,500. So the written review dates (NFL team totals Jan 5, college Jan 12, NBA Jan 15) can catch a lane that is badly worse than the
close. They can't confirm a +1% lane. Expect most of them to read "inside luck: extended".

## Your premise, tested: is Wagerhouse's slowness the problem?

You said CLV is hard "bc it's an offshore book and way less updated". The data says the price is the problem, not the slowness.

1. **The number against the price.** On 61 sides and totals, the number we got was +0.7% better than Pinnacle's close (±0.9). Wagerhouse's
   −110 needs 52.4%, which costs 2.2 points. That leaves −1.4% after the price. Team totals and props: +0.4% on the number, −1.6% price,
   −1.2% after. Every pick needs about 2.4 points just to break even, and nothing we pick gets more than about 0.7.
2. **Other books would have been worse on these picks.** Same picks, same Pinnacle close, at each book's number and price at the minute
   we issued:

   | Taken at | Picks quoted | CLV after that book's price |
   |---|---|---|
   | Wagerhouse | 61 | −1.4% (±0.9) |
   | DraftKings | 61 | −2.1% (±0.9) |
   | FanDuel (from Dec 3) | 11 | −2.4% (±2.8) |
   | BetMGM (from Dec 3) | 14 | −2.5% (±1.5) |
   | Pinnacle at issue, its own price | 59 | −1.9% (±0.9) |

   The engine picks where Wagerhouse looks good, so other books will look worse on these picks. That bias is expected. The point
   stands: Wagerhouse handed us the best number, and the bets still lost to the close.
3. **The handicap alone.** Pinnacle's own number at the minute we picked against its close, price left out: **−0.05% (±1.0) on 59.**
   The model can't tell where Pinnacle's line will go. All of the +0.7% "on the number" was Wagerhouse being off Pinnacle when we read it.
4. **Is Wagerhouse slow, or shading on purpose?** I took the first read of every game and market where the two books differed: 539 gaps,
   NFL, college and NBA, Nov 21 to Dec 14 (`gaps.py`).
   - Wagerhouse moved toward Pinnacle by the start on only 17% of them, so yes, it is slow. But Pinnacle's close ended nearer
     Wagerhouse's number 44% of the time. Many gaps are Wagerhouse holding a number it is happy with, not lagging.
   - **Standing gaps** (Pinnacle hadn't moved in 90 minutes; 464 of 539): Wagerhouse's better number was worth +0.4% (±0.4) on the
     line, −2.0% after −110.
   - **Fresh gaps** (Pinnacle just moved; 75): worth +2.1% (±1.0) on the line, −0.4% (±1.0) after −110. That is real staleness, worth
     about the price and no more. It also comes about 25 times a week across three sports, at our read times.
5. **Pinnacle's cached copy doesn't make gaps fake.** Gaps read on a copy 10+ minutes old were worth +1.9% on the line (±0.9, 77 gaps).
   Gaps read on a copy under 5 minutes old were worth +0.7% (±0.7, 92). An old copy did not turn real gaps into phantom ones.
   Copy age is unknown for 311 earlier gaps.
6. **Timing.** CLV after the price by how early the pick was first issued, sent and tracked together: under 6 hours −1.3% (38),
   6-24 hours −1.4% (23), 1-3 days −1.1% (13), 3+ days −1.1% (31). No timing beats the close.

## Where an edge can come from at Wagerhouse

**My call: for straight bets, the book's price is the limit. The edge at Wagerhouse is where its pricing grid is flat but game results
aren't, and that means the 2-team 6-point teaser.**

- **Why straight bets can't win here.** A side or total at −110 must beat Pinnacle's close by 2.4 points of win chance (52.4% against
  about 50%). Research 32 puts the long-run ceiling for the best handicappers near 55% against the spread. Pinnacle prices near 1-2%
  margin because its line is already that sharp. Our handicap's value on Pinnacle's own number is zero (−0.05%). Wagerhouse's stale
  numbers average +0.6%, and only fresh gaps reach about +2%. No free-data model has shown a 2.4-point edge on games it never saw: every
  held-out input check reads "the close already has it", and replays find a weight near zero (research 27-29). The money is lost before
  the game starts.
- **Why teasers are different.** A 6-point teaser moves an underdog from +1.5 or +2.5 to +7.5 or +8.5, across both 3 and 7, the two
  margins NFL games land on most. Wagerhouse knows key numbers on straight bets. On your own tickets it charged 20-25 cents for a half
  point on or off 3 and 7:
  - Texans −2½ at −130, off 3;
  - Jets +7 at −135, onto 7;
  - Oregon −3 at −135;
  - North Carolina −7 at −130.

  Yet it charges the same −110 for every 2-team 6-point teaser, whether or not the 6 points cross 3 and 7. That flat price is the
  mispricing. Underdog legs have won 352-95 (78.7%, luck 74.9-82.6%) since 2015 against 72.4% needed. That is about +18% a ticket: a
  1-unit ticket ($50) returns about +0.18 units (+$9) on average.
- **Wagerhouse's other teaser cards are worse for the same legs** (`teaser_cards.py`; prices from your own tickets):

  | Card | Price | Each leg needs | Underdog legs since 2015 | Ticket return |
  |---|---|---|---|---|
  | 2-team 6-point | −110 | 72.4% | 78.7% | **+18%** |
  | 2-team 6.5-point | about −120 | 73.9% | 79.2% | +15% |
  | 2-team 7-point | about −140 | 76.4% | 80.5% | +11% |

  The 6-point card at −110 is the right one. The extra half point or point costs more than it adds.
- **The limits.** It is 1-2 tickets a week, and the edge is real but small in dollars. It lives only as long as Wagerhouse keeps −110.
  Every ticket already says to check that, and the kill rule stops sending if it changes.
- **The only other candidate is news speed, and it measures at break-even at best.** Fresh gaps are +2.1% on the line against a
  2.4-point price. To clear −110, the engine would have to see news before Pinnacle's own copy moves, which is a matter of minutes. The
  Jan 5 news-desk review ("first on QB news more often than behind, 10+ events") is the right test. Nothing here says to build more
  before it.

The model lanes are still worth running tracked, as a record of what the model thinks, read on CLV. They aren't a path back to money at
Wagerhouse's straight-bet price unless one of them shows +2.4% on the close, and none is near that.

## The bright spots, one by one

| Bright spot | Record | Backed by CLV? | Read |
|---|---|---|---|
| Tracked run since Dec 2 | 28-13-1, +6.3 u | No: −1.1% on 42 (±1.1). Won 28.5, the close expected 21.5 (±6.5) | Just outside luck on wins, but totals overs went 7-0 in it. Across the candidate games, totals went over 41 of 68 since Dec 2 against 41 of 95 before (NFL 13 of 19, college 5 of 6). That is the scoring, not the model. Without the totals: inside luck |
| NBA props overs | 31-19, +9.2 u | No: −2.7% on 48 | Two days of one new model version, graded at Pinnacle's price (which you can't get). All versions, overs: 247-246, −10.1 u, −3.0% on 445 |
| NFL team totals sent | 3-1, +2.6% on 4 (±1.5) | On 4 picks | The one CLV cut above luck, on 4 picks. Tracked since: 4-4, −0.2% on 8. Expect a few cuts like this by chance (see below) |
| College totals | 7-2, +2.2 u | No: −1.9% on 9 | Won 7, expected 4.5 (±3.0). College games went over 5 of 6 since Dec 2 |
| Picks issued 1-3 days early | Sent +1.0% on 6 | No: −1.1% on 13 sent and tracked together | Inside luck, below zero |
| NFL totals weight in the self-review | Fitted 1.43 (0.06 to 2.80) on 37 | It's a fit, not CLV | The one fitted weight above zero, in the same fortnight NFL games went over 13 of 19. A model leaning over gets credit for that. At 40 graded, check that the fit survives with the scoring level taken out before reading it as skill |
| Underdog teaser legs | 10-2 live | No CLV scale; judged on result against a known base rate | In line with 79%. The evidence is the 352-95 history and the pricing reason |

## Count the looks

The generated reports show about 120 cuts: the tracker's CLV and timing tables (30), the playbook record (24), the paper lanes (15
graded rows), the self-review's weights and inputs (30), plus news props and college openers. This note adds about 80: 45 playbook rows,
24 props rows, 12 L1 rows, 25 gap rows. Call it 200. At two standard errors, chance alone puts about 2.5% of honest zero-edge cuts above
luck on the good side, so about **5 false bright spots should exist**. I found 3:
- the tracked run's wins against the close;
- NFL team totals sent on 4 picks;
- the NFL totals weight.

That is about what chance alone would give. Many cuts sit beyond luck on the bad side, and they all point the same way: −110 costs more
than the number gains. Props are −2.7% on 2,308 with a close; Wagerhouse-trailing is −2.2% on 177; every playbook pick together is −1.3% on 112
(±0.7). The teaser lead is not one of the 200. It came from a stated rule tested on 11 seasons, and it held in every era (research 33).

## Red team: the case for "we're finding something"

**The case:** every sport has a winning record (NFL 15-12-1, college 32-21, NBA 17-15), and the tracked picks beat the close's
expectation by 7 wins, just past luck. Picks issued 3+ days early went 19-11-1. The NFL totals weight is the first fit above zero. A
handicapper who keeps winning more than the close predicts might know something the close doesn't.

**Why it loses:**
1. A real handicap edge shows up in the line first and the results later. Here the line went the other way: CLV after the price is
   negative in every sport, every timing bucket and both eras. Pinnacle's own number at issue predicted none of the move (−0.05%).
2. The extra wins sit in one place, totals overs, in a fortnight when overs hit broadly (60% of candidate games since Dec 2 against 43%
   before). The close can't price a scoring spurt that hasn't happened yet, and neither did our model.
3. The bigger samples of the same models say zero:
   - props, −2.7% on 2,308 suggestions with a close;
   - replays of 2023-26, a weight of about 0 (research 27-29);
   - the self-review's held-out input checks, "the close already has it" on every NFL and NBA input.
4. Three bright spots in 200 looks is what chance produces.

**Where the red team wins:** teasers. That lane is already sent.

## Questions for you

1. **Keep teaser tickets at 1 unit until 100 live underdog legs?** Example: Washington +8.5 / Jets +8.5 (the Dec 9 ticket), 6-point teaser
   at −110, 1 unit ($50) to win $45.45. At 2 units ($100) each ticket would average about +$18 instead of +$9. But luck over the ~12 tickets left this
   season is about ±6 units at 1 unit and ±13 at 2, and the NFL 10-unit stop counts tickets. My lean: **yes, keep 1 unit.**
2. **Should the 9am recap lead each tracked lane with its CLV after the price, and the record second?** Example: today's line would read
   "tracked since Dec 2: −1.1% against the close (luck ±1.1), 28-13-1, +6.3 units" instead of leading with "32-17-1". My lean: **yes.**
   The record is what makes luck look like an edge. This is a display change in `src/`, so it needs a build session and a decision note.
3. **Should the props "paper suggestions" line show every model version, with its CLV, instead of resetting at each new version?**
   Example: the NBA line would read "1,858 suggestions, 940-918, −82.5 units at Pinnacle's price, −2.7% against the close" instead of
   "59-47, +5.8 units". My lean: **yes.** Today's line restarts its count at each model version and grades at Pinnacle's price, which
   you can't bet, so a two-day hot streak reads like a lead. Also a `src/` change.

## Method notes and what I did not measure

- **The record was rebuilt from the database, not the markdown** (`luck.py`): 122 graded playbook picks (`playbook_picks` joined to
  `playbook_grades`):
  - staked Nov 23 to Dec 2: 75 picks, 38-37;
  - tracked before Dec 2: 5 picks, 3-2;
  - tracked since: 42 picks, 28-13-1.

  The tracker's 78 sent and 50 tracked also count teaser tickets: 3 sent (2-1) and 3 tracked at $0 (1-2). The counts match.
- No news pick has been issued yet: no playbook pick's reason mentions news. So I couldn't judge the news-pick kind on its own.
- **Expected wins:**
  - sides and totals: 0.5 plus the stored win chance on the line (pushes count half);
  - team totals and props: CLV plus the chance the price needed.

  The luck range on wins is two standard deviations of that sum.
- **Props paper suggestions are graded at Pinnacle's first-seen price.** The close is Pinnacle's last no-vig read at the same line; a
  different closing line is left out, which covers about 89% of NBA and 67% of NFL suggestions. Wagerhouse's prop prices can't be read
  (Bet Builder), so props after Wagerhouse's price are unmeasured, and would be worse.
- **The other-books comparison** uses each book's last read at or up to 3 hours before our first issue, judged on the pick's own
  Pinnacle close and the engine's landing tables. FanDuel, BetMGM, bet365 and BetRivers start Dec 3 (Action Network), so "best of five
  US books" is mostly DraftKings before Dec 3. Team totals and props have no other-book lines.
- **Gaps** (`gaps.py`): only the first read of each gap per game and market, so one long-standing gap counts once. "Fresh" uses the
  engine's own 90-minute rule.
- **Overs share:** from `playbook_candidates`, the games the engine priced, not every game played.
- **The teaser history** uses nflverse closing lines from 2015, totals 49 or under, regular season and playoffs. Pushes count as losses,
  the cautious reading. The 6.5- and 7-point prices are inferred from your tickets' to-win against risk (−120 and −140). Legs on one
  ticket or one Sunday are not independent.
- **Not measured:**
  - whether 3-team 6-point tickets are offered or what they pay;
  - Pinnacle's live (uncached) line;
  - whether the NFL totals weight survives with the scoring level taken out; that needs the 40-graded look.

## Addendum (Dec 14, later): how to test the model so it isn't about luck, and the teaser stake

Kylor, after the note: "what i am trying to figure out is how we get this in a place where it's not all about luck, so we can truly test if
the model is working." Questions 2 and 3: yes, built as decision 0061. Question 1: "i am willing to do 1.5 unit plays, but only if there
evidence ... some kind of way to mathematically figure that out": answered by decision 0062's rule.

### You can't take luck out of results, so take results out of the test

A final score is mostly noise: an NFL side lands about 13.5 points from the line on a typical game. Pinnacle's line between the minute we
price a game and the close moves about one point. So test the model on the line instead of the score:

**The move test** (`scripts/research40/movetest.py`). For every game and market the model priced, not just its picks: how far was our own
number from the market's when we first priced it, and how much of that gap did Pinnacle's close move toward us? If the model knows
something the market hasn't priced yet, the close comes our way. If it doesn't, the close ignores us. Three things make it the right test:

1. **It is 100 to 500 times less noisy than the score.** In the table, "how many times noisier" is how many more games the final-score
   version needs for the same certainty. A verdict needs about 100 games a market, not thousands.
2. **It covers every game the model prices,** about 1,000 full-game markets and 6,400 props in three weeks, instead of the 1-2 picks a
   day that get issued.
3. **It tests the model alone.** Wagerhouse's price is left out. Whether an edge clears −110 is then separate arithmetic.

| Sport | Market | Games | Share of our disagreement the close agreed with (luck) | Same fit on the final score (luck) | How many times noisier the score is | Verdict |
|---|---|---|---|---|---|---|
| NFL | side | 48 | −0.01 (±0.08) | +0.20 (±0.92) | 124x | inside luck, near zero |
| NFL | total | 43 | +0.01 (±0.16) | +1.43 (±1.37) | 78x | inside luck, near zero |
| NFL | team total | 34 | +0.07 (±0.10) | +0.18 (±0.85) | 71x | inside luck |
| NFL | prop | 1,421 | +0.02 (±0.01) | +0.20 (±0.27) | 371x | a sliver, beyond luck |
| College | side | 106 | +0.01 (±0.04) | +0.08 (±0.63) | 218x | inside luck, near zero |
| College | total | 80 | +0.02 (±0.06) | +0.55 (±0.71) | 142x | inside luck, near zero |
| College | team total | 39 | +0.07 (±0.09) | +0.52 (±0.67) | 57x | inside luck |
| NBA | side | 69 | +0.10 (±0.09) | +0.02 (±1.14) | 160x | just above luck, one of 11 looks |
| NBA | total | 109 | −0.09 (±0.06) | −0.19 (±0.65) | 108x | points the wrong way |
| NBA | team total | 93 | −0.02 (±0.05) | −0.31 (±0.56) | 128x | inside luck, near zero |
| NBA | prop | 4,986 | +0.05 (±0.01) | +0.14 (±0.20) | 500x | a sliver, beyond luck |

**What this already says, with no luck in the way.**
- The full-game models (NFL, college, NBA) see nothing the market doesn't learn on its own. College sides, for example: at most 5% of our
  disagreement shows up in the close (+0.01, ±0.04).
- NBA totals point the wrong way.
- The props models see a sliver first: 5% of the gap in the NBA, 2% in the NFL. That is real but far too small to bet. A 10-point
  disagreement buys half a point of win chance against a 2.5-point price.
- The one to watch is NBA sides (+0.10, ±0.09), right at the edge of luck and one of 11 cuts.

The NFL totals weight that looked promising on the final score (+1.43) shows nothing on the line (+0.01). Read that as the scoring
fortnight, not skill.

**What "the model is working" would look like, as a number.** A pick has to beat the close by about 2.4 points of win chance at −110.
The engine's own numbers disagree with the market by roughly 12-17 points of win chance on the picks it issues (the claimed handicap edge,
+5.3%, divided by the 0.25-0.4 blend weights). So the close needs to agree with about **0.2 (a fifth) of our disagreement** before a
market can pay at Wagerhouse. Everything above is 0.1 or less. That bar can be judged on about 100 games a market: weeks, not seasons.

**How this becomes the engine's scorecard** (a build, with Kylor's yes):
1. Log every game and market the model prices, both sides' numbers, at the first read and at the close. Today the candidate log keeps only
   graded candidates, about half the games.
2. Every Monday the self-review prints the move-test table above, per sport and market, with its luck range. That is one number per lane,
   fixed in advance, so no new cuts.
3. The way back to money (decision 0054) becomes three gates in order:
   - the move test at 0.2 or more, beyond luck, on 100+ games;
   - then CLV after the price above zero on that lane's tracked picks;
   - then Kylor's yes.

   The win-loss record is never a gate.
4. Every model change is judged by whether it raises the move-test share on games it never saw. That is how the model gets better
   without waiting for results.

### The teaser stake: the math behind 1.5 units (`scripts/research40/teaser_stake.py`, decision 0062)

- **Leg rate:** underdog legs won 362 of 459 (78.9%, history plus live). Luck ±3.8 points, so the pessimistic end is 75.1%.
- **Kelly:** the stake size that grows money fastest when you know your edge. At 75.1% a ticket wins 56.3% at 0.909 to 1, so full
  Kelly is 8.3% of the bankroll. Pros bet a quarter of Kelly or less when the edge is estimated, which gives **2.1%** a ticket. Using
  only 2023-26: 1.4%.
- **So the rule is: a ticket = 2% of your betting bankroll**, rounded down to a half unit, between 1 and 1.5 NFL units.
  - **1.5 units ($75) is warranted if your betting bankroll is $3,600 or more.**
  - At the $2,500 placeholder in the config, it stays 1 unit ($50).
- **What 1.5 units does for the rest of this season** (about 12 tickets, 20,000 simulated seasons):
  - average +3.4 units at the historical rate, +1.3 at the pessimistic rate;
  - the middle 90% of seasons ends between −3.7 and +10.6 units;
  - the 10-unit NFL stop trips 0.5% of the time, and 1.5% at the pessimistic rate.

## Addendum 2 (Dec 14, 11:30 AM MT): key numbers on totals, and Sharp's two early overs (red team only)

Kylor's question: Sharp sent Bears Over 53.5 (0.75 units) and Bengals Over 53.5 (1 unit) first thing this morning. Part of the reason is
his projection, and part is that 53.5 wins a 30-24 final where 54.5 loses. Are there key totals to grab early? He sent five pages. Sharp
is a red team here, never an input.

**The pages.**
- **Spirit Sports.** Key totals 44, 41, 51, 47 at about 3.2-3.8% each. 54 at 2.05%, 53 a "valley" at 1.38%. No sample, dates or source
  given.
- **Covers.** 2004-13 against 2014-23. 51 at 3.9%, 54 at 2.3%, 53 at 1.3%. "The most frequent totals appear about 4% of the time."
  Mentions the 2015 extra-point move, not the 2024 kickoff rule.
- **Sports Insights.** Spreads only (3 at 18.7%, 7 at 11.5%, since 2003). Its own text and table disagree on the count of 3s (411
  against 479).
- **Statz.ai.** Both pages refused the fetch (403), so I couldn't read them.

**Our own count** (`scripts/research40/key_totals.py`, nflverse finals and closing totals):

| Exact total | Every game, 2015-2023 | Every game, 2024-2026 | Games closing 51.5-56.5, since 2015 (299) |
|---|---|---|---|
| 51 | 3.8% | 4.2% | 4.7% |
| 53 | 1.3% | 1.5% | 3.0% |
| 54 | 2.4% | 1.7% | 3.7% (luck ±2.2) |
| 55 | 2.5% | 1.5% | 3.3% |
| 44 | 3.6% | 3.6% | — |

**What this means.**
- Key totals are real but weak. The best ones land about 4% of the time. On spreads, 3 lands about 15% and 7 about 9%.
- Over 53.5 instead of 54.5 is worth about 2-4 points of win chance, roughly one whole −110 margin. So the half point matters about as
  much as the juice. 51 is the bigger key total; 52.5 against 53.5 is worth little.
- The engine already prices every total and grades its CLV on landing tables built from real NFL finals, so key numbers are in our
  numbers.
- What we lack is a total projection that is right before the market moves. The move test says our NFL totals don't have that yet
  (+0.01, ±0.16).

**Sharp's two picks against what we read** (11:28 AM MT):

| Game | Our first read today | Pinnacle now | Wagerhouse now |
|---|---|---|---|
| Bears at Bills | 54.5 (10:02 AM) | 54.5 | 55 |
| Bengals at Panthers | 54.5 (8:02 AM) | 55 | 55.5 |

- If Sharp got 53.5, he is already 1-1.5 points ahead of Pinnacle, worth roughly 4-7 points of win chance at these landing rates.
- Our first reads already had 54.5 everywhere, and Wagerhouse now sits half a point worse than Pinnacle on both. 53.5 was gone by the
  time a reader of the morning email could bet it.
- Published picks move lines through their followers' money, so part of that move may be his subscribers rather than his model. The
  data can't separate the two.
- Our own script has Bears-Bills at 53.2 against a market of 54.4, an under lean, and our totals model has no shown skill.
- Read: the value in "early projection + key number" belongs to whoever bets before the move. Chasing these at 55.5 would mean paying
  for the move, not getting it.
