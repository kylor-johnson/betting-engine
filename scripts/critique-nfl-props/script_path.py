"""Playbook path (props model + game script) against Pinnacle, from playbook_candidates. own_value = model chance over after the script,
market_value = Pinnacle no-vig chance over; first_* = at first sight, last_* = at last sight. One row per player, stat, line, game."""
import math, sys, duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
rs = con.execute("""
  SELECT split_part(cand_key,'|',3) pid, split_part(cand_key,'|',4) stat, line, any_value(own_value), any_value(market_value),
         any_value(last_own_value), any_value(last_market_value), any_value(outcome), event_id, min(first_seen_utc)
  FROM playbook_candidates WHERE sport='NFL' AND market='prop' AND outcome IS NOT NULL
  GROUP BY pid, stat, line, event_id""").fetchall()
def ll(p, y):
    p = min(max(p, 1e-6), 1 - 1e-6); return -math.log(p if y else 1 - p)
for lab, qi, mi in (("first sight", 3, 4), ("last sight", 5, 6)):
    sub = [r for r in rs if r[qi] is not None and r[mi] is not None]
    n = len(sub)
    lp = sum(ll(r[mi], r[7] > 0.5) for r in sub) / n
    lm = sum(ll(r[qi], r[7] > 0.5) for r in sub) / n
    best = min((sum(ll(min(max(r[mi] + w * (r[qi] - r[mi]), .001), .999), r[7] > .5) for r in sub) / n, w) for w in [i / 100 for i in range(-50, 101)])
    l15 = sum(ll(r[mi] + 0.15 * (r[qi] - r[mi]), r[7] > .5) for r in sub) / n
    print(f"{lab}: n={n} games={len({r[8] for r in sub})}; logloss Pinnacle {lp:.4f}, model+script {lm:.4f}, blend 0.15 {l15:.4f}, best w {best[1]:+.2f} ({best[0]:.4f})")
