# Where the engine goes next: a point of view (Dec 2, 2026)

Nothing live changed. Scripts: `scripts/direction/` (database copy at 16:55 MT, read-only; nflverse 2016-2025).

## 1. The answer in five lines

1. **Nobody beats Pinnacle's close with a box-score model, and ours don't.** On games they never saw, every game and props model adds about zero over the close (NFL spreads below zero: −0.43). Stop asking a model to out-handicap the close.
2. **Wagerhouse lagging Pinnacle is not an edge by itself.** Tracked picks that bet the lag: −2.4% win chance after Wagerhouse's price, on 96 picks.
3. **The data shows room in two places.** Underdog teaser legs: 79.2% on 336 legs since 2018, against a 72.4% break-even, in every era. NFL injury news between Wednesday and Friday, where Pinnacle takes hours to days. NBA news is gone from the line in about 10 minutes.
4. **So the engine becomes:** Pinnacle's number as the base, plus an NFL news desk that turns practice reports into a chance he plays times what he's worth, plus a teaser-leg filter. The game models stay only as tracked $0 benchmarks.
5. **Money comes back one lane at a time,** only when its tracked picks clear the number written below.

## 2. What to stop

- **Blending our game number toward Pinnacle as a pick source, in every sport.** The fitted weight is about 0, so the "edge" on each pick was mostly the pull.
- **NFL and NBA props models.** No information beyond Pinnacle: NBA on 2,796 props, NFL best weight +0.21 with a range of −0.15 to +0.50.
- **Any NBA news path.** Pinnacle moves within about 10 minutes of the post, and our relay runs 3-15 minutes behind it. A who's-out input didn't help either (−0.04 ± 0.07).
- **The lane that bets Wagerhouse when it trails Pinnacle.** It is below zero beyond luck (point 2).
- **Treating ESPN status-tag changes as news.** Caleb Williams: the "he's fine after X-rays" post landed at 3:24 pm MT, 38 minutes *before* ESPN's Questionable tag. The engine read the tag and ignored the post.
- **Sessions spent on losing lanes and flipping lane states.** Tracking at $0 is automatic and stays. Research time goes to section 3.

## 3. What to build, in order

**Step 1. Honest scoring and count-once news (bug fixes plus one yes).**
- Each status change is counted once: by the market, the model or the news, never zero times or twice.
- Grade sides and totals on Pinnacle's closing price as well as the line (question 2 below).
- Add a results check beside closing-line value, because stats models can earn closing-line value while losing.
- **Test:** the Williams replay adds 0. Herbert's and Purdy's Wednesday replays move our number the right way. The tracker is re-stated.
- **Money number:** none. This step makes the yardstick trustworthy.

**Step 2. The NFL news desk, quarterbacks first.** This is the main bet on the future. What I measured:
- **The window is real but narrow.** I listed 14 real starting-QB news items since Nov 22, before looking at any line, and checked each against our own reads.
  - In 5, Pinnacle had already moved by our first read.
  - In 3, it moved half a point or more only after it.
  - In 6, it never moved our way.
  - The 3 we were first on were worth 1 to 4.5 points. **Herbert**, "did not practice Wednesday (concussion)", 1:18 pm MT: our read came 2 minutes later, with Pinnacle at Chargers −1 and Wagerhouse at pick'em. Pinnacle moved Thursday afternoon (+1.5) and closed +3.5. **Purdy**, "won't practice Wednesday": Pinnacle moved half a point in 16 minutes, then nothing until he was ruled out Friday night. It closed 4 points from where it started. Three cases are an anecdote, not a test.
