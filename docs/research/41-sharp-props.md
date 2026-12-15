# Research 41: How Warren Sharp gets his NFL props edge, and how we could get one at Wagerhouse (Dec 14, 2026)

Kylor's question: Sharp's bets are mostly NFL player props, the engine never shows him any, and tailing them has been working. How do we
get an edge like that? Sharp is a red team here, never an input (standing rule). **Pinnacle** is the sharpest bookmaker; its line just
before kickoff (the **close**) is the best free estimate of the true chance. **Closing-line value (CLV)** = the chance of winning by
Pinnacle's close minus the chance the price you took needs. Above zero over many bets = a real edge, without waiting on results.
Scripts: `scripts/research41/`.

## 1. His record

- He claims 100-56 (64%), +19.25 units since Thanksgiving, and 20 profitable seasons in 21.
- The Thanksgiving start was picked after the streak, and many of the bets are props in the same game, which win or lose together.
  So 64% over three weeks says little.
- The long track record is the better evidence, and it is self-reported.

## 2. The luck-free test: his props from last weekend against Pinnacle

38 props (longshot ladders left out). 23 were on markets Pinnacle posts; 15 were longest reception, rush or completion, which Pinnacle
doesn't post. For each of the 23: his number and price, Pinnacle's first line we saw and its close, and CLV at his number. When his line
differs from Pinnacle's, the close is moved to his line on our props model's outcome curve.

- **Average CLV: +2.7% (luck ±2.8) on 23.** Positive on 15 of 23. One weekend, so the sign is all it shows.
- **Record 15-5.** By Pinnacle's close he should have won about 11.2 of those 20 (luck ±4.4). The rest is luck on top of a real but
  modest edge.
- That fits a long-run edge of a few percent, worth about 55-56% at -110, not 64%.

Where the CLV came from:

1. **Being early.** In 8 picks Pinnacle moved 4+ yards, carries or catches toward him after release: Kyle Monangai carries (Pinnacle
   11.5 to 18.5, a role change), Ted Hurst, Jonathan Taylor (the McGowan practice report, research 38), J.J. McCarthy, Jaylen Warren,
   Josh Jacobs, RJ Harvey, Jayden Daniels. These picks hold nearly all of his CLV. It is the same edge research 34 found for us on
   quarterback news: knowing about a role change before the market.
2. **Shopping five books.** He names DraftKings, FanDuel, BetMGM, Hard Rock and Caesars, whichever has the best number. Example: Jaylen
   Waddle under 4.5 catches at DraftKings while Pinnacle had 3.5 (+13.6%).
3. **Markets with no sharp line.** 40% of his picks are "longest" props, which books set by formula and sharp bettors mostly ignore.
   Wagerhouse posts these too (9 longest-reception and 2 longest-completion props for Monday night).
4. **Not a blanket under bias.** On 2,000+ Pinnacle NFL props this season, overs won about as often as priced, by stat (low-line
   receptions overs 55% against 49.5% priced, the opposite way, inside luck). His many unders are case by case.

Six of his 23 had negative CLV (Bowers, McConkey, Josh Allen, Ward, Hubbard, Daniels). Picks that lose to the close are normal even for
a good handicapper.

## 3. Kylor's own Wagerhouse results since Thanksgiving

- **All bets: 114-75, +$732, +15.8% return on risk.**
- **NFL player props: 17-6, +$196 (+36%, luck ±35%).** Inside luck on 23 bets.
- Wagerhouse props are mostly priced -115 on both sides, so they need 53.5% to break even. Sharp's best-of-five-books price is about
  -113 (53.1%), and his number is often a half-point to a point better than one book offers. Each extra 5 cents costs about 1% of win
  chance. On an edge of about 3%, paying 10 cents more or taking a point worse leaves little.

## 4. Point of view: where an edge could come from for us

Sharp doesn't beat Pinnacle with a better projection. He beats the books that are slow to react, by being first on role news, shopping
for the best number, and playing markets with no sharp line. Our props model tries the hardest thing instead, out-projecting Pinnacle's
own number, and the test says it can't (paper suggestions −2.7% against the close on 656; move test +0.02).

**The new fact (decision 0065).** Wagerhouse's straight NFL props can be read with the call the engine already uses. They were never
logged. On Monday night, at kickoff, they sat close to Pinnacle (26 matched, most −1% to −5% after Wagerhouse's price; two small
positives). That is expected right before kickoff. The question is whether Wagerhouse stays on old numbers for hours after news
(Taylor 71.5 while Pinnacle had 77.5). Only logging every read answers it, and that started tonight.

