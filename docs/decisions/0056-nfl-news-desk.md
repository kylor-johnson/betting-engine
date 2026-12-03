# 0056: The NFL news desk: quarterback news read with its context, measured base rates, counted once, timed (2026-12-02)

Replaces: decision 0050/0051's play-chance tables (re-measured on 2016-2025) and their handling of ESPN tags as news. Builds the review of
Dec 2's bug fixes 1 (count once), F6 (partly priced) and F6b (no double count in totals). Money: none. News picks stay tracked, not sent
(decision 0054).

Kylor, Dec 2, after `docs/handoffs/2026-12-02-direction/POV.md`: "build it". Sources he chose: ESPN player news, other books' lines, X stays
free (he said "stay free on X": the Rotoworld relay already carries the same reporters 3-15 minutes late, and the NFL window is hours).

## What changed

- **Context, not tags.** ESPN's player-news blurb is logged every time it changes, even when the tag does not (`injury_comments`). Blurbs,
  reporter posts and practice reports are read for practice level and for context:
  - a concussion (sits 63% until practice says more);
  - a precaution ("fine", negative X-ray: no change until a practice report).
  A tag and its blurb that arrive together are one change.
- **Measured rates (research 37).** Starter Questionable: full 9% sits, limited 43%, did not practice 57%. Returning starter: full 53% plays,
  limited 38%, off the report 77%. On 2023-2025, which it never saw, this beats the flat rule by more than luck.
- **Counted once.** A starter's stale chance under the model's floor (2.5 points) was counted by nobody. A later fall from it is worth 0
  (Caleb Williams: +2 points for nothing). A partly priced engine entry turns the script's backup flag on. A total entry adds nothing when
  the script already counts the backup.
- **Stand-ins.** While an injured usual starter may come back, the stand-in's own status is not priced: if he sits, the likelier starter
  is the returning one (Mac Jones and Purdy, Dec 2: the engine had SF −1.6 for Jones being limited).
- **Cards say what the code does.** A priced entry under the model's floor now says it was too small for the model to count, not "the
  model counts the starter out".
- **Other books.** FanDuel, BetMGM, bet365, BetRivers, consensus and opener (Action Network, free) on every read (`book:<name>` in
  `line_snapshots`). A stale-Pinnacle check (3+ books agreeing, Pinnacle 1+ point off) is on each timing row.
- **Timing log.** Every fresh piece of QB news is logged once with Pinnacle, Wagerhouse and the other books at our read
  (`news_events`). `engine news-timing` shows whether Pinnacle moved before or after us.

## The gate back to money (Kylor's yes still needed)

30 tracked NFL news picks with average closing-line value after Wagerhouse's price of +2.4% win chance or better, with the luck range's low
end above 0. The timing log must show us first more often than behind.
