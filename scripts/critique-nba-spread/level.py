"""Where does the 2026-27 level error come from? Walk-forward: model fitted on seasons before s, scored on s."""
import statistics as st
from engine.models import nba_script as ns
from engine.models.script import ridge, predict
rows = ns.build()
use = [r for r in rows if r["games"] >= 3 and ns.vector(r) is not None]
for s in (2025, 2026, 2027):
    tr = [r for r in use if r["season"] < s]; te = [r for r in use if r["season"] == s]
    m = ridge([ns.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
    own = [predict(m, ns.vector(r)) for r in te]
    d_imp = [o - r["implied"] for o, r in zip(own, te)]
    d_act = [o - r["points"] for o, r in zip(own, te)]
    print(s, "n", len(te), "own-implied %.2f" % st.mean(d_imp), "own-actual %.2f" % st.mean(d_act),
          "implied-actual %.2f" % st.mean([r["implied"] - r["points"] for r in te]),
          "train mean pts %.2f" % st.mean(r["points"] for r in tr), "test mean pts %.2f" % st.mean(r["points"] for r in te),
          "test mean implied %.2f" % st.mean(r["implied"] for r in te))
    # league means of features
    for k in ("o_poss", "o_ppp"):
        print("   ", k, "train %.3f test %.3f" % (st.mean(r[k] for r in tr), st.mean(r[k] for r in te)))
    print("    coef", [round(c, 2) for c in m[0]])
    # in-season: early vs late
    half = len(te) // 2
    print("    first half own-implied %.2f, second half %.2f" % (st.mean(d_imp[:half]), st.mean(d_imp[half:])))
