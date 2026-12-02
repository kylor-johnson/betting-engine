"""NFL props forward test, re-derived independently (critique Dec 2, 2026).

Usage: python -I forward.py <copy of engine.duckdb>

For each graded NFL prop (one row per player, stat, game; pushes dropped), at its FIRST read and its LAST read before kickoff:
- log loss of Pinnacle's no-vig chance, the model's chance, and blends w*model + (1-w)*Pinnacle on a fine grid (incl. negative w);
- the luck range of the best weight: bootstrap over games (props in one game share an outcome environment);
- calibration of the model and of Pinnacle by bucket; the model's lean;
- per stat, per side of the line (long / short lines), and touchdowns;
- the flat-unit record of the model's 5%+ disagreements at Pinnacle's price, with a luck range.
Variants declared before running: first read, last read; by stat; by model version. Nothing else.
"""
import math
import random
import sys
from collections import defaultdict

import duckdb

con = duckdb.connect(sys.argv[1], read_only=True)


def rows(order: str, version: str | None = None):
    v = "AND model_version = ?" if version else ""
    args = [version] if version else []
    return con.execute(f"""
        SELECT player_id, stat, start_utc, line, over_price, under_price, market_p_over, model_p_over, outcome, away, home, model_median, projection
        FROM (SELECT *, row_number() OVER (PARTITION BY player_id, stat, start_utc ORDER BY ts_utc {order}) rn
              FROM prop_evals WHERE coalesce(sport,'NFL')='NFL' AND outcome IS NOT NULL {v})
        WHERE rn = 1 AND outcome <> line""", args).fetchall()


def ll(p, y):
    p = min(max(p, 1e-6), 1 - 1e-6)
    return -math.log(p if y else 1 - p)


def best_w(rs, grid=None):
    grid = grid or [i / 100 for i in range(-50, 101)]
    best = None
    for w in grid:
        s = sum(ll(min(max(m + w * (q - m), 0.001), 0.999), o > l) for _, _, _, l, _, _, m, q, o, *_ in rs) / len(rs)
        if best is None or s < best[0]:
            best = (s, w)
    return best


def boot_w(rs, n=300, seed=7):
    by_game = defaultdict(list)
    for r in rs:
        by_game[(r[9], r[10], r[2])].append(r)
    games = list(by_game)
    rnd = random.Random(seed)
    ws = []
    grid = [i / 20 for i in range(-10, 21)]
    for _ in range(n):
        samp = [r for g in (rnd.choice(games) for _ in games) for r in by_game[g]]
        ws.append(best_w(samp, grid)[1])
    ws.sort()
    return ws[int(0.05 * n)], ws[int(0.95 * n)], len(games)


def summary(rs, label):
    n = len(rs)
    if n < 20:
        print(f"{label}: n={n} (too few)")
        return
    lp = sum(ll(m, o > l) for _, _, _, l, _, _, m, q, o, *_ in rs) / n
    lm = sum(ll(q, o > l) for _, _, _, l, _, _, m, q, o, *_ in rs) / n
    bw = best_w(rs)
    hit = sum(o > l for _, _, _, l, _, _, m, q, o, *_ in rs) / n
    mean_m = sum(r[6] for r in rs) / n
    mean_q = sum(r[7] for r in rs) / n
    print(f"{label}: n={n} overs hit {hit:.3f}; mean Pinnacle {mean_m:.3f}, mean model {mean_q:.3f}; "
          f"logloss Pinnacle {lp:.4f} model {lm:.4f}; best w {bw[1]:+.2f} (logloss {bw[0]:.4f}, gain {lp - bw[0]:.5f})")
    return lp, lm, bw


def calib(rs, idx, label):
    b = defaultdict(lambda: [0, 0.0, 0])
    for r in rs:
        p = r[idx]
        k = min(9, int(p * 10))
        b[k][0] += 1
        b[k][1] += p
        b[k][2] += r[8] > r[3]
    print(f"  calibration {label}: " + "  ".join(f"{v[1] / v[0]:.2f}->{v[2] / v[0]:.2f} (n={v[0]})" for k, v in sorted(b.items()) if v[0] >= 15))


def flat(rs, edge=0.05):
    w = l = 0
    u = 0.0
    side = {"over": [0, 0, 0.0], "under": [0, 0, 0.0]}
    for _, _, _, line, po, pu, m, q, o, *_ in rs:
        for s, p, price in (("over", q, po), ("under", 1 - q, pu)):
            need = 100 / (100 + price) if price > 0 else -price / (-price + 100)
            if p - need >= edge:
                won = (o > line) if s == "over" else (o < line)
                pay = (price / 100 if price > 0 else 100 / -price) if won else -1
                w += won; l += not won; u += pay
                side[s][0] += won; side[s][1] += not won; side[s][2] += pay
    n = w + l
    sd = math.sqrt(n) * 0.95 if n else 0
    print(f"  model 5%+ disagreements at Pinnacle price: {w}-{l}, {u:+.1f} units (luck range about ±{sd:.1f}); "
          + "; ".join(f"{k} {a}-{b} {c:+.1f}u" for k, (a, b, c) in side.items()))


for order, name in (("ASC", "FIRST read"), ("DESC", "LAST read before kickoff")):
    print(f"\n===== {name} =====")
    for ver in (None, "pad49988a"):
        rs = rows(order, ver)
        tag = ver or "all versions"
        res = summary(rs, f"ALL ({tag})")
        if ver is None:
            continue
        lo, hi, g = boot_w(rs)
        print(f"  best-w 90% luck range (bootstrap over {g} games): {lo:+.2f} to {hi:+.2f}")
        calib(rs, 7, "model")
        calib(rs, 6, "Pinnacle")
        flat(rs)
        by = defaultdict(list)
        for r in rs:
            by[r[1]].append(r)
        for st, sub in sorted(by.items(), key=lambda x: -len(x[1])):
            summary(sub, f"  {st}")
        # long / short lines: Pinnacle chance of over below 0.35 or above 0.65
        summary([r for r in rs if r[6] < 0.35], "  Pinnacle over < 35% (long overs)")
        summary([r for r in rs if r[6] > 0.65], "  Pinnacle over > 65% (long unders)")
        summary([r for r in rs if 0.35 <= r[6] <= 0.65], "  Pinnacle 35-65%")
        gap = [r for r in rs if abs(r[7] - r[6]) >= 0.15]
        summary(gap, "  gap >= 15 points (CHECK zone)")
        if gap:
            hit_model_side = sum(((r[8] > r[3]) == (r[7] > r[6])) for r in gap)
            print(f"    in the CHECK zone the model's side hit {hit_model_side}/{len(gap)}")
