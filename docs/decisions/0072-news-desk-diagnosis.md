# 0072: The news desk did fire; it was unmarked (elite plan item 4)

Date: 2026-12-16, MT. Replaces: none (adds to 0029, 0044, 0050, 0051, 0056). Source: `docs/handoffs/2026-12-16-elite-plan/PLAN.md` item 4;
Kylor said go on item 4. Money: none. Nothing about how a pick is chosen, sized or sent changed.

**The plan's premise was wrong.** It said 9 NFL quarterback news events since Dec 3 gave 0 news picks. They gave 2, and the NBA gave 4.
None was marked: `news_picks` is off in every sport since 0054, and that switch was also the only thing that tagged a pick as news-led.
The split ("of which +13.4% is unpriced news") lived only in the Telegram text, so a search of the stored `why` found nothing.

## The six news-led picks (unpriced news is what took the edge over the 3% bar)

| Issued (UTC) | Pick | News part of the edge | Result | CLV after the price |
|---|---|---|---|---|
| Nov 28 02:02 | NBA Warriors team total over 104 | +1.5% of +3.5% | L | no close |
| Nov 28 22:32 | NBA Thunder -13 | +8.8% of +3.4% | L | -3.2% |
| Dec 2 22:02 | NBA Timberwolves team total over 110.5 | +3.5% of +5.1% | W | -3.5% |
| Dec 3 14:02 | NFL Browns +6.5 (Burrow "limited in practice") | +11.6% of +3.2% | W | -6.1% |
| Dec 9 22:02 | NFL Chiefs -3 (Burrow "limited in practice") | +13.4% of +5.7% | L | -6.3% |
| Dec 12 22:02 | NBA Knicks +2.5 | +4.8% of +4.4% | L | +0.1% |

2-4, closing-line value after the price -3.8% on 5 (luck ±2.3): worse than zero beyond luck, on a tiny sample.

## The 9 NFL quarterback events

| Event | What happened |
|---|---|
| Burrow limited, Dec 3 | **First.** News-led pick (Browns +6.5). Pinnacle followed within 3 hours (-1.5 of the -1.6 expected), then Burrow played and the line went back past us |
| Herbert full practice, Dec 3 | Behind: Pinnacle had moved +1 |
| Purdy limited, Dec 4 | Behind: Pinnacle had moved +0.5 (and +0.1 is too small to matter) |
| Herbert will start (Schefter), Dec 5 | No Pinnacle read after the news yet, then Pinnacle moved +0.5 of +1.5: priced (0051) |
| Purdy active, Dec 6 | Behind: Pinnacle had moved +0.5 |
| Herbert expected to start, Dec 6 | Less than an hour before the start; priced |
| Burrow limited, Dec 9 | **First.** News-led pick (Chiefs -3). Pinnacle never moved off 2.5; Burrow played; lost |
| Willis "playing", Dec 12 | **A bug.** The post said "Kyle McCord will start", filed under Willis, and was read as Willis playing (+4.5 to Miami, the wrong way). Pinnacle moved the other way. No pick came of it |
| Lawrence concussion, Dec 15 | No Pinnacle line from before the news; then priced, and the model counts him out (0050) |

So: first in 2, behind in 5, neither in 1, bug in 1. Both "first" cases are the same kind of news: a "limited in practice" report
that the engine turned into "43% more chance he sits" (-2.1 to -2.3 points). Pinnacle was right both times. That is a finding for the Jan 5 look,
not a change now (0066 freeze).

## What changed

1. **News-led picks are recorded, whatever `news_picks` says.** New columns `playbook_picks.news_edge` and `news_led`, written at issue.
   Picks issued before the columns exist get them filled from their own messages. That uses the 3% minimum edge in force then and fills
   empty cells only. No existing stored value changed: every pre-existing column of playbook_picks, playbook_grades, player_news,
   news_events, teaser_grades and teaser_legs matches the morning copy.
2. **A post filed under a teammate is no longer his signal.** `player_news.names_player`: the headline must name the player (last name,
   or first name for a misspelt surname; accents ignored). It is applied in `Post.signal`, `latest_signals` and the NFL quarterback
   timeline. It catches 4 of 448 NFL signals and 3 of 941 NBA ones, all wrong (inactive lists and starting fives filed under someone they
   do not name). On the Dec 16 copy, the quarterback news of every team but Miami is identical before and after.
3. **The scorecard has a news line:** news-led picks since Nov 23 by sport, the record, closing-line value after the price, the money bar
   from 0069 and the NFL quarterback events logged.

Not changed: the 6-hour fresh window, 0051's "Pinnacle's size beats ours", the sit chances, `news_picks`. The Jan 5 look decides on
the timing, now with the picks counted.

Tests: `tests/test_elite_item4.py`.
