# 0073: Quarter-Kelly stakes, caps and a hard stop, in shadow (elite plan item 6)

Date: 2026-12-16, MT. Replaces: nothing live. It would replace decision 0041's "no caps" and the grade-only sizes **only if Kylor
switches it on in a review session**; until then 0041, 0062 and the NFL 10-unit stop govern real money exactly as before. Source:
`docs/handoffs/2026-12-16-elite-plan/PLAN.md` item 6; Kylor's money answers of Dec 16: $50 a unit in every sport once a lane is proven,
no bankroll, a 20% loss as the hard stop. Kylor said go on item 6. The plan stops here for his review.

## The rules (`src/engine/picks/staking.py`)

- **A notional bankroll of 50 units**, so 1 unit = 2% and the 20% stop = **10 units ($500)**.
- **Stake** = the smaller of the grade cap (A 1 unit, B a half unit, today's sizes, never more) and a quarter of Kelly. The Kelly figure
  uses the **lane's low end** of closing-line value after the price, not the pick's own edge. The low end is two standard errors below
  the scorecard's average for that lane. The stake is rounded down to a half unit, and under a half unit is $0.
  - Example: a lane at +2.4% after the price at -110 gives full Kelly 5.0%, a quarter is 0.63 units, so 0.5 units.
- **Teaser tickets** keep decision 0062's size (1 unit today), which is the same quarter-Kelly arithmetic on the leg rate.
- **Caps, in units:**
  - 1 a game, across every market and teaser leg;
  - 3 a day and 8 a week (Mountain dates of the games);
  - **shared cause:** bets citing the same news event, or on the same game's script, are one exposure of 1 unit. A second bet on a
    cause that already carries money goes at half size.
- **Hard stop:** real money down 10 units since Dec 17, across every lane, makes every stake $0 until a review session.
- **Lane pause:** a lane promoted to money pauses at -5 units within its first 50 staked picks.

## Shadow first

Every pick and teaser ticket first seen from Dec 17, 00:00 MT gets one frozen row in the new table `shadow_stakes`. The row holds:
- what these rules would stake;
- which rule or cap decided it;
- what the pick actually carried.

The read writes these rows after all picks are issued (`poll.py`). Each read writes only the new table. It never reads back into a pick
or ticket, and a failure there is a log line, never a failed read. The Monday scorecard gains one line that sums it up.

Dry run on the Dec 16 copy, with the start moved back to Dec 1 for that run only:
- 68 picks and tickets;
- the three teaser tickets get 1 unit, as they did live;
- all 64 model picks get $0, because every model lane's low end is below 0 (NFL sides and totals -2.7%, NBA -2.4%, college -2.0%,
  NFL team totals -2.0%);
- one college team total gets $0 for too few closes;
- real money since Dec 1: +1.3 units (two winning tickets, one losing half-unit pick).
- `playbook_picks`, `playbook_grades` and `teaser_tickets` are byte-for-byte unchanged.

## The teaser simulation (20,000 seasons each, 2-team 6-point at -110, pushes left out)

| Leg rate | 12 tickets, 1 unit | 30 tickets, 1 unit | 60 tickets, 1 unit | 12 tickets, 1.5 units | 30 tickets, 1.5 units |
|---|---|---|---|---|---|
| 78.9% (history plus live) | 0.0% | 0.3% | n/a | 0.5% | 2.8% |
| 75.1% (pessimistic, 0062) | 0.1% | **1.7%** | 6.2% | 1.5% | 9.4% |
| 72.4% (no edge) | 0.2% | 4.4% | 16.5% | 2.8% | 18.6% |

The plan's bar was a hard-stop chance of 2% or less at 1 unit. **That holds for the rest of this season (about 12 tickets) and for 30.**
Over a full 60-ticket season at the pessimistic rate it is 6%. That is the stop doing its job if the edge is smaller than history says.
The 1.5-unit column matches decision 0062's figures (0.5%, 1.5%, 2.8% on 12).

Tests: `tests/test_elite_item6.py`:
- each cap, the shared-cause halving, the lane pause and the hard stop;
- the simulation bar;
- a guard that the shadow pass never changes a live row.
