# 0050: Each NFL quarterback valued; the engine prices fresh quarterback news itself (2026-12-02)

Replaces: the flat NFL quarterback size (2.5 to 2.7 points, research 14) in the agent guide and PLAYBOOK §1 and §5; the 3-point limit for
NFL spread entries (decision 0036) where the team's starter is worth more; the script model's yes/no `backup_qb` input.

Kylor, Dec 2: "how would the model not know who the quarterback is? ... what would the line be if Trevor Lawrence is versus if he's out
... we want to be AHEAD of the market. we want to BE SHARP. and not reactive." Then, on research 34's proposal: "yes build it".

## What research 34 found

- The market charges a starter's absence by how much better he is than his replacement: 1.9 + 0.445 × (EPA per dropback gap) × the team's
  dropbacks a game. Fitted on 2016-2022, it beat one flat size on 2023-2026 (off by 2.47 points against 2.74; paired gain 0.27 ± 0.08).
- In the script model, per-quarterback points beat the yes/no flag on 2023-2026 (side error 168.69 → 167.87; 176.02 → 174.22 on
  quarterback-change games) but the model's spreads still lose to the closing line. The edge on quarterback news is being first.
- When a starter who played last week is out, the line moves another 1.55 points after the opener. Questionable starters started 56%.

## What changes

1. `engine.models.nfl_qb`: every past starter-out team-game's value (cached, rebuilt when nflverse files change) and this season's table
   (each team's current starter = who started its latest game; replacement = the team's other listed quarterback with the most dropbacks
   this season or last, skipping anyone ESPN lists). `uv run engine qb-value` prints it; the research agent may run it.
2. The script model's input `backup_qb` becomes `qb_pts`: that value in history, the team starter's value live when he is out and the
   news is priced (3.2 where the rule cannot size it).
3. Engine-priced quarterback news (NFL spreads): ESPN's status or a Rotoworld reporter post on a team's current starter becomes an entry
   of his value × the chance he sits (Out, IR, suspension 100%; Doubtful 91%; Questionable 44%; a later "playing" post cancels it). It goes
   through the same unpriced-part rule as a typed entry (decision 0029). Its news time is the FIRST report of that injury (an "uncertain"
   post or the first ESPN listing in the spell), or the end of the game he left if a relief quarterback took 5+ dropbacks. It counts only
   in the first 6 hours; after that it is treated as priced and the model counts the starter out instead.
4. A typed `adjustments.yaml` entry for the same game and team replaces the engine's. An NFL spread entry may be up to the team's starter
   value plus 1.5 points (other entries: 3, decision 0036). The research agent's Pass verdict does not block an engine entry.

Not built: practice-status chances (full 88%, limited 53%, did not practice 35%: small samples, and the engine does not read practice
reports yet); a starter returning from injury ("in" news); totals (research 34 measured spreads only).

## Why 6 hours

The Dec 2 dry run priced Tyler Shough as unpriced news (Saints +6.5 → +7.5 on the first report, back to +6.5 on other money two days
later) and would have sent Packers −6. A line returning to where it was does not mean the market forgot two-day-old news every outlet
carried. Six hours was set before testing and is not tuned: the room research 34 measured is the move right after the news.

## Kill rules and test

Engine news picks are graded like every pick. They are judged together with the NFL spreads and totals lane (25 staked picks, review
line below −1.5% closing-line value) and on the Monday scorecard. Research 33 found Wagerhouse's lag alone did not beat the price, so
this has to show up against the close. Nothing else changes: units, the NFL stop, no caps (decision 0041), no other weights or thresholds.
