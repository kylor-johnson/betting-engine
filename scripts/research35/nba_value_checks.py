"""Research 35 check: does a different player-value measure fix the spread result? Two simpler measures, reported as checks (three measures
tried in all, so one looking better by luck is possible): minutes only (mpg - 20) and points + rebounds + assists per minute x minutes."""
import io, contextlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import nba_player_value as R

base = R.impact
variants = {
    "declared (efficiency-adjusted production)": base,
    "points + rebounds + assists": lambda p: p.get("pts", 0) + p.get("reb", 0) + p.get("ast", 0),
}
out = {}
for name, f in variants.items():
    R.impact = f
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        R.main()
    d = json.loads(buf.getvalue())
    out[name] = {"spread": {k: d["spread"][k] for k in ("test_mae_flat", "test_mae_per_player", "gain", "gain_se")},
                 "total": {k: d["total"][k] for k in ("test_mae_flat", "test_mae_per_player", "gain", "gain_se")},
                 "single_by_value_quarter": d["single_absence"]["by_value_quarter"]}
R.impact = base
# minutes only: replace V by mpg - 20 after the build
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    games, _, _ = R.main()
from statistics import mean
for x in games:
    x["vh"] = sum(m - 20 for _, _, m in x["outs"][:x["kh"]])
    x["va"] = sum(m - 20 for _, _, m in x["outs"][x["kh"]:])
tr = [x for x in games if x["season"] in R.TRAIN]; te = [x for x in games if x["season"] in R.TEST]
flat = R.lstsq([[-(x["kh"] - x["ka"])] for x in tr], [x["resid_m"] for x in tr])
per = R.lstsq([[-(x["kh"] - x["ka"]), -(x["vh"] - x["va"])] for x in tr], [x["resid_m"] for x in tr])
d = [abs(x["resid_m"] + flat[0] * (x["kh"] - x["ka"])) - abs(x["resid_m"] + per[0] * (x["kh"] - x["ka"]) + per[1] * (x["vh"] - x["va"])) for x in te]
out["minutes only"] = {"spread": {"gain": round(mean(d), 3), "gain_se": round(R.se(d), 3), "b_per_minute": round(per[1], 3)}}
print(json.dumps(out, indent=1))
