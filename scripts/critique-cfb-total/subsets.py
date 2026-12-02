"""Model weight over the close in two subsets the live picks touch: postseason games and games with an FCS (or newly FBS) team.
Walk-forward like walk.py (model fit on earlier seasons only), 2022-2026. Read-only."""
import json, math
from collections import defaultdict
from engine import config
from engine.models import college_script as cs
from engine.models.script import predict, ridge
CACHE = config.DATA / "raw" / "cfbd"
meta, cls = {}, defaultdict(dict)
for p in sorted(CACHE.glob("cfbd_lines_*.json")):
    for g in json.loads(p.read_text()):
        meta[str(g["id"])] = g
        cls[g["season"]][g["homeTeam"]] = g.get("homeClassification"); cls[g["season"]][g["awayTeam"]] = g.get("awayClassification")
print("North Dakota St:", {s: cls[s].get("North Dakota St") for s in sorted(cls)}, " Sacramento St:", {s: cls[s].get("Sacramento St") for s in sorted(cls)})
rows = cs.build(); use = cs._usable(rows)
games = []
for s in (2022, 2023, 2024, 2025, 2026):
    model = ridge([cs.vector(r) for r in use if r["season"] < s], [r["points"] for r in use if r["season"] < s], 50.0)
    by = defaultdict(dict)
    for r in use:
        if r["season"] == s:
            by[r["event_id"]]["h" if r["_is_home"] else "a"] = r
    for eid, d in by.items():
        if "h" in d and "a" in d:
            m = meta[eid]
            fcs_now = "fcs" in (m.get("homeClassification"), m.get("awayClassification"))
            fcs_last = any(cls[s - 1].get(t) == "fcs" for t in (m["homeTeam"], m["awayTeam"])) and not fcs_now
            games.append({"own": predict(model, cs.vector(d["h"])) + predict(model, cs.vector(d["a"])), "close": d["h"]["total"],
                          "act": d["h"]["points"] + d["a"]["points"], "post": m["seasonType"] == "postseason", "fcs": fcs_now, "moved_up": fcs_last})
def w(sub, name):
    x = [g["own"] - g["close"] for g in sub]; y = [g["act"] - g["close"] for g in sub]
    mx, my = sum(x)/len(x), sum(y)/len(y)
    sxx = sum((a-mx)**2 for a in x); b = sum((a-mx)*(c-my) for a, c in zip(x, y)) / sxx
    se = math.sqrt(sum((c-my-b*(a-mx))**2 for a, c in zip(x, y)) / (len(x)-2) / sxx)
    print(f"{name:<38} weight {b:+.3f} ± {2*se:.3f}  mean own-close {mx:+.2f}  mean actual-close {my:+.2f}  n={len(sub)}")
w(games, "all 2022-2026")
w([g for g in games if g["post"]], "postseason")
w([g for g in games if not g["post"]], "regular season")
w([g for g in games if g["fcs"]], "an FCS team in the game")
w([g for g in games if g["moved_up"]], "a team that was FCS last season")
