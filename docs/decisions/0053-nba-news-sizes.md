# 0053: NBA news sizes measured; the NBA entry limit is 6 points (2026-12-02)

Replaces: the NBA agent guide's unmeasured sizes ("a star 3 to 4, a starter 1 to 2") and the 4-point NBA limit of decision 0036.

Kylor, Dec 2, on research 35's two no-money options: "yes to both". This note is the first (the sizes). The second, a "who's out" input
tested in the tracked NBA game model, is its own test and comes back for a yes before anything changes.

## What changes

- `ops/agent_prompt_nba.md`: a regular out is about 1.5 points on the spread (research 35: 1.4 on single absences, flat 1.6 fitted
  2023-25, per-player sizing no better on unseen seasons); a true star 4 to 6 only with a written reason; on the total a star out is
  about −1.5 to −2 and a role player about +1 (per-player beats flat on totals, 0.28 ± 0.05 points).
- `MAX_NEWS_POINTS["NBA"]` 4 → 6, so a written star entry can count.
- Nothing about money: NBA spreads, totals, team totals and props are tracked, not sent, and there are no NBA news picks. NBA entries move
  the tracked numbers only.

## Why no NBA news path

Pinnacle moved 0.68 of its 0.82-point move by the first read after our reporter post (median 10 minutes, 36 cases), and in 36% of cases
moved half a point before the post reached us. A rule that counts news only until Pinnacle reacts would almost never fire.
