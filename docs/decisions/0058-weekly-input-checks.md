# 0058: Each input in the game scripts is checked on its own every Monday (2026-12-08)

Builds on: decision 0057 (the weekly self-review), whose "not covered" line said inputs were learned only through the script's overall
weight. Kylor, Dec 8: "yes do it". Money: none. Nothing is switched on or off by this check.

## What it does (`src/engine/reports/input_checks.py`, inside `engine review`, Mondays after the scorecard)

Each input is taken out of its script and put back, on seasons the model never trained on (walk-forward). Two questions, with luck ranges:
- **Does it add anything the closing line doesn't already have?** The weight of the input's own part of our number on what the close
  missed. Above 0 beyond luck = it knows something the market's last number did not. This is the betting question.
- **Does it make our number closer to the real score?** Squared-error gain per game.

NFL (held out 2023 on, 856 games): quarterback value, offense form, defense form, home field, schedule adjustment, forecast wind (totals,
day-before forecasts, outdoor games 2024 on, 513 games). NBA (every season after the first two, 1,524 games): pace, scoring efficiency,
home court, back-to-backs. Data refreshes daily (nflverse, ESPN box scores, Open-Meteo), so each Monday includes the new week.

Results go in `input_checks`, on `docs/lanes/SELF-REVIEW.md`, and as one Telegram line per input whose verdict changed.

## Why it flags instead of switching off

Taking an input out of a script also changes the props and the news desk that read the same numbers. Switching off stays a decision note with
Kylor's yes (charter drift guard rule 3). The check makes that question come to him automatically, with the numbers.

## First look (Dec 8)

- **Nothing adds beyond the closing line,** in either sport. That matches research 15-36: each input is real (most make our number closer
  to the score) but the close already has it.
- **NFL quarterback value on totals points the wrong way** against the close (weight −0.60 ± 0.50). On sides it helps our number but the
  close already has it.
- **Forecast wind** (the one NFL model that passed a test, research 05): the close already has it on 2024+ forecasts (+0.19 ± 0.80, 513
  games). Its lane note still says "passed a test, weaker lately"; whether to switch it off is Kylor's call.
- **NBA pace and efficiency** make our number much better but the close already has them; home court and back-to-backs add nothing.

## Sport parity

College: not covered. Its season is over and its script lost walk-forward (research 23); add its inputs before the 2027 season.
