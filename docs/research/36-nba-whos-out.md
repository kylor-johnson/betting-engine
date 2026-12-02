# 36. Does a "who's out" input fix the tracked NBA game model? (Dec 2, 2026)

Kylor, Dec 2: "yes to both" (research 35, option 2: test a "who's out" input in the tracked NBA game model before the Jan 15 review).
Test only: nothing about betting changes.

## Answer: no. It helps a little and makes the over lean smaller, but the model still adds nothing to the market.

Decision 0044's Jan 15 test asks for a weight above 0 against the market on 1,000+ team-games. On 2,598 team-games it never saw
(2025-26 and 2026-27 so far), every variant sits at about −0.04 with a standard error of about 0.07:

| Variant (declared before running; 4 tried) | Weight on ours, team points | Side | Total | Ours − market | Squared error, ours / market (team points) |
|---|---|---|---|---|---|
| Live inputs | −0.043 ± 0.063 | −0.105 ± 0.086 | −0.002 ± 0.091 | +0.83 | 148.3 / 134.1 |
| + regulars out (both teams) | −0.042 ± 0.065 | −0.070 ± 0.092 | −0.025 ± 0.091 | +0.78 | 147.5 / 134.1 |
| + regulars out + their values | −0.040 ± 0.066 | −0.070 ± 0.092 | −0.021 ± 0.094 | +0.69 | 146.9 / 134.1 |
| + regulars out + values + level fix (research 29) | −0.040 ± 0.068 | −0.070 ± 0.092 | −0.019 ± 0.099 | +0.29 | 146.1 / 134.1 |

- Knowing who is out lowers the model's own error (team points 148.3 → 146.1; sides 224.6 → 220.2; totals 368.5 → 364.3), but the market's
  error is 134.1, 199.4 and 336.9. The market already prices every absence the model learns about, and more.
- The blend weight the live machinery would have chosen, fitted one season back, is 0.00 for sides, totals and team totals in both test
  seasons, for every variant.
- **The over lean shrinks:** overs were 178 of 259 picks under the live rule (69%), 174 of 257 with counts, 160 of 249 with values (64%),
  135 of 235 with the level fix as well (57%). The live lane's 16 overs in 17 picks is the same lean plus this season's 2-point level.
- Live pick rule at the close (team totals are the only market that clears; sides and totals none): live 136-118 (53.5%, +5.6 units);
  counts 144-108 (57.1%, +22.9); counts and values 132-110 (54.5%, +10.0); with the level fix 129-100 (56.3%, +17.3). Each needs 52.4%,
  luck range about ±6.3%: **all inside luck**. Four variants were tried, so one landing near the edge of luck is expected. These are bets
  at the close, so closing-line value is 0 by construction. History has no earlier price, so closing-line value after the price cannot be
  measured here. The live lane's −3.1% after the price on 14 picks is the only reading.

## Why it can't pass

The box scores say who sat after the game. A model given that perfectly (a better input than live will ever have: late scratches are
unknown at bet time) still loses to the closing line. The NBA closing line prices absences, rest and lineups within minutes (research 35:
Pinnacle moves within about 10 minutes of a report), and pace-and-efficiency form plus who is out adds nothing it doesn't already have.

## Live feed check (if this had passed)

The live engine could build the same inputs: ESPN's NBA injury feed (`nba_injury_status`: ESPN athlete id, team, Out / Day-To-Day /
Suspension; 101 rows on Dec 2) matches box-score player ids, and the official NBA report (`nba_official_status`: Out, Doubtful,
Questionable, Probable by name; 64 rows) gives the pre-tip status. "Day-To-Day" and "Questionable" would need a chance to sit, which
history does not test. Not needed now.

## Verdict

NBA full-game stays tracked, not sent. The Jan 15 review should expect a fail on the weight test whatever the 50 tracked picks show.
No $0 variant is proposed: a variant whose weight is below 0 on 2,598 unseen team-games would only add noise to the board.

## Limits

- Absences are research 35's inference: a regular with no minutes who is still the team's. Players out for the rest of the season after
  their last game and traded players are dropped; the "still the team's" rule uses later box scores (mild look-ahead, only to drop trades).
- Two test seasons (one partial); data starts 2023-24, so the first test season trains on two seasons.
- Bets at the close; Wagerhouse's own prices are not in history.

`scripts/research36/nba_whos_out.py`.
