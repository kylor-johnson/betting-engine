"""Critique of cfb-spread (Dec 2, 2026): independent walk-forward of the college script's SIDE number against the close.

Read-only. Uses the module's own build() and ridge, refits per test season on earlier seasons only (2023-2026 test seasons).
Declared variants (before looking):
  V0 overall: regression of (actual margin - close) on (own - close), slope with SE, per season and pooled
  V1 the live pick rule at the close: blend 0.25, edge >= 3% at -110 on the college landing table, CHECK at 6 points
  V2 subgroups of V0/V1: |spread| >= 14 vs < 14; power vs group-of-5 vs FCS game; weeks 1-4 vs 5+; postseason; last regular week
  V3 against the opener (DraftKings/ESPN Bet open): own vs open gap >= 3 -> move to close toward us, result at the open
Prints JSON to stdout.
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict

from engine.models import college_script as cs
from engine.models.script import predict, ridge
from engine import stale, config

POWER = {"SEC", "Big Ten", "Big 12", "ACC", "Pac-12"}
TESTS = (2023, 2024, 2025, 2026)


def meta():
    out = {}
    for g in cs._games():
        ln = cs._line(g)
        dk = next((l for l in g.get("lines") or [] if l.get("provider") in ("DraftKings", "ESPN Bet") and l.get("spreadOpen") is not None), None)
        conf = (g.get("homeConference"), g.get("awayConference"))
        cls = (g.get("homeClassification"), g.get("awayClassification"))
        tier = "fcs" if "fcs" in cls else "power" if any(c in POWER for c in conf) or "Notre Dame" in (g["homeTeam"], g["awayTeam"]) else "g5"
        both_p = all(c in POWER for c in conf)
        out[str(g["id"])] = {"tier": tier, "both_power": both_p, "type": g.get("seasonType"), "week": g.get("week"),
                             "open": None if not dk else -float(dk["spreadOpen"]), "provider": ln.get("provider") if ln else None,
                             "home": g["homeTeam"], "away": g["awayTeam"], "fbs": cls == ("fbs", "fbs")}
    return out


def slope(xs, ys):
    n = len(xs)
    if n < 10:
        return None
    sxx = sum(x * x for x in xs)
    b = sum(x * y for x, y in zip(xs, ys)) / sxx           # through the origin: the close is unbiased by construction
    res = [y - b * x for x, y in zip(xs, ys)]
    s2 = sum(r * r for r in res) / (n - 1)
    return {"n": n, "slope": round(b, 3), "se": round(math.sqrt(s2 / sxx), 3)}


def main():
    rows = cs.build()
    use = cs._usable(rows)
    m = meta()
    cfg = config.load_config()
    ls, _ = stale.landings("College", cfg)
    games = []
    weights = []
    for s in TESTS:
        tr = [r for r in use if r["season"] < s]
        te = [r for r in use if r["season"] == s]
        model = ridge([cs.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
        own = [predict(model, cs.vector(r)) for r in te]
        for a, r in zip(cs._pairs(te, own), [None] * 0 or [None] * len(te)):
            pass
        by = defaultdict(dict)
        for r, o in zip(te, own):
            by[r["event_id"]]["h" if r["_is_home"] else "a"] = (r, o)
        for eid, d in by.items():
            if "h" not in d or "a" not in d:
                continue
            (h, oh), (a, oa) = d["h"], d["a"]
            mm = m[eid]
            games.append({"season": s, "eid": eid, "close": h["spread"], "own": oh - oa, "actual": h["points"] - a["points"], **mm})
    out = {"n_games": len(games)}

    def summarize(sel, label):
        xs = [g["own"] - g["close"] for g in sel]
        ys = [g["actual"] - g["close"] for g in sel]
        res = {"label": label, "fit": slope(xs, ys)}
        # live rule at the close (V1)
        w = l = 0
        for g in sel:
            gap = g["own"] - g["close"]
            if abs(gap) > 6.0:
                continue
            our = g["close"] + 0.25 * gap
            line = -g["close"]                 # home spread
            best = None
            for side in ("home", "away"):
                win, push, lose = ls.probs(-our, line, side)
                p = win / (win + lose) if win + lose else 0
                e = p - 110 / 210
                if e >= 0.03:
                    best = side
            if best is None:
                continue
            r = g["actual"] - g["close"]
            r = r if best == "home" else -r
            if r > 0:
                w += 1
            elif r < 0:
                l += 1
        n = w + l
        res["live_rule_at_close"] = {"w": w, "l": l, "pct": round(w / n, 3) if n else None,
                                     "units_at_-110": round(w * 100 / 110 - l, 1), "se_pct": round(math.sqrt(0.25 / n), 3) if n else None}
        # simple: side our own number favours by 3+ at the close
        for thr in (3, 6, 10):
            w = l = 0
            for g in sel:
                gap = g["own"] - g["close"]
                if abs(gap) < thr:
                    continue
                r = (g["actual"] - g["close"]) * (1 if gap > 0 else -1)
                w += r > 0
                l += r < 0
            res[f"gap_{thr}+"] = f"{w}-{l}" + (f" ({w / (w + l):.3f})" if w + l else "")
        return res

    fbs = [g for g in games if g["fbs"]]
    out["all_fbs"] = summarize(fbs, "FBS v FBS, 2023-2026")
    out["by_season"] = [summarize([g for g in fbs if g["season"] == s], str(s)) for s in TESTS]
    out["sub"] = [
        summarize([g for g in fbs if abs(g["close"]) >= 14], "spread 14+"),
        summarize([g for g in fbs if abs(g["close"]) < 14], "spread under 14"),
        summarize([g for g in fbs if abs(g["close"]) <= 7], "spread 7 or less"),
        summarize([g for g in fbs if g["both_power"]], "both power"),
        summarize([g for g in fbs if g["tier"] == "g5"], "group of 5 only"),
        summarize([g for g in fbs if g["tier"] == "power" and not g["both_power"]], "power v group of 5"),
        summarize([g for g in fbs if g["type"] == "regular" and g["week"] <= 4], "weeks 1-4"),
        summarize([g for g in fbs if g["type"] == "regular" and 5 <= g["week"] <= 9], "weeks 5-9"),
        summarize([g for g in fbs if g["type"] == "regular" and g["week"] >= 10], "weeks 10+"),
        summarize([g for g in fbs if g["type"] == "postseason"], "postseason (bowls, playoff, title games)"),
        summarize([g for g in fbs if g["type"] == "regular" and g["week"] >= 13], "week 13+ regular (rivalry week, title games)"),
        summarize([g for g in fbs if g["provider"] == "Bovada"], "close taken from Bovada"),
        summarize([g for g in fbs if g["provider"] != "Bovada"], "close taken from DraftKings/ESPN Bet"),
    ]
    # V3 openers
    op = [g for g in fbs if g["open"] is not None and abs(g["open"] - g["close"]) <= 10]
    for thr in (3, 5):
        w = l = 0
        mv = []
        for g in op:
            gap = g["own"] - g["open"]
            if abs(gap) < thr:
                continue
            sg = 1 if gap > 0 else -1
            mv.append((g["close"] - g["open"]) * sg)
            r = (g["actual"] - g["open"]) * sg
            w += r > 0
            l += r < 0
        n = len(mv)
        mean = sum(mv) / n
        sd = math.sqrt(sum((x - mean) ** 2 for x in mv) / (n - 1))
        out[f"opener_gap_{thr}+"] = {"n": n, "move_toward_us": round(mean, 2), "se": round(sd / math.sqrt(n), 2), "record_at_open": f"{w}-{l}",
                                     "pct": round(w / (w + l), 3)}
    out["opener_bad_rows_dropped"] = sum(1 for g in fbs if g["open"] is not None and abs(g["open"] - g["close"]) > 10)
    json.dump(out, sys.stdout, indent=1)
    with open(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", "w") as f:
        json.dump(games, f)


if __name__ == "__main__":
    main()
