"""Walk-forward of the live NFL side number (script.FEATURES, ridge lam 50, min 2 games), 2019-2026, judged against the nflverse closing
spread. Declared before looking (Dec 2): V0 = production features. Reported: fitted side weight (unclipped, with its standard error) per
season and pooled 2023-26; ATS record of the script's side against the close by gap band; the same by game type.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-nfl-spread/wf.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import common  # noqa: E402

from engine.models import script  # noqa: E402


def game_table(rows, features=None, lam=50.0, first_test=2019, last_test=2026):
    usable = [r for r in rows if r["season"] >= 2016 and r["games"] >= 2.0 and script.vector(r, features) is not None]
    out = []
    for s in range(first_test, last_test + 1):
        tr = [r for r in usable if r["season"] < s]
        te = [r for r in usable if r["season"] == s]
        if not te:
            continue
        m = script.ridge([script.vector(r, features) for r in tr], [r["points"] for r in tr], lam)
        own = [script.predict(m, script.vector(r, features)) for r in te]
        by = {}
        for r, o in zip(te, own):
            by.setdefault(r["game_id"], {})["home" if r["home"] else "away"] = (r, o)
        for gid, d in by.items():
            if len(d) != 2:
                continue
            (h, oh), (a, oa) = d["home"], d["away"]
            out.append({"game_id": gid, "season": s, "week": h["week"], "spread": h["spread"], "own_margin": oh - oa,
                        "actual": h["points"] - a["points"], "qb_h": h["qb_pts"], "qb_a": a["qb_pts"], "neutral": h.get("neutral", 0)})
    return out


def ols_w(g):
    """y - m = w (o - m): least squares w, unclipped, with its standard error."""
    xs = [x["own_margin"] - x["spread"] for x in g]
    ys = [x["actual"] - x["spread"] for x in g]
    sxx = sum(v * v for v in xs)
    w = sum(a * b for a, b in zip(xs, ys)) / sxx
    res = [b - w * a for a, b in zip(xs, ys)]
    s2 = sum(r * r for r in res) / (len(xs) - 1)
    return w, math.sqrt(s2 / sxx), len(xs)


def ats(g, lo, hi=99.0):
    w = l = p = 0
    for x in g:
        d = x["own_margin"] - x["spread"]
        if not (lo <= abs(d) < hi):
            continue
        r = (x["actual"] - x["spread"]) * (1 if d > 0 else -1)
        w += r > 0
        l += r < 0
        p += r == 0
    n = w + l
    pct = w / n if n else float("nan")
    se = math.sqrt(0.25 / n) if n else float("nan")
    units = w * (100 / 110) - l
    return {"w": w, "l": l, "p": p, "pct": round(pct, 3), "se": round(se, 3), "units_110": round(units, 1)}


def main():
    rows = common.rows()
    g = game_table(rows)
    (common.SCRATCH / "nfl_side_games.json").write_text(json.dumps(g))
    games = common.games_csv()
    for x in g:
        x["div"] = games[x["game_id"]].get("div_game") == "1"
    out = {"per_season": {}, "bands": {}, "types": {}}
    for s in sorted({x["season"] for x in g}):
        gs = [x for x in g if x["season"] == s]
        w, se, n = ols_w(gs)
        mse_m = sum((x["actual"] - x["spread"]) ** 2 for x in gs) / n
        mse_o = sum((x["actual"] - x["own_margin"]) ** 2 for x in gs) / n
        mse_b = sum((x["actual"] - (x["spread"] + 0.25 * (x["own_margin"] - x["spread"]))) ** 2 for x in gs) / n
        out["per_season"][s] = {"n": n, "w": round(w, 3), "se": round(se, 3), "mse_market": round(mse_m, 2), "mse_own": round(mse_o, 2),
                                "mse_blend_0.25": round(mse_b, 2)}
    modern = [x for x in g if x["season"] >= 2023]
    for name, sub in (("2019-22", [x for x in g if x["season"] < 2023]), ("2023-26", modern)):
        w, se, n = ols_w(sub)
        out[f"pooled_{name}"] = {"n": n, "w": round(w, 3), "se": round(se, 3)}
        out["bands"][name] = {f"{lo}-{hi}": ats(sub, lo, hi) for lo, hi in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 99), (2, 99))}
    types = {
        "qb change (either team)": lambda x: x["qb_h"] > 0 or x["qb_a"] > 0,
        "no qb change": lambda x: x["qb_h"] == 0 and x["qb_a"] == 0,
        "divisional": lambda x: x["div"],
        "non-divisional": lambda x: not x["div"],
        "spread 7+": lambda x: abs(x["spread"]) >= 7,
        "spread under 7": lambda x: abs(x["spread"]) < 7,
        "weeks 1-6": lambda x: x["week"] <= 6,
        "weeks 7+": lambda x: x["week"] >= 7,
    }
    for name, f in types.items():
        for era, sub in (("2019-22", [x for x in g if x["season"] < 2023]), ("2023-26", modern)):
            s = [x for x in sub if f(x)]
            if len(s) < 30:
                continue
            w, se, n = ols_w(s)
            out["types"][f"{name} {era}"] = {"n": n, "w": round(w, 3), "se": round(se, 3), "ats_gap2+": ats(s, 2), "ats_gap2-3": ats(s, 2, 3)}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
