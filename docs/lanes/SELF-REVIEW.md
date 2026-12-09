# Self-review (generated weekly by the engine; do not edit)

Updated Tue Dec 8, 8:17 PM MT. Decision 0057: every Monday after the scorecard the engine re-fits its weights and judges each lane on its written date, by rules fixed before the data. Money is never switched on or off by code: a passed lane, or a sent lane that fails, becomes a question to Kylor.

## Weights on our own number (learned on graded candidates)

A weight moves only when the fit is outside the current weight's luck range (two standard errors), and by itself only on a tracked market. 0 = our number adds nothing to the market's; 1 = trust ours fully.

| Sport | Market | Graded | Weight in force | Fitted | Luck range of the fit | Tracked or sent | This week |
|---|---|---|---|---|---|---|---|
| College | side | 78 | 0.25 | 0.08 | -0.55 to 0.71 | tracked | inside luck: kept |
| College | team total | 56 | 0.4 | 0.524 | -0.15 to 1.19 | tracked | inside luck: kept |
| College | total | 62 | 0.35 | 0.503 | -0.33 to 1.33 | tracked | inside luck: kept |
| NBA | prop | 3715 | 0.25 | 0.071 | -0.15 to 0.29 | tracked | inside luck: kept |
| NBA | side | 44 | 0.25 | -0.233 | -1.54 to 1.08 | tracked | inside luck: kept |
| NBA | team total | 70 | 0.4 | -0.182 | -0.80 to 0.44 | tracked | inside luck: kept |
| NBA | total | 75 | 0.35 | -0.156 | -0.88 to 0.57 | tracked | inside luck: kept |
| NFL | prop | 1388 | 0.15 | 0.237 | -0.02 to 0.49 | tracked | inside luck: kept |
| NFL | side | 28 | 0.25 | -0.288 | -1.28 to 0.70 | tracked | too few (needs 40) |
| NFL | team total | 25 | 0.4 | -0.104 | -1.09 to 0.88 | tracked | too few (needs 40) |
| NFL | total | 25 | 0.35 | 1.395 | -0.08 to 2.87 | tracked | too few (needs 40) |

## Each input on its own (held-out seasons, every Monday)

Each input is taken out of the script and put back, on seasons the model never trained on. "Adds beyond the closing line" is the betting question: the weight of the input's own part of our number on what the close missed (above 0 beyond luck = it knows something the close did not). "Our number" is the squared-error gain per game from having it (above 0 = closer to the real score). Nothing is switched off by this check; an input that fails is a question to Kylor (decision 0058).

| Sport | Input | Market | Held-out games | Against the close: weight | Verdict | Our number: error gain | Verdict |
|---|---|---|---|---|---|---|---|
| NFL | quarterback value | total | 856 | -0.60 (±0.50) | points the wrong way against the close | -2.23 (±3.63) | no difference beyond luck |
| NFL | quarterback value | side | 856 | +0.34 (±0.49) | the close already has it | +4.92 (±3.35) | makes our number better |
| NFL | offense form | total | 856 | -0.02 (±0.25) | the close already has it | +9.47 (±7.12) | makes our number better |
| NFL | offense form | side | 856 | -0.00 (±0.23) | the close already has it | +13.33 (±6.55) | makes our number better |
| NFL | defense form | total | 856 | -0.09 (±0.50) | the close already has it | +2.91 (±3.22) | no difference beyond luck |
| NFL | defense form | side | 856 | +0.27 (±0.48) | the close already has it | +7.26 (±3.17) | makes our number better |
| NFL | home field | total | 856 | n/a | no difference to measure | -0.04 (±0.13) | no difference beyond luck |
| NFL | home field | side | 856 | +0.35 (±0.45) | the close already has it | +4.98 (±3.28) | makes our number better |
| NFL | schedule adjustment | total | 856 | +0.41 (±0.80) | the close already has it | +1.36 (±1.98) | no difference beyond luck |
| NFL | schedule adjustment | side | 856 | -0.89 (±0.91) | the close already has it | -1.17 (±1.64) | no difference beyond luck |
| NFL | forecast wind | total | 513 | +0.19 (±0.80) | the close already has it | -1.28 (±3.24) | no difference beyond luck |
| NBA | pace | total | 1524 | -0.03 (±0.13) | the close already has it | +29.87 (±14.33) | makes our number better |
| NBA | pace | side | 1524 | +0.05 (±0.28) | the close already has it | +9.35 (±3.73) | makes our number better |
| NBA | scoring efficiency | total | 1524 | -0.12 (±0.32) | the close already has it | +14.37 (±5.77) | makes our number better |
| NBA | scoring efficiency | side | 1524 | -0.01 (±0.12) | the close already has it | +41.49 (±9.08) | makes our number better |
| NBA | home court | total | 1524 | n/a | no difference to measure | +0.00 (±0.01) | no difference beyond luck |
| NBA | home court | side | 1524 | -0.10 (±0.33) | the close already has it | +2.65 (±3.29) | no difference beyond luck |
| NBA | back-to-backs | total | 1524 | -3.76 (±5.98) | the close already has it | -0.14 (±0.31) | no difference beyond luck |
| NBA | back-to-backs | side | 1524 | -0.14 (±0.48) | the close already has it | -0.16 (±2.42) | no difference beyond luck |

## Review plan

| Lane | First look | Must clear (after the price) |
|---|---|---|
| NFL spreads and totals | 25 picks | +0.0% beyond luck |
| NFL team totals | 2027-01-05 | +0.5% beyond luck |
| College spreads and totals | 2027-01-12 | +0.0% beyond luck |
| College team totals | 2027-01-12 | +0.0% beyond luck |
| NBA full-game | 2027-01-15 | +0.0% beyond luck |
| NFL props | 300 picks | +0.0% beyond luck |
| NBA props | 300 picks | +0.0% beyond luck |
| NFL news desk (timing) | 2027-01-05 | first on QB news more often than behind, 10+ events |
| NFL underdog teasers (sent) | 2027-02-15 (each season end) | asked to stop only if below break-even beyond luck |

Rules at each look: beating the close beyond luck and above the bar = PASSED (Kylor is asked); losing beyond luck = FAILED (stays tracked, looked at again in 28 days or after the same count); inside luck = extended once; inside luck twice = FAILED.

## Every look so far

| When (MT) | Lane | Graded | Closing-line value | Verdict | What happens |
|---|---|---|---|---|---|
| no lane has reached its date yet | | | | | |

## Weight changes so far

| When (MT) | Sport | Market | From | To | Graded | Applied |
|---|---|---|---|---|---|---|
| none yet | | | | | | |
