# 35. What each NBA player is worth to the market, and whether an NBA news path can be first (Dec 2, 2026)

Kylor, Dec 2: "yes to both, stop nba props and run the research" — research 34's quarterback method applied to the NBA, to see whether
NBA can get a measured news path like the NFL's (decisions 0050, 0051, the engine-priced quarterback news). Research only: nothing about
betting changes.

## Answers

1. **A regular sitting moves the NBA closing spread about 1.4 points** (1,067 games where one team had exactly one regular out, 2023-24
   to now, standard error 0.11). Over every absence, one flat size fitted on 2023-25 is **1.6 points per regular out**. Stars sit higher
   (Nikola Jokic 6.1, Giannis Antetokounmpo 6.3, Shai Gilgeous-Alexander 5.6, Stephen Curry 5.7), but each has only 1 to 11 such games
   and the spread between players is wide (Jayson Tatum −0.8, Donovan Mitchell 0.8).
2. **Sizing it per player does not beat one flat size on the spread.** Fitted on 2023-24 and 2024-25, judged on 2025-26 and 2026-27
   (1,167 games with an absence it never saw): off by 3.60 points against 3.61 for the flat size; paired gain **0.01 ± 0.02**. Not
   different from zero. Two other value measures, tried as checks, came out the same (0.014 ± 0.025; minutes only 0.015 ± 0.017). How
   many regulars are out explains a lot (off by 4.15 points with no absence term, 3.61 with the count); who they are adds nothing we can
   measure from box scores. Summing several absences is about right: two out, actual minus predicted +0.18 ± 0.35; three, +0.34 ± 0.71;
   one alone is overstated slightly (−0.41 ± 0.21).
3. **On the total, per player does help.** A flat size per absence is about 0 (−0.02 points): role players out push the total up, stars
   out pull it down. Per player = +1.25 points per absence − 0.385 × value. On the unseen seasons it is off by 5.36 against 5.63 for flat;
   paired gain **0.28 ± 0.05** (real). A second value measure: 0.26 ± 0.05.
4. **Timing, history:** in games where one team had regulars out, ESPN BET's line moved **0.86 points** against that team from opener to
   close (1,221 games, standard error 0.08), **1.46** when the missing value was 4 or more (617 games, 0.11). That is the room in retail
   openers.
5. **Timing, live (our own reads, Nov 21 to Dec 2):** 36 reporter posts saying a regular (25+ minutes a game) is out, matched to a game
   with Pinnacle reads. Pinnacle had moved **0.68 points** against the team by the first read after the post (median **10 minutes**
   later; standard error 0.22), out of **0.82** by the close (0.27). In **36%** it had already moved half a point or more in the 12 hours
   before the post reached us. Our reporter relay runs 3 to 15 minutes behind the tweet (`player_news`). **Pinnacle is faster than we
   are on NBA news.**

## Verdict

**An engine-priced NBA news path like the NFL's is not worth building now.** Two reasons, each enough on its own:

- The per-player spread size is no better than one flat size, so the engine cannot size an NBA absence better than "1.6 points a regular".
- The window is minutes. By the first Pinnacle read after a post, most of the move is done. Under decision 0051's rule (count news only
  until Pinnacle reacts) it would almost never fire, and research 33 found that Wagerhouse's lag alone does not beat the price.

What is worth having, as a sizing guide and not a betting path:

- **The research agent's NBA guide:** a regular out is about 1.5 points on the spread (more for a top player: about 2.2 for the top
  quarter by value, 4 to 6 for a true star, with a written reason); on the total, a star out is about −1.5 to −2, a role player about +1.
  Today NBA entries say "size not measured".
- **The NBA script model** cannot see who is out (it is box-score form only, and that is one reason the tracked NBA full-game lane leans
  over: research 29). A "regulars out" input, and per-player values on the total, could be tested walk-forward against the close before
  the Jan 15 NBA review. That is a model test, not a news path; it needs a yes.

## Method and limits

- `scripts/research35/nba_player_value.py`: ESPN box scores with closing lines (`engine.models.nba_data`, 4,269 games, 2023-24 to Dec 1
  2026). Settings declared before looking: regular = 25+ minutes a game over 5+ games this season; impact per minute = points + 0.5
  rebounds + assists − turnovers − 0.5 × (shots + 0.44 free throws), this season and last, earlier games only, shrunk with 400 minutes at
  replacement level (players under 15 minutes a game); value = (impact − replacement) × minutes a game. Season market ratings on clean
  games (no regular out), ridge with a home edge; totals the same with scoring and allowing per team. Game-level fit so both teams'
  absences count. Train 2023-24 and 2024-25; test 2025-26 and 2026-27.
- `nba_value_checks.py`: the two alternative measures (three tried in all, so one looking better by luck was possible; none did on spreads).
- `nba_news_timing.py`: the live timing, from a read-only copy of the engine database.
- **Data gap that matters:** ESPN box scores list players the coach sat, but most injured players are not listed at all. An absence is
  inferred: a regular who did not play and was still the team's (a box row in that game, or he plays for the team again later this
  season). Players who never return that season (season-ending injuries) drop out after their last game, and traded players are
  excluded. The official NBA injury report (which the engine reads live) is not stored for past seasons. A cleaner absence list would
  sharpen point 2; it would not change point 5.
- Openers are ESPN BET's (they differ from the close in 76% of games), not Pinnacle's. Live timing is 36 cases over 12 days at hourly
  reads plus the watcher: coarse, but the direction is clear.
