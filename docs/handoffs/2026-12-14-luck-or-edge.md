# Handoff: luck or edge? A deep dive on the model and its tracked picks (Dec 14, 2026)

You are a fresh session. Kylor's question: **"Is this still just lucky, or are we starting to find something?"** He wants a point of
view with brains behind it, not a list of what is broken (`docs/handoffs/2026-12-02-direction.md` explains why). Read `CHARTER.md`, then
`PLAYBOOK.md`, then this file. Explain in plain words: he is not a quant. Define Pinnacle and closing-line value (CLV) the first time you
use them.

## Locked (do not reopen, do not change)

- **Read and research only.** No change to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, lane states, weights or thresholds
  (decision 0041: no tuning until Kylor says so). Research scripts go in `scripts/research40/`; the write-up goes in
  `docs/research/40-luck-or-edge.md`. Anything you would change becomes a plain yes/no question with an example bet.
- **Nothing goes back to money from this note.** The way back for a lane is decision 0054's: a new decision note, a model that beats the
  close on games it never saw *and* on its tracked record, and Kylor's yes.
- **The yardstick is Pinnacle's closing line after Wagerhouse's price** (the "one scale" of decision 0044). The win-loss record is the
  thing being judged, not the judge.
- **Units, not dollars**, in anything Kylor reads. Every result carries its luck range.
- **Sharp Football Analysis and any outside picks are a red team only**, never an input (memory and research 38).
- One session owns code at a time. You need no lock for docs and `scripts/research40/`. If you find you need `src/`, stop and ask.

## Where things stand (check every line; the repo wins)

| Fact | Source |
|---|---|
| Since Dec 2 every lane is tracked at $0, not sent; only underdog NFL teaser tickets are real money | decisions 0054, 0055 |
| Tracked, not sent: 58 issued, 50 graded, 32-17-1, +5.51 units | `docs/lanes/TRACKER.md`, Scoreboard |
| The same tracked picks, CLV after the price: negative in 8 of 10 markets with picks, about -1.4% on ~47 (my weighted read of the table) | `TRACKER.md`, "Closing-line value after the price" |
| Staked (Nov 23 to Dec 2): 78 sent, 40-38, +0.28 units, luck range ±9.11 | `TRACKER.md`, Scoreboard |
| Claimed edge at issue on staked full-game picks: +4.1% (handicap +5.3%, price -1.2%) | `TRACKER.md`, "Where the edge came from" |
| CLV "as stored" (on the line) is often positive and "after the price" negative, e.g. college sides +1.3% vs -0.9% on 25 | `docs/lanes/PLAYBOOK-RECORD.md` |
| Betting the gap where Wagerhouse trails Pinnacle: NFL -3.1%, college -1.7%, NBA -1.7% CLV; fresh gaps near zero, standing gaps worse | `docs/lanes/PAPER-LANES.md` |
| Props paper suggestions (5%+ disagreements, flat unit): NBA 59-47, +5.8 units (overs 31-19, +9.2); NFL 27-23, +1.9 units | the NBA/NFL props lane lines in `~/Library/Logs/betting-engine/agent.log`, Dec 14 16:36Z and 16:44Z |
| Underdog teaser legs 10-2 since Dec 1; history 266-70 (79.2%) against 72.4% needed | `docs/cards/*-nfl-teasers.md`, research 33 |
| Weekly self-review re-fit: no market's weight is above zero beyond luck except NFL totals (1.43, 37 graded, under 40 so not applied); NBA team-total weight moved to 0 on Dec 14 | `docs/lanes/SELF-REVIEW.md` |
| Each input on held-out seasons: every NFL and NBA input reads "the close already has it" or worse against the close | `SELF-REVIEW.md`, "Each input on its own" |

Generated files update every hour. Re-read them, and quote the numbers you actually see, with the time.

## Kylor's premise, to test and not assume

He said: "we still are losing CLV, which is always going to be tough when using Wagerhouse bc it's an offshore book and way less updated."
Test it directly. CLV here is measured against **Pinnacle's** close, not Wagerhouse's, so a slow book should make positive CLV *easier*
(stale numbers), not harder. Find out where the CLV is actually lost:
1. The line versus the price: how much of each pick's CLV is on the number and how much is Wagerhouse's -110 (or worse) eating it?
   Would the same picks be positive at DraftKings or FanDuel prices? Action Network's free scoreboard has their lines (decision 0056).
2. Fresh gaps versus standing gaps: is a standing Wagerhouse gap Wagerhouse shading on purpose, not being slow?
3. Timing: CLV by hours before the start (the table in `TRACKER.md`), and whether Pinnacle's guest feed, a cached copy up to 15 minutes
   old (research 27), makes some "gaps" fake.

## The work

1. **Rebuild the record from the database, not the markdown.** `data.nosync/engine.duckdb`: connect through
   `engine.odds.snapshots.connect` (it waits for the lock). Split staked (to Dec 2) from tracked (Dec 2 on), by sport and market, and
   label each pick's kind: playbook, news pick, paper lane, props suggestion, teaser leg.
2. **The luck test, per lane.** For each graded pick, use Pinnacle's no-vig closing chance of the bet at our number to get the wins it was
   *expected* to produce. Compare actual wins to that expectation, with a luck range. Winning more than CLV predicts, on this sample size,
   is luck until shown otherwise. Say how many picks each lane needs before a real edge of +1% or +2% could be told apart from luck.
3. **Count the looks.** The repo reports dozens of cuts (sport × market × lane × timing × side). Say how many you looked at and how many
   would clear "beyond luck" by chance alone. Don't crown the one cut that did.
4. **Chase the bright spots honestly:** NBA props overs, NFL team totals sent (+2.6% on 4), the tracked 32-17-1 run, college totals 7-2,
   picks issued 1-3 days early. For each: is it CLV-backed, or only won games?
5. **Teasers:** is 10-2 in line with the 79.2% base rate, and does Wagerhouse still price the ticket at -110?
6. **Red-team your own answer.** Before writing the verdict, argue the opposite case in a few lines and say why it loses, or why it wins.

## What to hand back

`docs/research/40-luck-or-edge.md`, led by the answer:
- **Verdict per lane, in one word:** *luck*, *something*, or *too early*, with the numbers and luck range behind it and the date or pick
  count at which it can be told apart.
- **One point of view** on where the edge could actually come from at Wagerhouse (or whether the book itself is the limit), with base
  rates. Make the call; don't list options.
- **At most five plain yes/no questions** for Kylor, each with an example bet in units and dollars.
- Commit the note and the scripts. Don't push unless Kylor asks.
