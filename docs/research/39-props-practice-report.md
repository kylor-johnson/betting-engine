# Research 39: practice reports and position groups in the NFL props model (Dec 12, 2026)

Follow-up to research 38 (Sharp's Jonathan Taylor over 71.5: Pinnacle moved 72.5 → 77.5 after Seth McGowan's Thursday DNP; our model
added +2% and only on Saturday). Script: `39-props-practice-report.py` (`--diagnose` for the carries table).

## Setup

Held-out seasons 2021-2025, each fitted only on earlier seasons (2018 on). The model knows only the injury report before kickoff
(game status and last practice), not who played. Scored on what happened: probability error (Brier) at three lines around the
median, and median error. Variants: today's rule; Questionable teammates counted at their practice miss rate; recent share; same
position group; combinations. The transfer rate `r` is refitted per variant.

## Findings

1. **Questionable regulars who then sat** (2018-2025): did not practice 277/480 (58%), limited 584/1,761 (33%), full 97/385 (25%).
2. **The old rule learned almost no transfer** (`r` 0-0.1 on every stat) because it counted every missing regular as out.
   Running backs, actual carries against projection:

   | Situation | Games | Projected | Got |
   |---|---|---|---|
   | No back out | 4,077 | 12.4 | 11.8 (0.95x) |
   | Injured back out, small share | 122 | 12.4 | 12.0 (0.97x) |
   | Injured back out, medium share | 193 | 11.9 | 12.5 (1.05x) |
   | Injured back out, large share | 285 | 9.5 | 13.3 (1.41x) |
   | Back missing, not on the injury report | 1,597 | 12.0 | 11.7 (0.97x) |

   Counting only reported absences, `r` rises to 0.2-0.3 on carries and rushing yards.
3. **Paired change in probability error against today's rule** (negative is better, in 1/10,000; ±2 standard errors). All
   four changes together:

   | Stat | All seasons | Seasons better |
   |---|---|---|
   | Carries | -14.1 ± 8.8 | 5 of 5 |
   | Rushing yards | -7.0 ± 6.8 | 5 of 5 |
   | Receptions | -3.5 ± 2.3 | 5 of 5 |
   | Receiving yards | -3.0 ± 2.3 | 5 of 5 |

   Most of the gain comes from counting only reported absences. The position group adds on carries and receptions, and the
   Questionable weighting adds on carries and receiving yards.
4. Small in size: about half a percent of probability error. It makes the props model more honest; it is not by itself a reason
   to stake props, which stay behind the Pinnacle gate.

## Not tested

A midweek DNP before any game status (Sharp's Thursday case): nflverse keeps only the final weekly report, so there is no history
of the midweek state.

Built as decision 0060.
