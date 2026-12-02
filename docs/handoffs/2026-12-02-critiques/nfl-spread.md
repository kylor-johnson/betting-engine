# Critique: NFL spread model (`nfl-spread`), Dec 2, 2026

Outside review, one model. Nothing live was changed. Scripts are in `scripts/critique-nfl-spread/`. Data: a copy of `engine.duckdb` taken
Dec 2 at about 2:43 pm MT, plus nflverse history 2016-2026.

## 1. Verdict

- **No edge.** On 2023-2026 games it never saw, the script's spread hurts. Its weight against the closing line is **−0.43 (± 0.14)**:
  significantly *below* zero, not "about zero". Betting its side when it is 2+ points off the close went 187-232 (44.6% ± 2.4%).
- **Track NFL spreads (tracked, not sent) and keep only news picks staked.** That was decision 0044's setup. Staking the script at weight
  0.25 is expected to lose about 10% a bet before luck. Kylor's choice (decision 0049) stands until he changes it.
- **Sure about the history (842 games, 3 standard errors). Not sure about the live record:** three side picks ever, which proves nothing.

## 2. Findings, worst first

### F1. The script's spread is worse than useless against the close in 2023-2026 (method)

Walk-forward, same features and settings as live (`script.FEATURES`, ridge 50, at least 2 games of form), fit on earlier seasons only,
judged against the nflverse closing spread (`wf.py`):

| Season | Games | Fitted weight on our spread (unclipped) | Market error | Our error | Blend at 0.25 |
|---|---|---|---|---|---|
| 2019 | 203 | +0.08 ± 0.24 | 169.9 | 182.2 | 170.2 |
| 2020 | 221 | +0.12 ± 0.26 | 172.6 | 181.4 | 172.6 |
| 2021 | 237 | −0.05 ± 0.25 | 184.3 | 198.7 | 185.5 |
| 2022 | 236 | −0.05 ± 0.25 | 133.9 | 144.0 | 134.7 |
| 2023 | 237 | −0.56 ± 0.30 | 167.4 | 183.8 | 170.0 |
| 2024 | 237 | +0.01 ± 0.26 | 150.5 | 159.5 | 151.0 |
| 2025 | 237 | −0.66 ± 0.24 | 149.5 | 174.0 | 153.7 |
| 2026 so far | 131 | −0.57 ± 0.39 | 129.3 | 143.0 | 131.5 |
| **2019-22 pooled** | 897 | **+0.03 ± 0.12** | | | |
| **2023-26 pooled** | 842 | **−0.43 ± 0.14** | | | |

- The 0.25 blend is worse than the market alone in every season (last column against "Market error").
- Since 2023, going *against* the script would have won 55%. I don't propose that: 2019-22 says zero, and fading a model is not a method.
  It does mean the script is reading something the market has already corrected.
- **No game type rescues it in 2023-26** (16 cells, one model). Weights: QB change −0.37 ± 0.22, no QB change −0.48 ± 0.19, divisional
  −0.89 ± 0.23, non-divisional −0.17 ± 0.18, spread 7+ −0.49 ± 0.23, spread under 7 −0.39 ± 0.18, weeks 1-6 −0.35 ± 0.32, weeks 7+
  −0.45 ± 0.16. The best 2019-22 cell (no QB change, +0.26 ± 0.16) is about what one of 16 cells shows by luck, and it reversed after.
- **Early week** can't be tested: free history has only the close (the ESPN NFL "open" is a spring look-ahead line, `slate.dk_first_seen`).
- **What it costs.** The live rule replayed with Wagerhouse = the close at −110 (`rule.py`): 2023-26, all qualifying sides went 54-62
  (46.6% ± 4.6%), about −11% a bet. At half a unit that is about −0.05 units a pick: small per bet, but it never turns positive.

### F2. Live, the model's quarterback input doesn't mean what it meant in training (bug)

- **Training** (`nfl_qb._walk`, `nfl_qb.py:88-93`): `qb_pts` > 0 for every game the season's established starter (60%+ of earlier starts)
  doesn't start. That **includes a backup's 2nd, 3rd and later starts**: 434 of the 776 starter-out team-games in history (`qb_mismatch.py`).
- **Live** (`playbook._live_nfl`, `playbook.py:889, 913`; `qb_out`, `playbook.py:684`): `qb_pts` > 0 only when a typed or engine entry of
  2.5+ points says the *current* starter is out. The engine's table calls the last game's starter the "starter", so a team on its backup
  for a second week gets `qb_pts` = 0.
- The fitted coefficient is −0.88 points of team score per point of `qb_pts`. So the live number is too high by `0.88 × value` for every
  team still on a backup.
