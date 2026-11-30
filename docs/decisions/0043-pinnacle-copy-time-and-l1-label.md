# 0043: Save Pinnacle's copy time; label the Wagerhouse-trailing paper picks fresh or standing (2026-11-30)

Replaces: none.

Kylor, Nov 30, on research 27's questions: "i need them in plain english or just assumed that if it's publicly available, to use that info".
These two change no pick, stake, grade, kill rule or Telegram message, so they were built without a separate yes.

1. Pinnacle's free feed is a Cloudflare copy remade about every 15 minutes (research 27). Each read now saves when that copy was made
   (`pinnacle_copies`; `sources.pinnacle` reads the `Last-Modified` header), and `engine wh-edge` adds the copy's age to the minutes
   Wagerhouse stayed behind Pinnacle. Before Nov 30 there is no copy time, and those moves are counted as before.
2. Every L1 paper pick ("Wagerhouse trailing Pinnacle") is labelled `fresh` (our reads saw Pinnacle move to its current number within 90
   minutes before the pick) or `standing`, and `PAPER-LANES.md` grades the two groups separately under each sport. Older picks were
   labelled from the reads before each one (no look-ahead). The lane's kill rule still judges L1 as a whole.

Tests: `tests/test_research27.py`.