Order of work (none of it sends a bet):

1. **Measure Wagerhouse's lag on props** (2-3 weeks of logs). For each Wagerhouse prop line, how far is it from Pinnacle's no-vig
   number, how long does a gap last, and does Pinnacle's close agree with Pinnacle or with Wagerhouse? This is the props version of
   research 33. Game lines failed that test after the price. Props have a wider margin, so a gap must be bigger, but props get much less
   attention at Wagerhouse than spreads.
2. **Be first on role news.** The newcomer fix (`docs/handoffs/2026-12-14-props-newcomers.md`: Dobbins), the practice-report trend
   (research 38, item 1), and a log of whether Pinnacle moved before or after our read. Monangai and Taylor are this kind of pick.
3. **Longest-play props**, which Wagerhouse posts and Pinnacle doesn't. Our own price from nflverse play-by-play (every catch and run,
   2018-2025), judged on results over hundreds of props, because there is no sharp line to grade against.

Bar for any of them: the move test (decision 0063) and CLV against Pinnacle's close after Wagerhouse's price, then Kylor's yes.

## Method notes

- Pinnacle's prop rows come from `prop_evals` (first read and last read before kickoff, no vig). The release times of Sharp's picks are
  unknown, so "first read" is ours, not his.
- Moving the close to his line uses `props.Model(2026)`'s outcome curve for that stat. For yard props it moves slowly (Cam Ward: 9 yards
  better than the close is worth only 3.8 points), so CLV on line-shopped picks is, if anything, understated.
- Unmatched: Dylan Sampson, Kaytron Allen, Patrick Mahomes rushing, AD Mitchell, Xavier Restrepo and Dobbins had no Pinnacle line.

## The table