- **This week that is 11 teams, about 1.2 to 3.9 points each:** MIA (McCord for Willis, 4.4 → 3.9 points), PHI (Milton for Hurts, 3.7),
  SF (Jones for Purdy, 3.6), LV (3.4), LAC (3.1), BAL (3.1), ARI (3.0), IND (2.8), PIT (2.4), SEA (1.5), MIN (1.4). The research agent's
  CHECK notes for today say the same thing in words: "If the model is pricing Miami with its usual starter, that is the gap."
- **A related wording bug.** For a Questionable starter the engine's entry is under 2.5 points (0.44 × his value). Once it is older than
  6 hours, the card says "the model counts the starter out instead". But `qb_out`'s 2.5 floor (`playbook.py:889`) drops it, so the model
  counts nothing. Live now: Bengals (Burrow, 2.3) and Bears (Williams, 2.0).
- **What it costs.** At the 0.25 blend, 0.3 to 1.0 point on our number for those teams, roughly 1 to 3 points of win chance, always
  toward the team on its backup. It also moves the CHECK distance.
- **It is not a hidden edge.** I applied the history-style value by hand on this week's slate, using the table's looser "usual" rule.
  The gap to the market shrank on 3 games and grew on 4. It is a correctness fix.

### F3. ESPN tag changes that aren't news are added at full size as "unpriced" (method, with a small bug inside)

- **The rule** (`nfl_qb.auto_entries`, `apply_news` → `slate.unpriced_part`): a quarterback status change in the last 6 hours counts at
  full size, *after* the blend, if Pinnacle hasn't moved since. But a change the market doesn't care about never moves Pinnacle, so
  non-news always looks "unpriced".
- **Applied right now (Dec 2 afternoon):**
  - **49ers −1.7 for "Mac Jones Active → Questionable".** The usual starter Purdy is himself Questionable and practising, so the entry
    values Jones against an "unknown backup". The research agent's own note says that is wrong.
  - **Bears +2.0 for "Caleb Williams Questionable → Active".** The model already counted Williams in (his −2.0 Questionable entry never
    reached the model, F2). So the 0.25 script part of our number now counts his return twice, about +0.5 point.
- **How often ESPN changes are news, in our own snapshots (`timing.py`, Nov 22 - Dec 2).** I took every status change on a current or
  usual starter where the engine's size was 1+ point (about 10). Pinnacle moved in the news direction after our timestamp on 2 of them,
  and both times a reporter had posted minutes earlier. It had already moved before our timestamp on about 3, and didn't move at all on
  about 5. ESPN also resets its list every week: Nov 30 17:02 UTC, 19 backup QBs went "Out → Active" in one read.
- **What it costs.** 1.7 to 2 points on our number for up to 6 hours, about 5 points of win chance. That is enough to make a B pick out of
  nothing. No staked side has come from it yet; the risk is live every Wednesday-Friday.

### F4. The quarterback-news path has not been first at Wagerhouse once (method; small sample)

- **Reporter posts do beat Pinnacle:** Darnold playing (Pinnacle moved 3.5 within 6 hours after), Purdy out (3.5), Herbert out (1.0),
  Mayfield playing (1.0), Shough out (0.5).
- **But none of the clear cases was catchable at Wagerhouse:**
  - Herbert: Wagerhouse moved 2.0 → 2.5 at 21:17 UTC, before the 22:13 post, and stayed half a point above Pinnacle.
  - Purdy: Wagerhouse moved −3 → −2.5 at 22:08, before the 22:21 post. The engine then had **no read from 22:18 to 01:40 UTC**, and both
    books had moved by the next one.
- Research 34's "1.55 points after the opener" is measured opener to close. It is not the gap between our read and Pinnacle's next move,
  which is what the engine needs.
- STATUS.md agrees: the NFL news path has not fired yet. Three cases can't show it never works, but they don't support "the edge is
  being first" either.

### F5. The CHECK hold isn't sorting good picks from bad (method)

- **Same replay as F1, Wagerhouse = the close:**

  | Seasons | Let through (gap 3 or under, what gets staked) | Held by CHECK |
  |---|---|---|
  | 2019-22 | 20-12 | 65-65 |
  | 2023-26 | **6-23** (21% ± 9%) | 48-39 |
  | Pooled 2019-26 | 26-35 (42.6% ± 6.4%) | 113-104 (52.1% ± 3.4%) |

  The difference is inside luck. CHECK neither protects nor selects. On gap bands in `wf.py`, the 2-3 point band is the worst in
  2023-26: 63-94, 40.1% ± 4.0%.
