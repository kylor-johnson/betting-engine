# Research 43: When the US books move and Wagerhouse hasn't (pre-registration, Dec 16, 2026)

Source: `docs/handoffs/2026-12-16-elite-plan/PLAN.md` item 5; Kylor said go on item 5. Script: `scripts/research43/steam.py`.
Money: none. Wagerhouse stays the only place a bet could ever go; the other books are only a signal.

**Pinnacle** is the sharpest bookmaker; its last line before the start (**the close**) is the best free estimate of the true odds.
**Closing-line value after the price** is Pinnacle's no-vig closing chance of the bet, using its closing line and price, minus the chance
Wagerhouse's price needs (decision 0069). Above 0 means beating the market after paying Wagerhouse's margin.

## The question

When FanDuel, BetMGM, bet365 and BetRivers move a side or total and Wagerhouse hasn't moved yet, is Wagerhouse's stale number worth
money after its price, against Pinnacle's close?

## My prior, said before any outcome is seen

**I expect it to fail.** US retail books usually follow Pinnacle and the market makers rather than lead them. The nearest evidence is
research 40's "fresh gap" result (Wagerhouse behind Pinnacle right after Pinnacle moved): +2.1% on the number, −0.4% after the price on 75
gaps. That is break-even at best. The test is worth running anyway because it costs nothing: the data is already logged every read.

## What fires a trigger (fixed; `steam.triggers`)

At each read t where the US books were read, for each game and market (spread, total):

1. **US median M_t:** the median of the four books' lines; it needs 3 or more of the 4 quoting. t−1 is that game's previous read with a
   US median, however long ago.
2. **The US books moved:** |M_t − M_{t−1}| ≥ 0.5 points.
3. **Wagerhouse hasn't:** Wagerhouse's last line at or before t equals its last line at or before t−1.
4. **Wagerhouse is better:** for a bet in the direction the books moved, Wagerhouse's number is 0.5 points or more better than M_t.
   A lower home spread backs the home side; a higher total backs the over.
5. **Time:** the start is 30 minutes or more after t.
6. **Once:** only the first trigger per game and market.

Subtypes, reported but not tested on their own: **S1**, Pinnacle did not move in the same direction between t−1 and t (the US books
led); **S2**, it did.

## What is measured

**Primary outcome.** Closing-line value after Wagerhouse's price, on Pinnacle's priced close (`playbook.side_total_close`, the same
grading as every playbook pick). It is graded at **Wagerhouse's number and price on its first read after t**, because Kylor places by
hand. If the line moved by then, the moved number counts. A trigger with no Wagerhouse number on that read, or none before the start, is
not graded and is reported as missed. A trigger with no priced Pinnacle close is also reported and not graded.

**Secondary outcomes (they never decide a pass):**
- the share of the gap (M_t − Wagerhouse) that Pinnacle's close confirmed, averaged, with its luck range;
- the results check: wins against the wins the priced close expected.

## Data, sample and stopping

- **Test set:** reads from Dec 17, 2026, 00:00 MT (`TEST_FROM`). That is after this note is committed.
- **Dec 3-16 reads** were used once, with `--count-only`: trigger counts only, no closes, prices or results (the log is below).
- **Stop:** the first 150 triggers in time order, or the end of Feb 15, 2027, whichever comes first.
  - If Feb 15 arrives with **fewer than 60**, the verdict is **too rare** and the test is dropped.
  - If Feb 15 arrives with **60-149**, collection continues without a look until 150, or until the end of Apr 20, 2027 (the end of the
    NBA season), whichever comes first. This resolves a gap in the plan's wording, which did not say what happens between 60 and 150.
    It adds no look.
- **One look at outcomes, at the stop.** `--final` refuses to run before the stop rule is met; `--count-only` never reads a close.
- **No re-cuts.** No threshold, book, market, sport or subtype is changed after this commit. A changed rule is a new test with a new
  pre-registration and a new test set starting after it.

## Pass and fail

- **Pass:** on 150 graded-or-missed triggers, the average closing-line value after the price is above 0 and its 2-standard-error low end is
  above 0. Missed triggers don't count toward the average. A pass earns only a tracked $0 lane. Money comes later, and only through
  the bars in decision 0069.
- **Too rare:** fewer than 60 triggers by Feb 15, or fewer than 150 by Apr 20.
- **Fail:** anything else.

## Count-only log (Dec 3-16, before the test set; no outcomes)

Command: `steam.py <copy> --count-only --since 2026-12-03T00:00 --until 2026-12-17T00:00`, on the Dec 16 evening copy.

- **100 triggers in 14 days, about 50 a week:** NBA 63, NFL 20, college football 17. At that rate, 150 arrives around Jan 7, well
  before Feb 15. College football ends with the bowls, so the mix will shift to the NBA and the NFL.
- **Subtypes:** S1 (US books moved, Pinnacle didn't) 86, S2 14.
- **Sizes:** the US move was 0.5 points in 58 and 1 point in 27. Wagerhouse was better by exactly 0.5 in 83.
- **Timing:** t−1 was one read (about an hour) before t in 73 triggers; 8 followed an overnight gap of 10 hours or more.
- **Data check:** across 5,963 paired reads, the US median sits a median 0.25 points from Pinnacle on sides and totals. It is never more than
  3 points off and never flips sign, so the books read the same way round.
