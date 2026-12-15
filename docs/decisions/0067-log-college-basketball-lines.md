# 0067: Log college basketball lines from today, in their own tables (data only)

Date: 2026-12-14, 9pm MT. Replaces: none. Asked for by the handoff Kylor started (`docs/handoffs/2026-12-14-college-basketball.md`,
"start logging now, no bet impact"; decision 0066 makes CBB the one new build). Research: `docs/research/42-college-basketball.md`.

What is built (`src/engine/odds/cbb_log.py`, config `cbb_log`):

- **Every scheduled read** also reads Wagerhouse's and Pinnacle's full-game men's college basketball lines (spread, total, moneyline,
  prices) into `cbb_lines`. Wagerhouse: the read-only `Get_LeagueLines2` with `BASKETBALL` / `NCAA`. Pinnacle: guest league 493, plus
  its maximum stake per market (the limit grows as a line firms up, so it shows how mature a number is).
- **A closing read** 8 to 25 minutes before each CBB tip time, any hour, from the 10-minute job: CBB only, not the full read. Tips
  cluster on the hour and half hour, so it is one read per tip time.
- **Yesterday's ESPN results** once a day after 7am MT into `cbb_results` (scores, neutral site, conference game), every game kept.
- **Matching is by rotation number,** not by name: the first live read matched 17 of 17 Pinnacle games to Wagerhouse exactly, where
  name matching against ESPN missed 8 of 24.

Calls added a day: about 3 per scheduled read (1 Wagerhouse, 2 Pinnacle), about 20 reads, so about 60; about 3-4 per closing read
(with a Wagerhouse sign-in) at roughly 8-15 tip times, so 30-60; 1 ESPN call. About 100-125 calls a day, all scheduled, never a poll.

What does not change: CBB is not in config `sports`, so no lane, pick, alert, stale check, research run, paper lane, scorecard line or
status row sees it, and the NFL, college football and NBA lanes are untouched (decision 0066's freeze). A CBB failure is one line in
the read's log, never a failed read and never a Telegram message. The charter's sport list is unchanged: this is data, not a lane.
Parity (drift guard 6): NFL, college football and the NBA already log both books on every read; nothing is added for them.
