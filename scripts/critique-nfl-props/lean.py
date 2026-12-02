"""Is the model's information more than a lean to unders? Fit p = sigmoid(logit(Pinnacle) + c + w*(logit(model) - logit(Pinnacle))) on the
current-version graded props (first and last read), grid over c and w; bootstrap over games for w. Declared variants: c fixed at 0, c free."""
import math, random, sys
from collections import defaultdict
import duckdb
con = duckdb.connect(sys.argv[1], read_only=True)
lg = lambda p: math.log(p / (1 - p))
sg = lambda x: 1 / (1 + math.exp(-x))
def rows(order):
    return con.execute(f"""SELECT market_p_over, model_p_over, outcome > line, away||home||start_utc, stat FROM (
      SELECT *, row_number() OVER (PARTITION BY player_id, stat, start_utc ORDER BY ts_utc {order}) rn FROM prop_evals
      WHERE coalesce(sport,'NFL')='NFL' AND outcome IS NOT NULL AND model_version='pad49988a') WHERE rn=1 AND outcome <> line""").fetchall()
def fit(rs, cs, ws):
    best = None
    for c in cs:
        for w in ws:
            s = 0.0
            for m, q, y, *_ in rs:
                m, q = min(max(m, .01), .99), min(max(q, .01), .99)
                p = sg(lg(m) + c + w * (lg(q) - lg(m)))
                s -= math.log(p if y else 1 - p)
            if best is None or s < best[0]:
                best = (s, c, w)
    return (best[0] / len(rs), best[1], best[2])
for order in ("ASC", "DESC"):
    rs = rows(order)
    base = fit(rs, [0.0], [0.0])
    c_only = fit(rs, [i / 50 for i in range(-10, 11)], [0.0])
    both = fit(rs, [i / 50 for i in range(-10, 11)], [i / 20 for i in range(-6, 13)])
    g = defaultdict(list)
    for r in rs: g[r[3]].append(r)
    keys, rnd, ws = list(g), random.Random(3), []
    for _ in range(200):
        samp = [r for k in (rnd.choice(keys) for _ in keys) for r in g[k]]
        ws.append(fit(samp, [both[1]], [i / 10 for i in range(-5, 11)])[2])
    ws.sort()
    print(f"{order}: n={len(rs)} Pinnacle alone {base[0]:.4f}; + under-lean c={c_only[1]:+.2f} -> {c_only[0]:.4f}; "
          f"+ model w={both[2]:+.2f} (c={both[1]:+.2f}) -> {both[0]:.4f}; w 90% range {ws[10]:+.1f} to {ws[189]:+.1f}")
