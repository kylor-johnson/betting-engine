# 0065: Log Wagerhouse's straight NFL player props on every read

Date: 2026-12-14. Kylor asked how to get an edge like Warren Sharp's on NFL props, which the engine never shows him. Research 41.

Wagerhouse serves its straight NFL player props (sub-type `NFLPLRPROPS`: line and both prices, including longest reception and longest
completion) through `Lines/Get_LeagueLines2`, the read-only operation the engine already uses. The Bet Builder is still not readable.
Until now the engine never logged them, so it could not say when Wagerhouse is slow after news, the edge research 41 found in Sharp's picks.

What changes:
- The hourly read logs every Wagerhouse NFL prop into `derivative_snapshots` (source Wagerhouse, market prop, description
  "<player> Total <stat>", like Pinnacle's rows). One more read-only call per read; a failure is a `problem` line, never silent.
- Logged only: nothing here drives a pick, a stake or a lane. A props lane on Wagerhouse lines would need its own decision after the
  data shows Wagerhouse staying off Pinnacle's number long enough to bet, beyond its price (research 41, next steps).