- **Why the staked script-only picks live in that band.** At weight 0.25, a no-price-gap pick needs our number about 0.6-0.8 point off the
  market at a key number. That means the script 2.5-3 points off: exactly the band just under the CHECK line. The Jaguars +3 pick sent
  today is that case:
  - script 2.86 points off the market;
  - −3.4% from the price, +6.9% from the handicap;
  - win chance 55.9% (I re-derived it with `edge_of`: 0.5587).
- **This week CHECK did catch the right games** (Miami, Saints, Patriots, 49ers): the market knew the quarterback and the model didn't (F2).
- **Two process holes:**
  - **The research agent wrote "hold" on the Jaguars side and it had no force.** The row was under the 3-point line, so it went out as a
    plain B. Its note: "I found no news that explains a Jacksonville edge. Nothing found is a hold."
  - **The only CHECK-cleared NFL side, Titans +15 (lost, closing-line value +1.5), was cleared with "no Tennessee starter absence explains
    the gap".** That is "nothing found" in other words, the opposite of the positive sourced reason `valid_clear` is meant to require. It
    passed only because the phrase isn't in `NOTHING_FOUND` (`playbook.py:389-400`). That is a bug: the code doesn't enforce the method.

### F6. A gap where neither the news nor the model counts the starter (bug, rare)

- **What happens.** A fresh engine starter entry of 2.5+ points that Pinnacle has *partly* priced is set to 0 by `apply_news` (decision
  0051). But `qb_out` still sees part of it as unpriced (`slate.unpriced_part`), so it leaves the backup input off.
- **The result.** For up to 6 hours the team is priced with its starter playing, though Pinnacle has started moving for his absence. The
  error favours the team that lost its quarterback.
- **How often.** Not seen in the 10-day log, so I can't measure the cost.

## 3. What holds up (no need to re-check)

- **No look-ahead in the script's form.** Form is built from earlier games only. The schedule adjustment uses the opponent's pre-game
  form. League averages exclude the game being predicted, apart from same-week games that kicked off earlier. Weather, referees and
  injury clusters are not in `FEATURES`. The walk-forward (`script.walk_forward` and my `wf.py`) fits only on earlier seasons.
- **One mild leak.** `qb_pts` sizes (1.9 + 0.445 × …) were fitted on 2016-2022 closing spreads, so the 2019-22 test seasons use sizes fitted
  on themselves. 2023-26 is clean, and that is where the verdict comes from.
- **The actual starter is a fair input in history:** the starter is announced before the close.
- **The bet math is right.**
  - `edge_of` compares win chance without pushes with the price's break-even. That is correct, because a push returns the stake.
  - The landing table reproduces the Jaguars message exactly: 55.9% / 60.2%, and −3.4% from the price.
  - The price-lean fair line (`_fair_line`) and vig removal (`odds.math.no_vig`, proportional) are sound.
- **Stake and message.** B = ½ unit = $25. The Jaguars +3 message carries its stake, its limit and the price/handicap split.
- **Grading.** The Titans +15 grade (L, −0.5 units, Pinnacle close 13.5, closing-line value +1.5) is right.
- **Live record.** NFL sides: one graded (Titans +15, L), the Jaguars +3.5 tracked pick and the Jaguars +3 staked pick, both open. The NFL
  lane as a whole is 5-3, +0.82 units (± 2.75), closing-line value +3.0% on 8. That is mostly totals and team totals, and mostly the price
  part. It says nothing about the spread model.

## 4. Proposals