- **Base rates, nflverse 2016-2025.** "Regular" means 50%+ of snaps in his last 3 games. Luck range is 2 standard errors.

  | Situation | Plays Sunday |
  |---|---|
  | Regular with a new concussion (played last game, on this week's report) | **36%** ±3 (777) |
  | ... Questionable on Friday, no practice Friday / limited / full | 19% ±17 (21) / 64% ±11 (81) / 86% ±8 (74) |
  | QB starter with a concussion, any week | 37% (81) |
  | QB starter, played last game, Questionable, limited Friday | 57% ±10 (108) |
  | QB starter returning from a missed game, Questionable, limited Friday | 38% ±13 (56); off the report after a full practice 77% ±9 (98) |
  | Any regular listed Questionable | about 72%, flat since 2016 |

  - **Fannin** (Browns tight end, concussion, out Wednesday): about 1 in 3 plays. Your read, "probably bad", is right. A tight end barely moves a spread; it matters to props and totals.
  - **Purdy** (back from a missed game, limited Wednesday): about a coin flip leaning no until Friday's report. Pinnacle didn't move on either post, so it agrees.
- **Line move, ESPN BET opener to close, 2023-2025.**
  - QB starter Questionable who sat: +0.9 points against his team (±0.5, 38 games).
  - The same starter who played: +0.2 (26 games).
  - A new starter absence (Out or Doubtful after playing the week before): +2.3 (±0.8, 37 games).

  That 1-2.3 points is all the room after the opener. The rest is priced before we can bet.
- **What it is:**
  - Read Rotoworld (already stored, with the source tweet's time) and ESPN's player-news blurbs.
  - Turn each item into injury type, practice day and level, and coach's words. Flag non-events: "fine", negative X-ray, emergency third quarterback, stat lines.
  - Fair line = Pinnacle's line before the news + (change in his chance to sit) × his value from the per-QB table. Example: Herbert, 63% to sit × 3.1 points = 2.0 points.
  - Log Pinnacle and Wagerhouse at our read, then at +1 hour, +6 hours, +24 hours and the close.
- **Test on games it never saw:**
  - Fit the play chances on 2016-2022 and judge them on 2023-2025. They must beat the flat rule ("Questionable = 72%") on a squared-error score by more than luck.
  - The predicted move must line up with the opener-to-close moves of 2023-2025, with a slope above 0 by more than luck.
  - Then track it live.
- **Money number:** 30 tracked news picks with average closing-line value after Wagerhouse's price of **+2.4% win chance or better, and the low end of the luck range above 0.** At 1-2 picks a week, that is likely the 2027 season. Wide receivers, tight ends and linemen come after quarterbacks pass, and only once their values are measured.

**Step 3. Underdog teaser legs.** These are already issued and tracked.
- **Test:** history already passes (79.2%, luck range 74.7-83.6%).
- **Money number:** question 1.

**Step 4. Early-week NFL against the opener.** Already built and tracked. It is the pros' "bet early" method, and late picks lose.
- **Money number:** 50 picks with average closing-line value of +1 point or better from our number to the close, and the luck range above 0.

## 4. One model or one per sport

**One engine, with a small predictor per sport.** Shared, built once:
- pricing against Pinnacle's no-vig line;
- grading, including the closing price;
- closing-line value after Wagerhouse's price;
- news reading and the non-event filter;
- the base-rate machinery and the timing log;
- money rules and Telegram.

Per sport, only the part that predicts a number: what a player is worth, and how fast that sport's market reacts. The evidence says these differ, so pooling would average away the one signal we have:
- **NFL:** a quarterback's value scales with the gap to his backup, and per-QB sizing beats one flat size (2.47 against 2.74 points of error, a real gain). The market takes days.
- **NBA:** per player adds nothing on spreads (0.01 ± 0.02); it helps only on totals. The market takes minutes.
- **College:** a better starter doesn't scale the move. Even perfect QB news barely lifts the slope.

One model for all three would be less sharp, not more.

## 5. What you decide

1. **Do underdog-only teasers count as dialed?** Example ticket: Jaguars +2.5 to +8.5 with Giants +1.5 to +7.5, 1 unit ($50) at −110 to win $45.45.
   - (a) Send them now on history.
   - (b) Keep them tracked until 100 live legs, which is about next season.

   I lean (a), but you said nothing is sent until it's dialed.
2. **Grade on Pinnacle's closing price, not just the line?** Example: Bears −3 at −110 when Pinnacle closes −3 at −125. Today that counts as even; with the change it counts as about 3% of win chance gained. Yes makes every lane's record honest.
3. **Put the research hours on NFL news and teasers through the playoffs, and none on NBA or college models?** NBA and college picks keep being tracked at $0 and named in the 9am recap. Example: tonight's NBA team total over still shows at $0, but no session works on it.

## Kylor's answers (Dec 2, late) and the calls made on them

He asked for "what is most elite" on the true price and on what "fixed" means; the calls below are mine on that ask.

- **True price: Pinnacle stays, with a guard.** Every documented pro (Kyrollos, Starlizard, Walters' circle) treats the sharpest
  book that doesn't limit winners as the truth, and that is Pinnacle. The guard: compare it with other books' lines, so a
  stale Pinnacle (Miami +1, Nov 29) is caught rather than counted as an edge.
- **"Fixed" means proven, then sent.** That is how pros work: nothing unproven gets money. Underdog teasers are the one lane already
  proven on history, so they are the first candidate to come back (question 1 still needs his plain yes, as a money change).
- **He can bet within an hour of a weekday alert.** That makes the NFL news desk usable: the windows measured above were hours to a day.
- **New sources, as he asked:**
  - **ESPN player news.** Free. Wire it in as the second context source.
  - **Other books' lines.** A free source of several books' lines, for the stale-Pinnacle guard and for line shopping
    later.
  - **X / beat reporters directly.** X's API is paid, which breaks the no-paid-data rule, so it needs his explicit yes. It is not needed
    for the NFL: Rotoworld relays the same reporters 3-15 minutes late, and the NFL window is hours. Skipped unless he says otherwise.

## What I did not measure

- **Wednesday and Thursday practice rates.** nflverse and nfl.com keep only the last practice of the week, and footballdb (which has every day) blocks scripts. The table above is the Friday picture plus the "new concussion" stand-in. Our own relay logs every day's practice posts from now on.
- **How much of Herbert's risk was in the line before we started reading.** Our first Pinnacle read of that game was Tuesday.
- **Non-QB player values on spreads.**
- **ESPN's player-news feed:** not fetched or tested.
- **Closing-line value of real news picks:** none have fired.
- **The 14-event list** is mine, made before looking at the lines but still small.

Scripts: `base_rates.py`, `qb_q_line_move.py`, `qb_news_timing.py`, `move_path.py`.
