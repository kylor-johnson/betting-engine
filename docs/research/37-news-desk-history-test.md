# 37. The NFL news desk's history test (Dec 2, 2026)

Kylor, Dec 2: "build it" (the news desk in `docs/handoffs/2026-12-02-direction/POV.md`, step 2). Settings were declared in the script
before running. Scripts: `scripts/research37/walk_forward.py` and `scripts/direction/` (base rates, timing). nflverse 2016-2025.

## Answer: it passes both history tests. The money test is live and still ahead.

**A. Does the desk's play chance beat the tag alone?** Yes.
- Population: regulars (50%+ of snaps over their last 3 games) listed Questionable on the final report.
- Fitted on 5,731 from 2016-2022 and judged on 2,266 from 2023-2025, against the flat rule "Questionable plays 73%".
- Squared error: 0.2040 flat, **0.1920 for the desk**. The gain is +0.012, luck ±0.006.
- For quarterback starters only (74 cases), the gain is +0.041.

| Last practice, played last game? | Fitted 2016-22 | Actual 2023-25 |
|---|---|---|
| Limited, played | 81% (2,590) | 79% (961) |
| Limited, missed it | 63% (1,016) | 61% (419) |
| Did not practice, played | 51% (819) | 57% (372) |
| Full, played | 95% (638) | 89% (188) |

**B. Does the predicted move show up in the line?** Yes.
- Population: QB starters on the final report who played the week before, 2023-2025, 77 games, ESPN BET opener to close.
- The predicted move is the chance he sits times 3.2 points.
- The line moved **0.73 × the predicted move** against the team (luck ±0.21). Predicted 1.9 points on average; it moved 1.6.
- So after the opener, the market still moves about three quarters of what the desk predicts. That is the room.

## Live so far (our own reads, Nov 22 to Dec 2)

There were 14 real starting-QB news items with Pinnacle reads on both sides:
- Pinnacle had moved by our first read in 5;
- it moved half a point or more only after our read in 3 (Herbert's Wednesday no-practice: Chargers −1 to +3.5 at the close);
- it never moved our way in 6.

Too few to judge. `engine news-timing` keeps counting from now on.

## Limits

- **nflverse keeps only the last practice of each week.** Wednesday's status is not in it, and footballdb, which has every day, blocks
  scripts. The table is the Friday picture, and the Wednesday picture builds from our own relay from now on.
- **Concussion cells are small.** The QB concussion rate of 37% is from 81 cases.
- **Test B uses one flat quarterback value.** The engine uses per-QB values (research 34), which were better in their own test.
- **Openers are ESPN BET's, not Pinnacle's.**