| Pick | Book price | Pinnacle first read | Pinnacle close | His number vs close | Fair chance at his number (close) | Needed | CLV | Result |
|---|---|---|---|---|---|---|---|---|
| Denzel Boston under 2.5 receptions | -101 DK | 2.5 (50% over) | 2.5 (48% over) | +0 | 52.3% | 50.2% | +2.0% | W (2) |
| Chris Godwin under 2.5 receptions | -114 FD | 2.5 (56% over) | 2.5 (47% over) | +0 | 53.4% | 53.3% | +0.1% | - |
| Samaje Perine under 8.5 carries | +102 DK | 9.5 (51% over) | 8.5 (46% over) | +0 | 54.3% | 49.5% | +4.8% | W (6) |
| D'Andre Swift under 13.5 carries | -120 MGM | 13.5 (52% over) | 13.5 (42% over) | +0 | 57.8% | 54.5% | +3.2% | - |
| Christian McCaffrey under 15.5 carries | -135 MGM | 15.5 (53% over) | 14.5 (48% over) | +1 | 57.8% | 57.4% | +0.4% | L (16) |
| Jaylen Waddle under 4.5 receptions | -122 DK | 3.5 (50% over) | 3.5 (45% over) | +1 | 68.6% | 55.0% | +13.6% | W (4) |
| Brock Bowers over 64.5 receiving yards | -113 FD | 63.5 (50% over) | 64.5 (48% over) | +0 | 47.9% | 53.1% | -5.1% | L (55) |
| Dylan Sampson under 44.5 rushing_yards | -115 DK | not posted | | | | | | |
| Jayden Daniels under 234.5 passing yards | -113 FD | 234.5 (47% over) | 230.5 (49% over) | +4 | 52.4% | 53.1% | -0.7% | W (79) |
| Tetairoa McMillan over 68.5 receiving yards | -113 FD | 68.5 (50% over) | 68.5 (53% over) | +0 | 52.8% | 53.1% | -0.3% | W (71) |
| Ladd McConkey over 61.5 receiving yards | -113 FD | 56.5 (50% over) | 55.5 (57% over) | -6 | 51.6% | 53.1% | -1.5% | L (60) |
| Ted Hurst over 30.5 receiving yards | -113 DK | 27.5 (50% over) | 36.5 (49% over) | +6 | 60.4% | 53.1% | +7.3% | W (75) |
| Kyle Monangai over 12.5 carries | -114 FD | 11.5 (47% over) | 18.5 (47% over) | +6 | 80.6% | 53.3% | +27.3% | W (21) |
| Kaytron Allen under 8.5 carries | -110 DK | not posted | | | | | | |
| Geno Smith under 31.5 attempts | -124 DK | 30.5 (49% over) | 30.5 (49% over) | +1 | 55.4% | 55.4% | +0.0% | L (39) |
| Josh Allen over 30.5 rushing yards | -114 FD | 30.5 (50% over) | 31.5 (49% over) | +1 | 50.0% | 53.3% | -3.3% | W (49) |
| Patrick Mahomes over 11.5 rushing_yards | -114 FD | not posted | | | | | | |
| Pat Bryant over 33.5 receiving yards | -115 FD | 33.5 (50% over) | 34.5 (52% over) | +1 | 53.6% | 53.5% | +0.1% | W (79) |
| Chuba Hubbard over 20.5 receiving yards | -114 FD | 20.5 (50% over) | 20.5 (52% over) | +0 | 52.0% | 53.3% | -1.2% | W (21) |
| AD Mitchell under 2.5 receptions | -108 FD | not posted | | | | | | |
| Jaylen Warren under 59.5 rushing yards | -111 DK | 63.5 (50% over) | 54.5 (49% over) | +5 | 56.2% | 52.6% | +3.6% | - |
| Xavier Restrepo over 3.5 receptions | -130 CZR | not posted | | | | | | |
| Mason Taylor over 17.5 receiving yards | -111 DK | 17.5 (50% over) | 17.5 (52% over) | +0 | 51.8% | 52.6% | -0.8% | W (54) |
| J.J. McCarthy under 197.5 passing yards | -114 CZR | 211.5 (50% over) | 192.5 (47% over) | +5 | 57.2% | 53.3% | +3.9% | W (166) |
| Jonathan Taylor over 71.5 rushing yards | -114 DK | 72.5 (50% over) | 77.5 (53% over) | +6 | 58.4% | 53.3% | +5.1% | W (107) |
| Cam Ward over 233.5 passing yards | -115 MGM | 236.5 (53% over) | 242.5 (48% over) | +9 | 51.8% | 53.5% | -1.7% | W (256) |
| RJ Harvey over 20.5 receiving yards | -120 MGM | 22.5 (50% over) | 24.5 (50% over) | +4 | 56.6% | 54.5% | +2.1% | W (66) |
| Josh Jacobs under 58.5 rushing yards | -115 MGM | 57.5 (50% over) | 52.5 (50% over) | +6 | 57.4% | 53.5% | +3.9% | L (76) |
| J.K. Dobbins over 15.5 rushing_yards | -110 DK | not posted | | | | | | |

Graded against Pinnacle: 23 picks. Average CLV at his number and price: +2.7% (luck ±2.8).
Positive CLV on 15 of 23. Record on these: 15-5, +5.61 units at his sizes.
Markets Pinnacle does not post (longest reception/rush/completion): 15 picks.

## Addendum (Dec 14, late): ideas from Kylor's props research pack, parked for the post-freeze session

The pack (`~/Downloads/Player props research pack ...md`, read at commit 76b3d95, before this note and decision 0065) mostly repeats
this note. Three things in it are new:

1. **Price paid at Wagerhouse vs Sharp's card.** On the 13 winning bets that match the card, Kylor's Wagerhouse break-even averaged
   55.9% against the card's 53.4%: about 2.5 points of win chance. Sharp's +2.7% CLV (±2.8) is measured at his best-of-five-books
   price, so tailing him at Wagerhouse likely keeps little or none of it. Lines differ too, in both directions (Cam Ward over 229.5 at
   Wagerhouse against 233.5 on the card, which helped). Post-freeze test: grade Kylor's own tailed props at his Wagerhouse line and
   price against Pinnacle's close, not Sharp's.
2. **Related lines that disagree.** The card pairs volume unders (9 of 11 receptions and attempts bets) with yardage overs (all 8
   receiving-yards bets). Test on the Wagerhouse prop log: for each player with both a receptions line and a receiving-yards line, the
   yards per catch the two lines imply, compared with his history. Pre-register the bar; judge on CLV after the −115 price.
3. **NBA totals scoring level** (from the CBB pack): if the NBA script carries last season's scoring level, it would lean over in a
   season when scoring fell, which may explain why NBA totals fail the move test (−0.07, wrong way). One check, after the freeze.
