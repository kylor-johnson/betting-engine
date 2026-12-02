"""Critique nba-props, part 2: the numbers the lane actually blends, the closing-line control, and the tracked lists.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-nba-props/lane_numbers.py <copy of engine.duckdb>

Declared before running:
  A  playbook_candidates own_value (re-centred + game-script-scaled chance) vs Pinnacle: best weight, log loss, first read per prop.
  B  closing-line control for retest V6: regress Pinnacle's first->last move on (model - Pinnacle) AND on (dumb - Pinnacle), where dumb
     is a constant 0.49 (the average over rate). If the model's slope survives with the dumb term in, it is information; if the dumb term
     takes it, it is Pinnacle's first price settling back.
  C  prop_paper_picks (the 959 of decision 0052) re-graded at their frozen price.
  D  how often a prop could be B at weight 0.25 without a CHECK clear (structural).
  E  news_prop_picks: every row.
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict

import duckdb

con = duckdb.connect(sys.argv[1], read_only=True)


def ll(p, y):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))


def dec(a):
    return 1 + a / 100 if a > 0 else 1 + 100 / abs(a)


print("=== A: what the lane blends (playbook_candidates, both sides, one row per player/stat/game: the first seen) ===")
# own_value and market_value are the chance of the OVER on both side rows; only one side per player/stat is stored (grade_props), so
# taking one side alone would select on the model's lean. Dedupe to the first row per player/stat/event.
rows = con.execute("""SELECT cand_key, first_seen_utc, own_value, market_value, outcome, line, game FROM (
                        SELECT *, row_number() OVER (PARTITION BY split_part(cand_key,'|',3), split_part(cand_key,'|',4), event_id ORDER BY first_seen_utc) rn
                        FROM playbook_candidates WHERE sport='NBA' AND market='prop' AND outcome IS NOT NULL AND own_value IS NOT NULL
                          AND outcome <> line) WHERE rn = 1""").fetchall()
R = [dict(k=k, ts=t, mod=o, mkt=m, y=int(y), line=l, game=g) for k, t, o, m, y, l, g in rows]
n = len(R)
lp = sum(ll(r["mkt"], r["y"]) for r in R) / n
lm = sum(ll(r["mod"], r["y"]) for r in R) / n
bw = min((sum(ll(r["mkt"] + w / 100 * (r["mod"] - r["mkt"]), r["y"]) for r in R) / n, w / 100) for w in range(101))
l25 = sum(ll(r["mkt"] + 0.25 * (r["mod"] - r["mkt"]), r["y"]) for r in R) / n
print(f"   n={n} Pinnacle {lp:.4f} lane chance {lm:.4f} at 0.25 {l25:.4f} best w {bw[1]:.2f} ({bw[0]:.4f}); mean lane {sum(r['mod'] for r in R)/n:.3f} "
      f"pin {sum(r['mkt'] for r in R)/n:.3f} hit {sum(r['y'] for r in R)/n:.3f}")
# outcome on candidate rows is 1.0 = went over, 0.0 = under, pushes left NULL (playbook.py grade_candidates)

print("\n=== B: closing-line control (prop_evals, same line, first -> last read before tip) ===")
pr = con.execute("""
WITH r AS (SELECT *, row_number() OVER (PARTITION BY player_id, stat, start_utc, line ORDER BY ts_utc) rf,
                     row_number() OVER (PARTITION BY player_id, stat, start_utc, line ORDER BY ts_utc DESC) rl
           FROM prop_evals WHERE sport='NBA' AND market_p_over IS NOT NULL AND model_p_over IS NOT NULL
             AND ts_utc < CAST(replace(start_utc,'Z','') AS TIMESTAMP))
