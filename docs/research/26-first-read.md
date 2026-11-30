# 26. First read of the live picks (Mon Nov 30, 2026)

Read-only. No code or settings changed. Data: `engine.duckdb` copy taken Nov 30 about 1pm MT; picks issued Nov 21 to 29. Closing-line value (CLV) = how much better our frozen number is than Pinnacle's last read before the start, in win chance. Above 0 = beat the close.

## The answer in plain English

1. **The staked picks are at zero, not winning.** 66 graded picks, average CLV -0.23% (give or take 0.47). That is indistinguishable from nothing. It is not evidence of an edge.
2. **The "Wagerhouse trailing Pinnacle" paper picks lose the close, and it is not the juice.** 100 graded, CLV -2.33% (give or take 0.33). Their average break-even price is 52.5%, the same as a plain -110, so price is not the cause. The number moves away from us after we take it.
3. **Why: in this data Pinnacle moves toward Wagerhouse, not the other way.** When Wagerhouse and Pinnacle differ, Pinnacle's close ended up closer to Wagerhouse's number about 3 times in 4 (sides, 152 games). That is the opposite of the premise we are betting on.
4. **Two ways that can be true, and we cannot yet tell them apart.** Either Wagerhouse really leads on these games, or the Pinnacle number we read is slower than the real Pinnacle. Evidence for the second: our Pinnacle line changed in only 1.5% of consecutive hourly reads, against 2.9% for Wagerhouse (a sharp book normally moves more often, not less), and DraftKings sided with Wagerhouse in 84 of 150 disagreements.
5. **The one positive signal is the STALE NUMBER alerts: 31 graded, CLV +3.24% (give or take 0.67).** NFL 9 at +4.9%, College 19 at +2.6%, NBA 3 at +2.6%. Caution: an alert only fires when the gap already looks worth 2%+, so most of that is built in. And these are fresh gaps right after news, while the losing paper picks are mostly standing gaps seen on hourly reads. That fits "Wagerhouse is slow right after news, but standing differences are Wagerhouse being right." It is a hypothesis from 31 picks, not a finding.

## What this does not tell us

- One week of picks, and many of them overlap (several per game). Treat the effective sample as smaller than it looks.
- I looked at about 35 buckets below. Roughly two will look good by luck. Nothing below is a reason to change a rule.
- CLV is a compass, not proof, and says nothing about whether we would have won.

## Check 1: where is any value inside the staked picks? (`playbook_picks`, 66 graded)

| Split | Result |
|---|---|
| Sport | College 38 picks +0.63%; NFL 12 picks +1.99%; **NBA 16 picks -3.46%** |
| Market | Sides 18 +2.67%; totals 9 +0.18%; **team totals 30 -1.97%**; **props 9 -2.71%** |
| Edge claimed | Under 4%: 28 picks -0.39%; 4 to 6%: 33 picks -0.36%; 6 to 10%: 5 picks +2.41%. A bigger claimed edge did not clearly mean a bigger CLV. |
| Time before kickoff | 3 to 12 hours before: 20 picks -2.51%; 3+ days before: 14 picks +2.66%; under 3 hours: 24 picks -0.94% |
| Price | Exactly -110: 27 picks +1.91%; worse than -110: 18 picks -3.24% |

Only things worth following up, as questions: **team totals and NBA are the weak spots** (together about 40 of the 66 picks), and sides look better than the rest. With samples this small these are leads, not rules.

## Check 2: is it the price? (`paper_lane_picks`, 100 graded)

No. Average break-even price 52.48% (a flat -110 is 52.38%). By price: -110 picks -2.39%, better-than-110 -2.39%, worse -1.72%. Gap size did not matter either: gaps of 0.5 point or less, 0.5 to 1, and over 1 all landed at -2.2% to -2.4%. The loss is the line moving, not the juice. NFL's worse break-even (53.2%, mostly -120 prices) costs about 0.8 points of the -3.6%.

## Check 3: Wagerhouse's speed (`engine wh-edge`)

- Fast-read data so far: 82 timed moves; Wagerhouse was still 20+ minutes behind after 59% of them and matched within 10 minutes after 26%. Per sport the verdict still says "too early" (8 to 24 timed moves each).
- Hourly view: Wagerhouse takes a median of about 11 hours to follow Pinnacle on college and NFL full-game moves, but on NBA about 1 to 1.5 hours. Many moves were never followed before kickoff. That fits "slow after news" and does not fit "leads on standing gaps". The two readings do not conflict only if the gaps in check 2 are mostly standing differences, which is the hypothesis in point 5.

## Suggested next steps (each a yes or no for Kylor)

1. **Test the Pinnacle feed against a second look.** For a day, read Pinnacle's own website for a few live games at the same minute as the engine, and see if the engine's number is behind. This decides whether the whole "trailing" lane is built on a lagging reference. If it is behind, the paper lane's CLV numbers are wrong in both directions and the fix is the feed, not the model. This is the single most important open question.
2. **Split the paper lane into fresh gaps (inside a fast-read window, after a Pinnacle move) and standing gaps.** No rule change; only a label, so the two groups are graded separately from now on. This tests point 5 at no cost.
3. **Do not change any rule yet.** Decision 0041 (no tuning) stands. Nothing here clears a bar for a change.

Method: SQL on a copy of the database; scripts were scratch files and are not kept. All figures are from `playbook_picks`/`playbook_grades`, `paper_lane_picks`/`paper_lane_grades`, `stale_alerts`/`stale_grades`, `line_snapshots` and the `engine wh-edge` output.
