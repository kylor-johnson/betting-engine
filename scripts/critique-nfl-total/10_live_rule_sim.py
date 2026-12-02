"""The live game-total rule on held-out seasons: our = close + 0.35 (own - close), bet at the close at -110 when edge >= 3%,
CHECK when |own - close| > 4. Declared before running: one variant (the live rule), split by CHECK, side and era."""
import math, pickle, sys
from collections import defaultdict
from engine import config
from engine.stale import landings
from engine.picks.playbook import edge_of
S = sys.argv[1]
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
_, lt = landings("NFL", config.load_config())
W, MIN_EDGE, CHECK = 0.35, 0.03, 4.0
out = defaultdict(lambda: [0, 0, 0])
for g in res["game"]:
    our = g["total"] + W * (g["own_total"] - g["total"])
    for side in ("over", "under"):
        e, p = edge_of(lt, our, g["total"], side, -110)
        if e < MIN_EDGE:
            continue
        chk = abs(g["own_total"] - g["total"]) > CHECK
        a = g["actual_total"]
        r = 2 if a == g["total"] else (0 if (a > g["total"]) == (side == "over") else 1)
        era = "2019-22" if g["season"] <= 2022 else "2023-26"
        for k in (("all",), (era,), (era, "check" if chk else "no-check"), (era, side), ("all", "check" if chk else "no-check")):
            out[k][r] += 1
def fmt(v):
    w, l, p = v; n = w + l
    return f"{w}-{l}-{p} ({w/n:.1%}, luck ±{1.96*math.sqrt(.25/n):.1%}, {w*100/110-l:+.1f} units at 1u, {(w*100/110-l)/2:+.1f} at B size)" if n else "none"
for k in sorted(out):
    print(" / ".join(k), fmt(out[k]))
