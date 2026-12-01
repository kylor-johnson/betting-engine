# 12. Where is Wagerhouse soft against Pinnacle, and how fast does it follow?

Generated 2026-11-30 12:51. Data: our own hourly reads from Nov 22 to Nov 30 19:02 UTC, 42012 paired reads across 188 games. **This is a small sample; read the counts, not the averages.** Re-run with `engine wh-edge` as it grows.

How to read it: **gap** is how far Wagerhouse's number is from Pinnacle's (points). **Juice** is the book's built-in margin on a two-way market (Pinnacle is usually 2 to 4%). **Best side worth** is the better side's expected profit per $1 at Wagerhouse's price if Pinnacle's no-vig price is the truth (the points-to-probability step is an approximation: normal curve, spread scaled to the part of the game; NFL key numbers are not modelled). **Reads worth 2%+** is how often that clears the engine's own bar. **Closing-line value** is Wagerhouse's number against Pinnacle's last line before kickoff, in points, for the best side at each read at least 30 minutes before the game (games that have started only). Reads of one game are correlated, so the number of distinct games is shown.

## 1. Price

| Sport | Market | Reads | Games | Mean gap (pts) | Wagerhouse juice | Pinnacle juice | Best side worth, average | Reads worth 2%+ | Games with one |
|---|---|---|---|---|---|---|---|---|---|
| College | 1st half side | 2271 | 44 | 0.37 | 4.7% | 4.8% | -2.1% | 5% | 14 |
| College | 1st half total | 1957 | 44 | 0.23 | 4.7% | 4.8% | -2.7% | 0% | 4 |
| College | 1st quarter side | 630 | 44 | 0.09 | 6.4% | 4.4% | -3.5% | 6% | 3 |
| College | 1st quarter total | 630 | 44 | 0.05 | 6.4% | 4.8% | -4.1% | 3% | 4 |
| College | side | 8887 | 88 | 0.25 | 4.8% | 3.4% | -3.2% | 0% | 3 |
| College | team total | 950 | 44 | 0.34 | 6.7% | 3.9% | -3.2% | 6% | 12 |
| College | total | 7843 | 88 | 0.32 | 4.8% | 3.9% | -3.2% | 0% | 2 |
| NBA | 1st half side | 792 | 57 | 0.18 | 4.7% | 2.9% | -3.0% | 2% | 4 |
| NBA | 1st half total | 769 | 57 | 0.22 | 4.7% | 3.4% | -2.9% | 0% | 2 |
| NBA | 1st quarter side | 761 | 57 | 0.08 | 6.9% | 3.9% | -4.0% | 1% | 2 |
| NBA | 1st quarter total | 761 | 57 | 0.16 | 6.9% | 4.3% | -4.0% | 1% | 3 |
| NBA | side | 1542 | 55 | 0.18 | 4.8% | 2.6% | -3.3% | 1% | 5 |
| NBA | team total | 1558 | 57 | 0.31 | 7.0% | 3.8% | -4.9% | 0% | 0 |
| NBA | total | 1542 | 55 | 0.30 | 4.8% | 3.1% | -3.2% | 0% | 2 |
| NFL | 1st half side | 1328 | 21 | 0.41 | 4.7% | 2.9% | -2.0% | 5% | 7 |
| NFL | 1st half total | 1326 | 21 | 0.49 | 4.7% | 3.4% | -2.0% | 7% | 9 |
| NFL | 1st quarter side | 235 | 21 | 0.09 | 6.1% | 3.4% | -1.5% | 7% | 3 |
| NFL | 1st quarter total | 235 | 21 | 0.37 | 6.6% | 3.9% | +0.5% | 32% | 7 |
| NFL | side | 3825 | 40 | 0.26 | 4.7% | 2.9% | -2.1% | 5% | 6 |
| NFL | team total | 360 | 21 | 0.89 | 6.8% | 3.9% | -1.1% | 27% | 12 |
| NFL | total | 3810 | 39 | 0.25 | 4.8% | 3.3% | -3.3% | 0% | 0 |

## 2. Closing-line value of the best side at each read (games already started)

