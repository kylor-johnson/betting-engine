"""CLV test with more power than win-loss: does the held-out own total's gap to the ESPN BET OPENER predict the move to the close?
Declared before running: one variant, the live blend 0.35, bet the opener in our direction when |our - open| >= 1 / 1.5 / 2."""
import math, pickle, sys
from engine.models import openers
S = sys.argv[1]
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
own = {}
for g in res["game"]:
    s, w, a, h = g["game_id"].split("_")
    own[(int(s), int(w), h, a)] = g["own_total"]
gs = [g for g in openers.nfl_games(2023) if g.season >= 2023 and g.open_total is not None and g.close_total is not None]
rows = []
for g in gs:
    o = own.get((g.season, g.week, g.home, g.away))
    if o is not None:
        rows.append((g.season, o, g.open_total, g.close_total, g.points))
print("games with opener, close and held-out own total:", len(rows), "seasons", sorted({r[0] for r in rows}))
xs = [o - op for _, o, op, c, p in rows]; ys = [c - op for _, o, op, c, p in rows]
n = len(xs); mx, my = sum(xs)/n, sum(ys)/n; sxx = sum((x-mx)**2 for x in xs)
b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sxx; se = math.sqrt(sum((y-my-b*(x-mx))**2 for x, y in zip(xs, ys))/(n-2)/sxx)
print(f"slope of (close - open) on (own - open): {b:+.3f} ± {se:.3f}; mean move open->close {my:+.2f}; mean own-open {mx:+.2f}")
for thr in (1.0, 1.5, 2.0):
    clv, w, l, ov, un = [], 0, 0, 0, 0
    for _, o, op, c, p in rows:
        d = 0.35 * (o - op)
        if abs(d) < thr: continue
        sgn = 1 if d > 0 else -1
        ov += sgn > 0; un += sgn < 0
        clv.append(sgn * (c - op))
        if p != op:
            w += (p > op) == (sgn > 0); l += (p > op) != (sgn > 0)
    if clv:
        m = sum(clv)/len(clv); sd = math.sqrt(sum((x-m)**2 for x in clv)/max(1, len(clv)-1))
        print(f"|0.35(own-open)| >= {thr}: {len(clv)} bets (over {ov}, under {un}); CLV vs close {m:+.2f} ± {1.96*sd/math.sqrt(len(clv)):.2f} points; "
              f"record at the opener {w}-{l} ({w/max(1,w+l):.1%})")
# results: (actual - open) and (actual - close) on (own - open) / (own - close), same games
for name, f in (("(actual - open) on (own - open)", lambda r: (r[1] - r[2], r[4] - r[2])), ("(actual - close) on (own - close)", lambda r: (r[1] - r[3], r[4] - r[3]))):
    pts = [f(r) for r in rows]; xs, ys = zip(*pts); n = len(xs); mx, my = sum(xs)/n, sum(ys)/n; sxx = sum((x-mx)**2 for x in xs)
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sxx; se = math.sqrt(sum((y-my-b*(x-mx))**2 for x, y in zip(xs, ys))/(n-2)/sxx)
    print(f"{name}: {b:+.3f} ± {se:.3f}")