| # | Proposal | Kind | Test that proves it | Run? |
|---|---|---|---|---|
| P1 | Live `qb_pts` uses the training definition: if the team's starter this week is not the season's established starter (60%+ of earlier starts, as in `nfl_qb._walk`), `qb_pts` = the established starter's value over him, whatever the news entries say. Keep the news path only for changes this week. | Bug fix | A unit test that a backup's second start gets the same `qb_pts` live as `nfl_qb.game_values()` gives the same kind of game in history. Then re-run `live_now.py` and list each game's gap before and after. | Partly: the effect sizes above. It moves gaps both ways, so it is correctness, not edge. |
| P2 | `qb_out` applies decision 0051's rule ("partly priced" auto entry = priced, so the backup input goes on). A stale Questionable or Doubtful entry gives `qb_pts` = value × chance he sits, not 0, so the card's "the model counts the starter out" is true. | Bug fix (first half); the second half changes a model input, so Kylor's call | Unit tests on `qb_out` with a partly priced entry and with a 2.0-point Questionable entry. | No |
| P3 | Tighten `valid_clear`: a clear whose `because` says no absence or news explains the gap is a hold. Better: require the `because` to name what the market has wrong. | Bug fix (the method already requires a positive reason) | Re-run the clears in `docs/cards/decisions/*-checks.yaml`: Titans +15 must fail. | No |
| P4 | An ESPN-only status change counts as fresh news only when a reporter or practice post on the same player lands in the same window, or when it is a real change for this game week (not a weekly list reset or a drop to "Active"). | Method, so tuning: Kylor's call | Replay `timing.py` on each new week. Keep ESPN-only freshness only if, on 30+ events, Pinnacle moves in the news direction after our timestamp more than half the time. Today: 2 of about 10. | Measured only |
| P5 | Put NFL spreads back to tracked, not sent, with news picks still staked (decision 0044's setup). | Lane change: Kylor's call; the drift guard needs a decision note | Already run: F1 (−0.43 ± 0.14 on 842 unseen games) and F5. | Yes |
| P6 | Read Pinnacle and Wagerhouse every 10 minutes from the first quarterback report of a game day to kickoff, not only from 2 hours before the first start. The Purdy news fell in a 3-hour gap with no reads. | Ops, not tuning | Count reporter-led QB moves where we had a read between the post and Pinnacle's move, before and after. | No |

## 5. Where I disagree with earlier research and decisions

- **Research 34 §3, "the fitted weight … is about 0 in every test season".** Not in 2023-26: −0.56 (2023), −0.66 ± 0.24 (2025), −0.57
  (2026), pooled −0.43 ± 0.14. The difference matters: zero means "harmless at 0.25"; negative means staking it at 0.25 costs money.
- **Research 29, "weight −0.11 (± 0.09) on games where both teams started their usual quarterback".** Same direction. Split by era it is
  much stronger: −0.48 ± 0.19 on no-QB-change games in 2023-26, against +0.26 ± 0.16 in 2019-22. Something changed in 2023. I'm not
  claiming what; it fits the market getting sharper on exactly the efficiency and pace numbers the script uses.
- **Research 34 §4 and decision 0050/0051, "the edge is being first to price QB news".** The evidence is an opener-to-close move, not our
  read beating Pinnacle and Wagerhouse.
  - In our own snapshots the reporter posts that led Pinnacle were not catchable at Wagerhouse (F4).
  - The ESPN-status half of the path mostly fires on changes that aren't news (F3).
  - The idea may still be right; the path as built doesn't show it.
- **PLAYBOOK step 2 / the auto-entry card text, "older ones are priced and the model counts the starter out".** False for any entry under
  2.5 points, which covers every Questionable starter (F2).
- **Decision 0049 (stake NFL spreads).** It is Kylor's call and the charter allows it. But the history it overrides is stronger than "below
  0 in every variant": it is about 3 standard errors below 0 in the seasons that matter.

## 6. Seen in passing (other models)

- **NFL totals:**
  - the same `qb_pts` mismatch feeds the total (F2);
  - ESPN-flip total entries are applied as unpriced now: Bears +1.5, 49ers −1.2 (F3).
- **NFL team totals:** they take half of the same news entries (`candidates`, `playbook.py:198`), so F3 reaches them too, and team-total
  news picks are staked.
- **All sports:** a research-agent "hold" on a pick that isn't a CHECK pick has no effect. The Jaguars row is the example.
- **All sports:** `valid_clear` accepts "nothing explains the gap" worded without the exact listed phrases (F5).

## 7. Method

- **Scripts** (all read-only; the QB value cache is redirected to scratch, so nothing in `data.nosync` is written):
  - `common.py`: shared setup.
  - `wf.py`: walk-forward 2019-2026, weights per season and pooled, records by gap band, 16 game-type cells.
  - `rule.py`: the live side rule replayed with Wagerhouse = the close at −110, CHECK let through or held, weights 0.25 and 0.10.
  - `live_now.py`: this week's numbers rebuilt from the database copy, with the QB inputs and news entries.
  - `qb_mismatch.py`: the `qb_pts` coefficient, this week's backup teams, and the count of repeat starts in history.
  - `timing.py`: ESPN and reporter QB events against Pinnacle's spread 12 hours before and 6 hours after.
- **Data:**
  - nflverse play-by-play and games 2015-2026: training from 2016, tests 2019-2026 (2026 = 131 games through week 12);
  - `engine.duckdb` copy, Dec 2 about 21:35 UTC: `playbook_picks`, `playbook_grades`, `alerts_sent`, `line_snapshots` Nov 21 - Dec 2,
    `injury_changes` and `player_news`;
  - `docs/cards/decisions/*-nfl*.yaml`.
- **Variants, all declared before running:**
  - one model, the production features;
  - 2 eras × 8 game types = 16 subgroup cells;
  - 6 gap bands;
  - 2 blend weights in the replay (0.25 and 0.10).
  - No feature or weight was searched. With 16 cells, one at about 1.6 standard errors is expected by luck, and that is what 2019-22
    showed.
- **Luck ranges** are standard errors: ± √(0.25/n) for records, OLS standard errors for weights.