| Sport | Market | Games | Reads | Average, all reads (pts) | Reads worth 2%+ | Average on those (pts) |
|---|---|---|---|---|---|---|
| College | 1st half side | 44 | 2197 | +0.07 | 109 | +0.22 |
| College | 1st half total | 44 | 1883 | -0.03 | 5 | +1.30 |
| College | 1st quarter side | 44 | 564 | -0.01 | 35 | +0.26 |
| College | 1st quarter total | 44 | 564 | +0.01 | 15 | -0.47 |
| College | side | 70 | 8463 | +0.04 | 20 | +1.75 |
| College | team total | 88 | 796 | +0.01 | 40 | -0.45 |
| College | total | 70 | 7419 | +0.32 | 3 | +0.50 |
| NBA | 1st half side | 48 | 679 | +0.06 | 13 | +0.08 |
| NBA | 1st half total | 48 | 670 | +0.06 | 3 | +0.50 |
| NBA | 1st quarter side | 48 | 662 | +0.06 | 6 | +0.00 |
| NBA | 1st quarter total | 48 | 662 | +0.12 | 4 | +0.62 |
| NBA | side | 46 | 1326 | +0.20 | 5 | +0.00 |
| NBA | team total | 96 | 1356 | +0.18 | 0 | n/a |
| NBA | total | 46 | 1326 | +0.05 | 2 | -1.00 |
| NFL | 1st half side | 20 | 1186 | +0.13 | 58 | +0.34 |
| NFL | 1st half total | 20 | 1184 | +0.35 | 91 | +0.80 |
| NFL | 1st quarter side | 20 | 206 | -0.06 | 15 | -0.90 |
| NFL | 1st quarter total | 20 | 206 | +0.20 | 68 | +0.60 |
| NFL | side | 27 | 3371 | +0.09 | 154 | -0.58 |
| NFL | team total | 40 | 300 | -0.21 | 83 | -0.05 |
| NFL | total | 27 | 3371 | +0.09 | 0 | n/a |

A positive average means that betting the better side at Wagerhouse's number, at the times we read, would have beaten Pinnacle's close by that many points before paying the extra juice. Zero or negative means the gap at the time of the read was not predictive of where Pinnacle ended up.

## 3. Speed: after Pinnacle moves, how long until Wagerhouse shows the same number?

Only moves of half a point or more between two reads. Resolution is one hour, so 'within the next read' means about an hour or less.

| Sport | Market | Pinnacle moves seen | Wagerhouse already there | Same read | Followed within 1h | Followed in 1-3h | Followed later | Not by the last read | Median hours (followed) |
|---|---|---|---|---|---|---|---|---|---|
| College | 1st half side | 6 | 0 | 0 | 0 | 1 | 0 | 5 | 3.0 |
| College | 1st half total | 1 | 0 | 0 | 0 | 0 | 0 | 1 | n/a |
| College | side | 146 | 6 | 52 | 11 | 7 | 30 | 40 | 11.2 |
| College | total | 111 | 4 | 37 | 8 | 4 | 21 | 37 | 12.5 |
| NBA | 1st half side | 8 | 0 | 2 | 2 | 0 | 1 | 3 | 1.0 |
| NBA | 1st half total | 43 | 1 | 9 | 4 | 4 | 1 | 24 | 1.5 |
| NBA | 1st quarter side | 3 | 0 | 1 | 0 | 1 | 0 | 1 | 1.2 |
| NBA | 1st quarter total | 7 | 0 | 2 | 0 | 1 | 0 | 4 | 1.5 |
| NBA | side | 53 | 3 | 26 | 4 | 1 | 1 | 18 | 1.0 |
| NBA | team total | 92 | 8 | 23 | 2 | 6 | 7 | 46 | 2.7 |
| NBA | total | 104 | 8 | 32 | 9 | 6 | 4 | 45 | 1.5 |
| NFL | 1st half side | 3 | 0 | 0 | 0 | 0 | 0 | 3 | n/a |
| NFL | 1st half total | 3 | 0 | 1 | 0 | 0 | 0 | 2 | n/a |
| NFL | 1st quarter side | 1 | 0 | 0 | 0 | 0 | 0 | 1 | n/a |
| NFL | side | 34 | 2 | 8 | 1 | 2 | 7 | 14 | 13.5 |
| NFL | total | 50 | 3 | 9 | 1 | 3 | 17 | 17 | 10.5 |

## 4. Speed in minutes (full-game lines; fast reads every ten minutes)

A Pinnacle move counts at 0.5 point in football and 1 in the NBA. **Timed** moves are those seen within 15 minutes of the read before (inside a fast-read window); only they can say whether Wagerhouse was behind for minutes or for an hour. Rule approved 2026-11-23: over 60+ timed moves, keep the speed idea if 30% or more left Wagerhouse on the old number 20+ minutes; kill it if 80% or more were matched within 10 minutes.

| Sport | Market | Moves | Timed | Matched within 10 min | 10-30 min | 30-60 min | Over 60 min | Never before kickoff | Still behind now | Median minutes behind (caught) | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| College | side | 146 | 13 | 5 | 0 | 0 | 1 | 7 | 0 | 0 | too early |
| College | total | 111 | 17 | 4 | 1 | 1 | 1 | 10 | 0 | 7 | too early |
| NBA | side | 53 | 8 | 5 | 1 | 0 | 0 | 2 | 0 | 0 | too early |
| NBA | total | 104 | 24 | 2 | 1 | 0 | 1 | 20 | 0 | 5 | too early |
| NFL | side | 34 | 10 | 2 | 0 | 0 | 2 | 6 | 0 | 163 | too early |
| NFL | total | 50 | 10 | 3 | 0 | 0 | 2 | 5 | 0 | 8 | too early |

**All sports together:** 82 timed moves: 59% left Wagerhouse behind 20+ minutes, 26% matched within 10 minutes. Wagerhouse lags often enough to act by hand.