SELECT f.model_p_over, f.market_p_over, l.market_p_over, f.stat, f.news LIKE '%out:%', f.home
FROM r f JOIN r l ON f.player_id=l.player_id AND f.stat=l.stat AND f.start_utc=l.start_utc AND f.line=l.line AND l.rl=1
WHERE f.rf=1 AND l.ts_utc > f.ts_utc""").fetchall()


def ols(X, y):
    k = len(X[0])
    A = [[sum(x[i] * x[j] for x in X) for j in range(k)] for i in range(k)]
    b = [sum(x[i] * yy for x, yy in zip(X, y)) for i in range(k)]
    # solve A beta = b (Gauss)
    M = [A[i] + [b[i]] for i in range(k)]
    for i in range(k):
        p = max(range(i, k), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(k):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    beta = [M[i][k] / M[i][i] for i in range(k)]
    res = [yy - sum(bb * xx for bb, xx in zip(beta, x)) for x, yy in zip(X, y)]
    s2 = sum(e * e for e in res) / (len(y) - k)
    # inverse diag via re-solve
    inv = []
    for j in range(k):
        e = [1.0 if i == j else 0.0 for i in range(k)]
        M = [A[i][:] + [e[i]] for i in range(k)]
        for i in range(k):
            p = max(range(i, k), key=lambda r: abs(M[r][i]))
            M[i], M[p] = M[p], M[i]
            for r in range(k):
                if r != i:
                    f = M[r][i] / M[i][i]
                    M[r] = [a - f * c for a, c in zip(M[r], M[i])]
        inv.append(M[j][k] / M[j][j])
    return beta, [math.sqrt(s2 * v) for v in inv]


for label, sub in (("all", pr), ("teammate-out note", [r for r in pr if r[4]]), ("no note", [r for r in pr if not r[4]])):
    y = [c - p for m, p, c, *_ in sub]
    X1 = [[1.0, m - p] for m, p, c, *_ in sub]
    X2 = [[1.0, m - p, 0.49 - p] for m, p, c, *_ in sub]
    X3 = [[1.0, 0.49 - p] for m, p, c, *_ in sub]
    b1, s1 = ols(X1, y)
    b2, s2 = ols(X2, y)
    b3, s3 = ols(X3, y)
    print(f"   {label:18s} n={len(sub)}: model-only slope {b1[1]:+.3f}±{s1[1]:.3f} | constant-only slope {b3[1]:+.3f}±{s3[1]:.3f} | "
          f"both: model {b2[1]:+.3f}±{s2[1]:.3f}, constant {b2[2]:+.3f}±{s2[2]:.3f}")

print("\n=== C: prop_paper_picks (5%+ disagreements, frozen at first sight) ===")
pp = con.execute("""SELECT p.side, p.price, p.line, p.gap, p.model_version, p.stat,
                      (SELECT outcome FROM prop_evals e WHERE e.player_id=p.player_id AND e.stat=p.stat AND e.start_utc=p.start_utc
                       AND e.outcome IS NOT NULL LIMIT 1) out
                    FROM prop_paper_picks p WHERE sport='NBA'""").fetchall()
agg = defaultdict(lambda: [0, 0, 0.0, 0.0])
for side, price, line, gap, ver, stat, out in pp:
    if out is None or out == line:
        continue
    won = (out > line) if side == "Over" else (out < line)
    u = (dec(price) - 1) if won else -1.0
    for k in ("all", f"side {side}", f"version {ver}", f"stat {stat}", "gap 10%+" if gap >= 0.10 else "gap 5-10%"):
        a = agg[k]
        a[0] += won; a[1] += not won; a[2] += u; a[3] += gap
for k, (w, l, u, g) in sorted(agg.items()):
    nn = w + l
    print(f"   {k:20s} {w}-{l} ({100*w/nn:.1f}%) {u:+.1f} units ({100*u/nn:+.1f}% a bet, luck ±{100/nn**0.5:.1f}%), claimed edge {100*g/nn:.1f}%")

print("\n=== D: could a prop be B at weight 0.25 without a CHECK clear? ===")
d = con.execute("""SELECT count(*), count(*) FILTER (edge >= 0.04), count(*) FILTER (edge >= 0.04 AND abs(own_value-market_value) < 0.15),
                          count(*) FILTER (abs(own_value-market_value) >= 0.15), min(first_seen_utc)
                   FROM playbook_candidates WHERE sport='NBA' AND market='prop' AND first_seen_utc >= '2026-11-25'""").fetchone()
print(f"   since Nov 25: {d[0]} candidate rows; edge 4%+: {d[1]}; edge 4%+ and gap under the 15-point CHECK line: {d[2]}; gap 15+: {d[3]}")
print("   B grades by day:", con.execute("""SELECT cast(first_seen_utc AS DATE) d, count(*) FILTER (grade='B'), count(*) FROM playbook_candidates
                                           WHERE sport='NBA' AND market='prop' GROUP BY 1 ORDER BY 1""").fetchall())

print("\n=== E: news_prop_picks ===")
for r in con.execute("""SELECT first_seen_utc, player, stat, side, line, price, round(pin_p_side,3), round(pin_p_side_before,3), round(model_p_side,3),
                        round(edge,3), minutes_after_news, news, result, round(clv,3) FROM news_prop_picks ORDER BY 1""").fetchall():
    print("  ", r)
s = con.execute("""SELECT count(*), count(result), count(*) FILTER (result='W'), avg(clv), count(clv), avg(pin_p_side - pin_p_side_before),
                   count(pin_p_side_before) FROM news_prop_picks""").fetchone()
print(f"   n={s[0]} graded {s[1]} won {s[2]} avg CLV {s[3]} on {s[4]}; Pinnacle moved toward us before we logged: {s[5]} on {s[6]}")
