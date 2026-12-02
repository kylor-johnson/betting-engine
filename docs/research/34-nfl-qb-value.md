# 34. What each NFL quarterback is worth, and where the edge on quarterback news is (Dec 2, 2026)

Kylor, Dec 2: "how would the model not know who the quarterback is? ... what would the line be if Trevor Lawrence is versus if he's out
... we want to be AHEAD of the market. we want to BE SHARP. and not reactive."

## Answers

1. **Today's NFL model barely knows the quarterback.** The script model rates teams from play-by-play. Its only quarterback input is a
   yes/no "backup starting" flag, worth the same for every quarterback. It is on only when the research agent writes the news into
   `adjustments.yaml` and Pinnacle has priced it. Team form also mixes in games the current starter did not play. That is why the model
   priced New England with Drake Maye this week.
2. **The market charges a different price for each quarterback, and that price can be predicted.** When a team's established starter
   does not start, the closing spread sits **3.3 points** worse for that team than its market rating (580 team-games, 2016-2026, standard
   error 0.16). The amount scales with the gap between starter and backup. Value = 1.9 + 0.445 × (starter's EPA per dropback − backup's)
   × the team's dropbacks a game, with every input from earlier games only. Fitted on 2016-2022 and judged on 2023-2026, which it never
   saw, it is off by **2.47 points against 2.74 for one flat size** (paired gain 0.27, standard error 0.08: real).

   | 2023-2026 starter-out games, by predicted gap | Games | Market's move (points) |
   |---|---|---|
   | Smallest quarter (backup about as good) | 53 | 0.9 (se 0.4) |
   | Second | 53 | 3.7 (se 0.3) |
   | Third | 53 | 4.0 (se 0.4) |
   | Largest quarter (star to weak backup) | 56 | 5.4 (se 0.6) |

   This is the opposite of college (research 21), where a better starter did not scale it up. NFL backups are thin and the gap is real.
3. **Putting the per-quarterback points into the model helps it only a little, and it does not make the model's spreads beat the
   market.** Walk-forward on 2023-2026 (842 games), swapping the yes/no flag for points: squared error on our own spread is 168.69 →
   167.87 overall, and 176.02 → 174.22 on the 324 games with a quarterback change. Games our number sits 3+ points from the market:
   32.7% → 31.5%. The market's own error is 151.67. The fitted weight for our spread against the market is about 0 in every test season,
   with or without quarterbacks. **The NFL spread edge is not in out-handicapping the closing line. It is in being first to price news.**
4. **That is where the room is: when a starter who played last week is out, the line moves another 1.55 points against his team after
   the opener** (56 games 2023-2026, ESPN BET opener to close, standard error 0.34). When he was already out the week before, only 0.59
   (91 games). A pick made with the right size of move before Pinnacle and Wagerhouse finish moving gets that.
5. **"Questionable" is close to a coin flip, and practice status splits it.** An established starter listed Questionable on the final
   report started 56% of the time (140 cases, 2018-2026). By the last practice: full 88% (24), limited 53% (99), did not practice 35% (17).
   Out: 4%. Doubtful: 9%. A Questionable quarterback's fair line is the two lines weighted by those chances. Knowing which way it goes
   first (beat reporters, practice reports) is the sharp part.

## What a starter is worth now (2026, from this season and last)

Points the spread should move if the starter is out, against the team's most-used other quarterback. "Unknown backup" means no
dropbacks, so the backup-level prior is used. The starter column is the most starts this season, so a team that has changed starters for
good (Seattle, New York Giants, Baltimore, Minnesota) shows the old one. The live build must use the current starter.

| Team | Starter | Backup | Points if out |
|---|---|---|---|
| DAL | Dak Prescott | unknown backup | 5.9 |
| CIN | Joe Burrow | unknown backup | 5.5 |
| DET | Jared Goff | Joshua Dobbs | 5.4 |
| LA | Matthew Stafford | unknown backup | 5.4 |
| NE | Drake Maye | Tommy DeVito | 5.4 |
| GB | Jordan Love | Tyrod Taylor | 5.3 |
| KC | Patrick Mahomes | Justin Fields | 4.7 |
| BUF | Josh Allen | unknown backup | 4.6 |
| CHI | Caleb Williams | Tyson Bagent | 4.6 |
| JAX | Trevor Lawrence | Quinn Ewers | 4.3 |
| HOU | C.J. Stroud | Davis Mills | 4.2 |
| NO | Tyler Shough | Spencer Rattler | 3.3 |
| SF | Brock Purdy | Mac Jones | 3.6 |

