"""Pooled scores over test seasons 2025-2027 for every variant, the mean signal (is the spread level-biased?), and ATS at the OPENER
(variant H, added AFTER seeing that the script predicts the open->close move: post hoc, counted as a variant)."""
import math
import sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "scripts/critique-nba-spread")
import variants as V
from engine.models.script import predict

rows = V.build_rows()
by = defaultdict(list)
for r in rows:
    by[r["season"]].append(r)
for s in sorted(by):
    if s == 2024:
        continue
    tr = [r for r in rows if r["season"] < s]
    mE = V.fit_resid(tr, V.E_FEATS); mF = V.fit_resid(tr, ("known_out_h", "known_out_a"))
    for r in by[s]:
        r["E"] = r["mkt"] + predict(mE, [r[f] for f in V.E_FEATS])
        r["F"] = r["mkt"] + predict(mF, [r["known_out_h"], r["known_out_a"]])
test = [r for r in rows if r["season"] >= 2025]
print("pooled 2025-2027")
for k in ("A", "C", "D", "E", "F"):
    V.score(k, test, k)
    sig = [r[k] - r["mkt"] for r in test if r.get(k) is not None]
    print(f"   mean signal (home margin, ours - close) {np.mean(sig):+.2f}")
print("\nH: bet at the ESPN opener where |model - opener| >= thr, graded on the result (-110)")
for k in ("A", "C", "D"):
    for s in (2025, 2026, 2027, "all"):
        rs = [r for r in test if r.get(k) is not None and r.get("open_mkt") is not None and (s == "all" or r["season"] == s)]
        line = f"  {k} {s}:"
        for thr in (1, 2, 3):
            w = l = 0
            for r in rs:
                sg = r[k] - r["open_mkt"]; y = r["actual"] - r["open_mkt"]
                if abs(sg) < thr or y == 0:
                    continue
                w += sg * y > 0; l += sg * y < 0
            n = w + l
            line += f" {thr}+: {w}-{l} {w/n:.1%} ±{1.96*math.sqrt(.25/n):.1%} {w*100/110-l:+.1f}u |" if n else ""
        print(line)
# how far does the close move from the opener, and how often by 1+?
mv = [abs(r["mkt"] - r["open_mkt"]) for r in test if r.get("open_mkt") is not None]
print(f"\nopen->close |move|: mean {np.mean(mv):.2f}, share 1+ {np.mean([m >= 1 for m in mv]):.1%}")
