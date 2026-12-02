"""Critique of the college total model (cfb-total), Dec 2 2026. Read-only: imports the live model code, writes nothing but stdout.

Walk-forward on CollegeFootballData history: for each test season, fit the live points model (college_script, ridge lam 50) on earlier
seasons only, predict every game of the test season, compare with the closing total (the line the model was built against).

Variants declared before looking (count: 6):
  V1  the live rule on the close: blend 0.35, pick when edge >= 3% at -110 on the College total landing table, no CHECK (|own - close| <= 7)
  V2  V1 split by closing-total tercile (low / mid / high): tests whether the model only regresses extreme totals toward the average
  V3  level correction: subtract this season's mean (own - close) over games already finished before this game's week, then V1
  V4  V1 split by season stage (weeks 1-4, 5-9, 10+, postseason) and by expected-plays tercile (tempo)
  V5  level error by season (mean own - close, mean actual - close): has the 2023 clock rule left the pace wrong?
  V6  opener to close: does (own - opener) predict the move (close - opener)?  CLV in history, where an opener is posted
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict

from engine import config
from engine.models import college_script as cs
from engine.models.script import fit_weight, predict, ridge
from engine.odds.math import american_to_decimal
from engine.picks.pricing import Landing

CACHE = config.DATA / "raw" / "cfbd"


def landing_total():
    from engine.models import openers
    games = [g for g in openers.cfb_games(2021) if g.close_margin is not None]
    return Landing([(g.close_total, g.points) for g in games if g.close_total is not None], "total", window=3.0, min_n=600)


def openers_by_game():
    out = {}
    for p in sorted(CACHE.glob("cfbd_lines_*.json")):
        for g in json.loads(p.read_text()):
            ln = cs._line(g)
            if ln is None:
                continue
            op = ln.get("overUnderOpen")
            if op is None:  # any provider's opener
                ops = [l.get("overUnderOpen") for l in g.get("lines") or [] if l.get("overUnderOpen") is not None]
                op = ops[0] if ops else None
            out[str(g["id"])] = op
    return out


def rec(ws, ls):
    n = ws + ls
    if not n:
        return "0-0"
    p = ws / n
    se = math.sqrt(0.25 / n)
    units = ws * (100 / 110) - ls
    return f"{ws}-{ls} ({p:.1%} ± {2*se:.1%} two-SE; needs 52.4%; {units:+.1f} u at -110)"


def main():
    lt = landing_total()
    need = 1 / american_to_decimal(-110)
    rows = cs.build()
    use = cs._usable(rows)
    seasons = sorted({r["season"] for r in use})
    opens = openers_by_game()
    games = []   # one per game, test seasons only
    for s in seasons[1:]:
        tr = [r for r in use if r["season"] < s]
        te = [r for r in use if r["season"] == s]
        model = ridge([cs.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
        by = defaultdict(dict)
        for r in te:
            by[r["event_id"]]["h" if r["_is_home"] else "a"] = r
        for eid, d in by.items():
            if "h" not in d or "a" not in d:
                continue
            h, a = d["h"], d["a"]
            own = predict(model, cs.vector(h)) + predict(model, cs.vector(a))
            plays = (h["o_pl"] + a["d_pl"]) / 2 + (a["o_pl"] + h["d_pl"]) / 2
            games.append({"season": s, "week": h["week"], "eid": eid, "close": h["total"], "own": own,
                          "actual": h["points"] + a["points"], "plays": plays, "fbs": h["fbs"], "open": opens.get(eid),
                          "post": h["week"] is not None and False})
    # postseason flag from the raw files
    post = set()
    for p in sorted(CACHE.glob("cfbd_lines_*.json")):
        for g in json.loads(p.read_text()):
            if g.get("seasonType") == "postseason":
                post.add(str(g["id"]))
    for g in games:
        g["post"] = g["eid"] in post

    # V3 level: mean(own - close) over this season's games in earlier weeks (finished before this game)
    for s in seasons[1:]:
        sg = sorted([g for g in games if g["season"] == s], key=lambda g: (g["post"], g["week"] or 0))
        for g in sg:
            prior = [x for x in sg if (x["post"], x["week"] or 0) < (g["post"], g["week"] or 0)]
            g["level"] = sum(x["own"] - x["close"] for x in prior) / len(prior) if len(prior) >= 100 else 0.0

    def pick(g, own_key="own", w=0.35):
        own = g[own_key]
        if abs(own - g["close"]) > 7.0:
            return None, "check"
        ours = g["close"] + w * (own - g["close"])
        best = None
        for side in ("over", "under"):
            win, push, lose = lt.probs(ours, g["close"], side)
            p = win / (win + lose)
            if p - need >= 0.03:
                best = side
        if best is None:
            return None, "none"
        if g["actual"] == g["close"]:
            return best, "push"
        res = (g["actual"] > g["close"]) == (best == "over")
        return best, "W" if res else "L"

    for g in games:
        g["own_lc"] = g["own"] - g["level"]

    print(f"games with both teams' form, test seasons {seasons[1]}-{seasons[-1]}: {len(games)}")
    print("\nV5 level by season: mean(own-close), mean(actual-close), mean close, fitted weight (own vs close), n")
    for s in seasons[1:]:
        sg = [g for g in games if g["season"] == s]
        w = fit_weight([g["own"] for g in sg], [g["close"] for g in sg], [g["actual"] for g in sg])
        oc = sum(g["own"] - g["close"] for g in sg) / len(sg)
        ac = sum(g["actual"] - g["close"] for g in sg) / len(sg)
        print(f"  {s}: own-close {oc:+.2f}  actual-close {ac:+.2f}  close {sum(g['close'] for g in sg)/len(sg):.1f}  weight {w:.3f}  n={len(sg)}")

    def table(name, key, groups):
        print(f"\n{name}")
        for label, f in groups:
            ws = ls = 0
            ov = un = 0
            for g in games:
                if g["season"] < 2023 or not f(g):
                    continue
                side, r = pick(g, key)
                if r in ("W", "L"):
                    ws += r == "W"
                    ls += r == "L"
                    ov += side == "over"
                    un += side == "under"
            print(f"  {label:<28} {rec(ws, ls)}  overs {ov} unders {un}")

    allg = [("all 2023-2026", lambda g: True)] + [(f"  season {s}", (lambda s: lambda g: g["season"] == s)(s)) for s in (2023, 2024, 2025, 2026)]
    table("V1 live rule vs the close (2023-2026, weight 0.35, 3% edge, CHECK 7)", "own", allg)
    cl = sorted(g["close"] for g in games if g["season"] >= 2023)
    t1, t2 = cl[len(cl) // 3], cl[2 * len(cl) // 3]
    terc = [(f"close < {t1}", lambda g: g["close"] < t1), (f"{t1} <= close < {t2}", lambda g: t1 <= g["close"] < t2), (f"close >= {t2}", lambda g: g["close"] >= t2)]
    table("V2 by closing-total tercile", "own", terc)
    table("V3 level-corrected (season-to-date mean own-close removed)", "own_lc", allg + terc)
    stage = [("weeks 1-4", lambda g: not g["post"] and (g["week"] or 0) <= 4), ("weeks 5-9", lambda g: not g["post"] and 5 <= (g["week"] or 0) <= 9),
             ("weeks 10+", lambda g: not g["post"] and (g["week"] or 0) >= 10), ("postseason", lambda g: g["post"])]
    pl = sorted(g["plays"] for g in games if g["season"] >= 2023)
    p1, p2 = pl[len(pl) // 3], pl[2 * len(pl) // 3]
    tempo = [(f"plays < {p1:.0f}", lambda g: g["plays"] < p1), (f"{p1:.0f}-{p2:.0f}", lambda g: p1 <= g["plays"] < p2), (f"plays >= {p2:.0f}", lambda g: g["plays"] >= p2)]
    table("V4 by season stage", "own", stage)
    table("V4 by expected plays (tempo)", "own", tempo)

    # regression structure: (own - close) against close, and (actual - close) against (own - close), 2023-2026
    g23 = [g for g in games if g["season"] >= 2023]

    def ols(x, y):
        mx, my = sum(x) / len(x), sum(y) / len(y)
        b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
        res = [c - my - b * (a - mx) for a, c in zip(x, y)]
        se = math.sqrt(sum(r * r for r in res) / (len(x) - 2) / sum((a - mx) ** 2 for a in x))
        return b, se, my - b * mx
    b, se, a0 = ols([g["close"] for g in g23], [g["own"] - g["close"] for g in g23])
    print(f"\nshrinkage: (own - close) = {a0:.2f} + {b:.3f} x close (± {2*se:.3f}), n={len(g23)}  [-1 slope would be 'ignores the close entirely']")
    b, se, a0 = ols([g["own"] - g["close"] for g in g23], [g["actual"] - g["close"] for g in g23])
    print(f"information: (actual - close) = {a0:.2f} + {b:.3f} x (own - close) (± {2*se:.3f}): the weight the model earns over the close, 2023-2026")
    for label, f in terc:
        sub = [g for g in g23 if f(g)]
        b, se, a0 = ols([g["own"] - g["close"] for g in sub], [g["actual"] - g["close"] for g in sub])
        print(f"   {label:<22} weight {b:+.3f} ± {2*se:.3f}, mean actual-close {sum(g['actual']-g['close'] for g in sub)/len(sub):+.2f}, mean own-close {sum(g['own']-g['close'] for g in sub)/len(sub):+.2f}, n={len(sub)}")
    sub = [g for g in g23 if g["fbs"]]
    b, se, a0 = ols([g["own"] - g["close"] for g in sub], [g["actual"] - g["close"] for g in sub])
    print(f"   FBS vs FBS only         weight {b:+.3f} ± {2*se:.3f}, n={len(sub)}")

    # V6 opener -> close
    ov = [g for g in g23 if g["open"] is not None and g["open"] != g["close"] or (g["open"] is not None)]
    ov = [g for g in g23 if g["open"] is not None]
    b, se, a0 = ols([g["own"] - g["open"] for g in ov], [g["close"] - g["open"] for g in ov])
    print(f"\nV6 opener->close: (close - open) = {a0:.2f} + {b:.3f} x (own - open) (± {2*se:.3f}), n={len(ov)}")
    ws = ls = 0
    mv = []
    for g in ov:
        d = g["own"] - g["open"]
        if abs(d) < 3 or abs(d) > 7:
            continue
        m = (g["close"] - g["open"]) * (1 if d > 0 else -1)
        mv.append(m)
        if m > 0:
            ws += 1
        elif m < 0:
            ls += 1
    if mv:
        mean = sum(mv) / len(mv)
        sd = math.sqrt(sum((x - mean) ** 2 for x in mv) / (len(mv) - 1))
        print(f"   own 3-7 points off the opener: close moved our way {mean:+.2f} pts (± {2*sd/math.sqrt(len(mv)):.2f}) on {len(mv)} games; moved our way {ws}, against {ls}")
        lo = [g for g in ov if 3 <= g["own"] - g["open"] <= 7]
        if lo:
            m = [g["close"] - g["open"] for g in lo]
            print(f"   overs only (own 3-7 above opener): mean move {sum(m)/len(m):+.2f} on {len(m)}")


if __name__ == "__main__":
    sys.exit(main())
