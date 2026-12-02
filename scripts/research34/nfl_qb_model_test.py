"""Does the per-quarterback value help the script model's own number? Swap the yes/no backup flag for points; judge on 2023-2026."""
import sys, json
from statistics import mean
sys.path.insert(0, "src"); sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from engine.models import script
import nfl_qb_research as R

rows_q, tagged, names, qs = R.build()
A, B = 1.9, 0.445                       # fitted on 2016-2022 only (research script)
V = {}
for r, i in tagged:
    for side in ("home", "away"):
        x = i[side]
        if x["out"]:
            V[(r["game_id"], x["team"])] = A + B * x["V"]
rows = script.build_features()
flat = 3.2
for r in rows:
    r["qb_pts"] = V.get((r["game_id"], r["team"]), flat if r["backup_qb"] else 0.0)
base = script.FEATURES
new = tuple("qb_pts" if f == "backup_qb" else f for f in base)
out = {}
for name, feats in (("yes/no flag (now)", base), ("points per quarterback", new)):
    res = script.walk_forward(rows, first_test=2023, last_test=2026, features=feats)
    g = res["game"]
    chg = {r["game_id"] for r in rows if r["backup_qb"] or r["qb_pts"]}
    def err(xs, k): return round(mean((x[k] - x["actual_margin"]) ** 2 for x in xs), 2)
    def gap(xs): return round(mean(abs(x["own_margin"] - x["mkt_margin"]) for x in xs), 2)
    gc = [x for x in g if x["game_id"] in chg]
    out[name] = {"games": len(g), "side_sq_err_own": err(g, "own_margin"), "side_sq_err_market": err(g, "mkt_margin"),
                 "side_sq_err_blend": err(g, "blend_margin"), "own_vs_market_gap": gap(g),
                 "qb_change_games": len(gc), "qbchg_sq_err_own": err(gc, "own_margin"), "qbchg_sq_err_market": err(gc, "mkt_margin"),
                 "qbchg_gap_own_vs_market": gap(gc), "share_gap_over_3": round(mean(abs(x["own_margin"] - x["mkt_margin"]) > 3 for x in g), 3),
                 "weights": res["seasons"]}
print(json.dumps(out, indent=1))
