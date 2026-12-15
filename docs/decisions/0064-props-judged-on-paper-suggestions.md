# 0064: A props lane the pick rule cannot issue is judged on its paper suggestions and the move test

Date: 2026-12-14. Kylor asked why the NBA model never produces player props, then "yes" to judging props on what they actually produce.

## Why no props are issued

Two settings, each reasonable alone, together make an issued prop impossible at a normal price:

- Decision 0036 (Nov 24) cut the props model's weight against Pinnacle to 25% (NBA) and 15% (NFL), the best weights on the forward test.
- A prop is issued at a 4% edge after the price. At -110 that needs the model to disagree with Pinnacle by about 26 points of chance
  (NBA) or 43 (NFL): edge = weight x disagreement - 2.4% for the price.
- A disagreement of 15+ points is a CHECK, held until the research agent finds a sourced reason, and it never has for a prop.

Since Nov 25: 5,521 NBA props priced, 11 cleared the edge, all 11 held as CHECK, 0 issued (NFL: 1 of 2,760, also held). The 5 NBA and 4
NFL prop picks on record are from Nov 23-24, when the weight was 50% (a 13-point disagreement cleared).

## What changes (the Monday scorecard only)

The props lines stop counting toward "300 picks", which the lane can never reach. When the pick rule cannot issue at today's settings
(the disagreement it needs at -110 is at or above the CHECK line, worked out from config), the line says so, with the numbers, and judges
the lane on:

- its paper suggestions (the model's 5%+ disagreements with Pinnacle, every model version, at Pinnacle's price; decision 0061): today
  NBA 940-918, -82.5 units (luck ±82.5), -2.7% against the close on 1,652; NFL 489-489, -34.6 units, -2.7% on 656. Both losing to the
  close, beyond luck.
- the move test (decision 0063): NBA +0.05, NFL +0.02 against a bar of 0.2.

## Not changed

No weight, edge bar or CHECK line changes. Loosening them would issue picks the paper record already shows losing. Props stay tracked,
not sent; they come back only on a model that passes the move test and beats the close (decision 0063's path).
