"""Research 31: a fairer version of research 30's "did the market move toward our number" test (read-only, on a COPY of the database).

Research 30 read `last_market_value` from playbook_candidates. That column is only updated on reads where the candidate is still its
game's winning candidate (log_candidates is called with grade_all's output), so a candidate whose edge shrinks because the market moved
toward us usually stops being updated before the close: the test is biased against "toward us". Its market number also switches between
Pinnacle's fair line and Wagerhouse's line when Pinnacle is missing.

Here: for every (game, market) the engine ever priced for sides and totals, our own number at first sight (own_value) against
Pinnacle's raw line at the last snapshot at or before that first sight, and Pinnacle's last line before kickoff (line_snapshots, one
source throughout). Move toward ours = sign(ours - Pinnacle first) * (Pinnacle close - Pinnacle first), in points.
Reported for all candidates and for A/B ones, per sport and market, with 2 standard errors. One variant only (no search).
Usage: uv run python scripts/research31/move_toward_us_v2.py <copy.duckdb>"""
import math
import sys
import duckdb

con = duckdb.connect(sys.argv[1], read_only=True)
rows = con.execute("""
WITH c AS (
  SELECT sport, event_id, market, arg_min(own_value, first_seen_utc) own, min(first_seen_utc) t0, max(kickoff_utc) kick,
         bool_or(grade IN ('A','B')) ab
  FROM playbook_candidates WHERE market IN ('side','total') AND kickoff_utc < now() AND own_value IS NOT NULL GROUP BY 1,2,3)
SELECT c.sport, c.market, c.ab, c.own,
  (SELECT CASE WHEN c.market='side' THEN -home_spread ELSE total END FROM line_snapshots s WHERE s.source='pinnacle' AND s.event_id=c.event_id
     AND s.ts_utc <= c.t0 AND (CASE WHEN c.market='side' THEN home_spread ELSE total END) IS NOT NULL ORDER BY ts_utc DESC LIMIT 1) p0,
  (SELECT CASE WHEN c.market='side' THEN -home_spread ELSE total END FROM line_snapshots s WHERE s.source='pinnacle' AND s.event_id=c.event_id
     AND s.ts_utc <= c.kick AND (CASE WHEN c.market='side' THEN home_spread ELSE total END) IS NOT NULL ORDER BY ts_utc DESC LIMIT 1) p1,
  epoch(c.kick - c.t0)/3600 hrs
FROM c""").fetchall()


def show(label, xs):
    if not xs:
        return
    mv = [x for x in xs if abs(x) > 1e-9]
    m = sum(xs) / len(xs)
    se = 2 * math.sqrt(sum((x - m) ** 2 for x in xs) / max(1, len(xs) - 1) / len(xs)) if len(xs) > 1 else float("nan")
    tw = sum(x > 0 for x in mv)
    share = f"{tw / len(mv):.0%}" if mv else "n/a"
    print(f"| {label} | {len(xs)} | {len(mv)} | {tw} | {len(mv) - tw} | {share} | {m:+.2f} | ±{se:.2f} |")


groups = {}
skipped = 0
for sp, mk, ab, own, p0, p1, hrs in rows:
    if p0 is None or p1 is None or own == p0:
        skipped += 1
        continue
    x = math.copysign(1, own - p0) * (p1 - p0)
    for key in ((sp, mk, "all"), (sp, "all", "all"), ("All", "all", "all")) + (((sp, mk, "A/B"), ("All", "all", "A/B")) if ab else ()):
        groups.setdefault(key, []).append(x)
print("| Group | Games-markets | Moved | Toward ours | Away | Share toward (of moved) | Avg move toward ours (pts) | ±2se |")
print("|---|---|---|---|---|---|---|---|")
for k in sorted(groups):
    show(" ".join(k), groups[k])
print(f"\nskipped (no Pinnacle line at first sight or at the close, or ours equal to Pinnacle): {skipped}")
