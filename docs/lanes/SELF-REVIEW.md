# Self-review (generated weekly by the engine; do not edit)

Updated Mon Dec 14, 9:02 AM MT. Decision 0057: every Monday after the scorecard the engine re-fits its weights and judges each lane on its written date, by rules fixed before the data. Money is never switched on or off by code: a passed lane, or a sent lane that fails, becomes a question to Kylor.

## Weights on our own number (learned on graded candidates)

A weight moves only when the fit is outside the current weight's luck range (two standard errors), and by itself only on a tracked market. 0 = our number adds nothing to the market's; 1 = trust ours fully.

| Sport | Market | Graded | Weight in force | Fitted | Luck range of the fit | Tracked or sent | This week |
|---|---|---|---|---|---|---|---|
| College | side | 78 | 0.25 | 0.08 | -0.55 to 0.71 | tracked | inside luck: kept |
| College | team total | 58 | 0.4 | 0.55 | -0.05 to 1.15 | tracked | inside luck: kept |
| College | total | 63 | 0.35 | 0.545 | -0.17 to 1.26 | tracked | inside luck: kept |
| NBA | prop | 5053 | 0.25 | 0.108 | -0.08 to 0.30 | tracked | inside luck: kept |
| NBA | side | 66 | 0.25 | 0.016 | -1.12 to 1.15 | tracked | inside luck: kept |
| NBA | team total | 93 | 0.4 | -0.287 | -0.84 to 0.27 | tracked | moved to 0 |
| NBA | total | 99 | 0.35 | -0.193 | -0.85 to 0.46 | tracked | inside luck: kept |
| NFL | prop | 1998 | 0.15 | 0.177 | -0.04 to 0.40 | tracked | inside luck: kept |
| NFL | side | 39 | 0.25 | 0.202 | -0.71 to 1.12 | tracked | too few (needs 40) |
| NFL | team total | 34 | 0.4 | 0.184 | -0.66 to 1.03 | tracked | too few (needs 40) |
| NFL | total | 37 | 0.35 | 1.434 | 0.06 to 2.80 | tracked | too few (needs 40) |

## Each input on its own (held-out seasons, every Monday)

Each input is taken out of the script and put back, on seasons the model never trained on. "Adds beyond the closing line" is the betting question: the weight of the input's own part of our number on what the close missed (above 0 beyond luck = it knows something the close did not). "Our number" is the squared-error gain per game from having it (above 0 = closer to the real score). Nothing is switched off by this check; an input that fails is a question to Kylor (decision 0058).

| Sport | Input | Market | Held-out games | Against the close: weight | Verdict | Our number: error gain | Verdict |
|---|---|---|---|---|---|---|---|
| NFL | quarterback value | total | 857 | -0.55 (±0.49) | points the wrong way against the close | -1.98 (±3.66) | no difference beyond luck |
| NFL | quarterback value | side | 857 | +0.33 (±0.49) | the close already has it | +4.93 (±3.35) | makes our number better |
| NFL | offense form | total | 857 | -0.02 (±0.25) | the close already has it | +9.43 (±7.11) | makes our number better |
| NFL | offense form | side | 857 | -0.00 (±0.23) | the close already has it | +13.31 (±6.54) | makes our number better |
| NFL | defense form | total | 857 | -0.05 (±0.50) | the close already has it | +3.09 (±3.23) | no difference beyond luck |
| NFL | defense form | side | 857 | +0.27 (±0.48) | the close already has it | +7.27 (±3.17) | makes our number better |
| NFL | home field | total | 857 | n/a | no difference to measure | -0.04 (±0.13) | no difference beyond luck |
| NFL | home field | side | 857 | +0.35 (±0.45) | the close already has it | +4.97 (±3.28) | makes our number better |
| NFL | schedule adjustment | total | 857 | +0.45 (±0.80) | the close already has it | +1.43 (±1.99) | no difference beyond luck |
| NFL | schedule adjustment | side | 857 | -0.89 (±0.91) | the close already has it | -1.17 (±1.64) | no difference beyond luck |
| NFL | forecast wind | total | 524 | +0.15 (±0.80) | the close already has it | -1.41 (±3.19) | no difference beyond luck |
| NBA | pace | total | 1553 | -0.02 (±0.13) | the close already has it | +30.06 (±14.11) | makes our number better |
| NBA | pace | side | 1553 | +0.04 (±0.27) | the close already has it | +9.11 (±3.69) | makes our number better |
| NBA | scoring efficiency | total | 1553 | -0.13 (±0.32) | the close already has it | +14.44 (±5.73) | makes our number better |
| NBA | scoring efficiency | side | 1553 | -0.01 (±0.12) | the close already has it | +41.43 (±8.96) | makes our number better |
| NBA | home court | total | 1553 | n/a | no difference to measure | +0.00 (±0.01) | no difference beyond luck |
| NBA | home court | side | 1553 | -0.08 (±0.33) | the close already has it | +2.80 (±3.26) | no difference beyond luck |
| NBA | back-to-backs | total | 1553 | -3.75 (±5.97) | the close already has it | -0.14 (±0.30) | no difference beyond luck |
| NBA | back-to-backs | side | 1553 | -0.14 (±0.48) | the close already has it | -0.16 (±2.38) | no difference beyond luck |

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
| Dec 14 | NBA | team total | 0.4 | 0 | 93 | yes |
