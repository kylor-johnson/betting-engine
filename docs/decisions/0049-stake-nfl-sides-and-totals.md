# 0049: NFL spreads and totals are sent again (2026-12-02)

Replaces: decision 0044 item 1 for NFL spreads and totals (and its Jan 5 2027 path-back date for them). NFL team totals stay tracked, with
news picks in them still sent (decision 0044). Names CHARTER drift guard rule 7 (a lane's state holds until its review date).

Kylor, Dec 2, after the Monday scorecard and the question of why nothing else was being sent: "yes i want the nfl sides and totals sent
if the model finds them". This is his call on a lane state, like decision 0035 for college, not a finding that the lane has an edge.

## Why the date can't wait

His reason, in his words above: he wants the model's NFL picks to bet. The NFL regular season ends Jan 3 2027, before the Jan 5 review,
so waiting means no NFL full-game bets this season. What the evidence says, stated so the choice is made with it: the script's weight
against the close was below 0 on 2023-2026 in every variant research 29 tried; live since Nov 23, NFL full-game picks are 5-3 and
+1.8% after the price against the close on 8 (luck ±1.9%): inside luck either way (Monday scorecard, Dec 1).

## What changes

- `playbook.sports.NFL.full_game: stake`, `paper_markets: [team_total]`. NFL spread and total picks graded A or B are sent to Telegram:
  A = 1 NFL unit, B = half. Team totals stay tracked, not sent, except news picks.
- Picks already frozen as tracked (Jaguars +3.5 and Over 40 this week) stay tracked: a pick never changes after issue. Their games'
  staked slot is free, so the next read issues and sends a staked pick there if the model still finds one at the current number.
- Everything else stays: the 10-unit NFL stop (counts these picks and teaser tickets), the review line (25 staked picks below −1.5%
  closing-line value: one Telegram line), no caps (decision 0041), no weight or threshold changes.

## Kill rules

The charter's: the NFL stop at −10 units pauses NFL picks; the review line at 25 graded staked picks sends one line and calls for a
session. The Monday scorecard shows this lane's closing-line value each week.

Tests updated: the decision 0044-0046 tests that used the live NFL setting as their tracked-lane example now set it in the test.