Full table: `uv run python scripts/research34/nfl_qb_table.py`.

Example (Kylor's question): Jaguars at Bears is Bears −3.4 at the market with Lawrence. With Lawrence out and Ewers starting, about
Bears −7.7. This week's Jaguars hold is not a quarterback problem: Lawrence is active, and the gap is the model's team form.

## Proposed build (needs Kylor's yes; nothing about betting changes until then)

1. **A quarterback value file, rebuilt every Tuesday,** for the current starter and backup of every team (`nfl_qb_value.json`, same
   method as here). The research agent's quarterback entries use its number instead of a hand-written size, and a size more than 1.5
   points away from it needs a written reason.
2. **Quarterback news prices itself.** When reporter or ESPN news changes a starter's status, the engine sets the new fair line:
   - out: the full value;
   - Questionable: weighted by the practice-status chances above.

   The part Pinnacle has not moved yet goes through the existing news-pick path (decision 0029: counted only for the part not priced, a
   real bet when it clears the bar). This puts the 1.55-point after-opener move in reach.
3. **The script model's yes/no flag becomes per-quarterback points.** It is a small, measured gain (item 3), and it fixes "the model
   thinks Maye is playing" without the agent having to step in.
4. **A test before money:** news picks from item 2 are graded against Pinnacle's close like every pick. They are judged at 25 picks on
   closing-line value. Research 33 found Wagerhouse's lag alone did not beat the price, so the timing edge must show up against the close,
   not be assumed.

## Limits

- Descriptive part: market ratings use each season's whole set of clean games, so they measure what the market charged. The per-QB fit
  is honest (fitted 2016-2022, scored 2023-2026, inputs from earlier games only). The shrink (250 dropbacks at −0.10 EPA) was set before
  looking and not searched.
- "Starter out" = nflverse's listed starter differs from the team's most-started quarterback (60%+ of starts, 2+ games). Planned rest
  (Week 18) is in the sample and inflates a few cases (Mahomes week 17, 2025: 17.8).
- The opener is ESPN BET's, not Pinnacle's; the 1.55 points is the room in retail lines, not proof we can take it.
- Questionable rates come from 140 cases; full and did-not-practice groups are small.

## Method and files

`scripts/research34/nfl_qb_research.py` (A, B, C), `nfl_qb_model_test.py` (model swap), `nfl_qb_table.py` (2026 table). Data: nflverse
games (closing spread, starting quarterbacks), play-by-play 2015-2026 (dropback EPA by quarterback), injury reports 2018-2026, ESPN BET
openers 2023+ (`data.nosync/raw/espn`).

## 34b. Totals, practice reports and returning starters (Dec 2, Kylor: "do it build and include")

**Totals.** When a starter sits, the closing total sits **2.4 points** below the market's ratings (580 team-games, 2016-2026, standard
error 0.11; ridge per season, scoring and allowing per team, on clean games). It grows with the quality gap: 1.2 (like-for-like backup),
2.9, 2.8, 3.6 (star to weak backup) by quarter on 2023-2026. Per quarterback = 1.35 + 0.329 × the same gap × dropbacks. On 2023-2026 it
beats one flat size by only 0.09 ± 0.06 points: the direction is right but not proven, so totals lean on the same value as spreads.
`scripts/research34/nfl_qb_totals.py`.

**Practice and status, 2018-2026 final reports, established starters (3+ starts).** Chance he starts:

| Starter who played last week | Cases | Started |
|---|---|---|
| Questionable, full practice | 19 | 89% |
| Questionable, limited | 78 | 55% |
| Questionable, did not practice | 10 | 40% |
| Doubtful | 17 | 6% |
| Out | 70 | 6% |

| Usual starter who missed the last game | Cases | Started |
|---|---|---|
| Off the report after a full practice | 61 | 70% |
| Questionable, full practice | 8 | 50% |
| Questionable, limited | 36 | 31% |
| Doubtful | 10 | 10% |
| Out | 68 | 0% |

Small groups (full practice, did not practice) are used as measured, not smoothed. Practice reports reach Rotoworld minutes after the
team posts them; nflverse's injury file carries the official last practice once a day.
