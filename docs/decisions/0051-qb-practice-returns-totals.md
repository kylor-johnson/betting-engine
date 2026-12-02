# 0051: Quarterback news includes practice reports, returning starters and totals; Pinnacle's size wins once it reacts (2026-12-02)

Adds to decision 0050. Kylor, Dec 2, on the three items decision 0050 left unbuilt: "do it build and include".

## What changes

1. **Every quarterback who matters this week has a timeline** (`engine.models.nfl_qb.news`): ESPN status changes, reporter posts
   (playing / not playing / uncertain) and practice reports (Rotoworld headlines; nflverse's official last practice as the starting point).
   After each event the engine works out again the chance the starter sits, or a returning starter plays (research 34b tables). Practice
   levels and reporter calls reset when the team's last game ends; ESPN's status carries over.
2. **The news is the change.** Each event's entry is the value times the change in that chance. Changes older than 6 hours are one entry
   marked priced (the model counts the starter out, decision 0050); each fresh change is its own entry. So a Wednesday "did not practice"
   on a Questionable starter adds 16% of his value, a full practice takes 33% off, and an upgrade from Questionable to Out adds the rest.
3. **Returning starters.** A team's usual starter (3+ starts) who is not its current starter, and has been injured (listed at some point),
   makes his team better by his value over the current starter times his chance to play. A benched starter is not a return.
4. **Totals.** Every entry also moves the game total: 1.35 + 0.329 × the quality gap × dropbacks, times the same change (research 34b).
   A typed `adjustments.yaml` total entry for the game replaces the engine's.
5. **Pinnacle's size wins once it reacts.** An engine entry counts only while Pinnacle has not moved for it since the news. If Pinnacle
   has moved at all, the entry counts for nothing: our per-quarterback size is off by about 2.5 points a game (research 34), so a
   disagreement on size is not an edge. The edge is being first. Typed entries keep the partly-priced rule (decision 0029).
6. **Left his last game:** every later rise in his chance to sit is dated to the end of that game (the TV audience saw it), so it is
   priced; a later "playing" report keeps its own time. Replaces decision 0050's rule of moving one news time.
7. Engine entries are not held to the typed-entry limits (decision 0036): their sizes are measured, not typed.

## Not built

A starter not on the injury report who misses practice (measured 50% start on 18 cases, too few and mostly mid-week noise). Practice
reports that name no level ("will practice Wednesday") are ignored.

## Kill rules and test

As decision 0050: graded with the NFL spreads and totals lane (25 staked picks, review line below −1.5% closing-line value) and on the
Monday scorecard. Totals picks count toward the same lane. Nothing else changes.
