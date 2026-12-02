"""Critique of cfb-spread: college quarterback-out value, re-derived, and what the model's lack of injury news costs.

Read-only, cached CFBD files only (no network). Two definitions of "starter out", declared before looking:
  D1 (college_qb.py's): someone other than the established starter threw the most passes (includes in-game injuries and benchings);
  D2 (pre-game proxy): the established starter threw NO pass in the game (he did not play: the case news could have told us).
For each, the market's discount at the close vs ratings fitted on clean games (college_qb._ratings), and how far the opener sat from it.
Then joins the walk-forward side rows (wf_side.py output) to measure the model's behaviour in D2 games.
usage: qb.py <games.json from wf_side.py> [flags_out.json]
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from statistics import mean

from engine.models import college_qb as cq

CACHE = cq.CACHE


def raw_att(year):
    raw = json.loads((CACHE / f"cfbd_passing_{year}.json").read_text())
    out = {}
    for g in raw:
        teams = {}
        for t in g.get("teams") or []:
            att = {}
            for cat in t.get("categories") or []:
                for ty in cat.get("types") or []:
                    if ty.get("name") == "C/ATT":
                        for a in ty.get("athletes") or []:
                            try:
                                att[a["id"]] = int(str(a["stat"]).split("/")[1])
                            except (ValueError, IndexError):
                                pass
            if att:
                teams[t["team"]] = att
        out[g["id"]] = teams
    return out


def se_stats(xs):
    if len(xs) < 2:
        return {"n": len(xs)}
    m = mean(xs)
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return {"n": len(xs), "mean": round(m, 2), "se": round(sd / math.sqrt(len(xs)), 2)}


def main():
    flags = {}          # (game id, team) -> "D2" | "D1only"
    rows = []
    for year in cq.SEASONS:
        lp = CACHE / f"cfbd_lines_{year}.json"
        if not lp.exists():
            continue
        lines = {g["id"]: g for g in json.loads(lp.read_text())}
        pas = raw_att(year)
        order = sorted((g for g in lines.values() if g["id"] in pas), key=lambda g: (g.get("startDate") or "", g["id"]))
        hist = defaultdict(lambda: defaultdict(int))
        ngames = defaultdict(int)
        tagged = []
        for g in order:
            teams = pas[g["id"]]
            info = {}
            for side, team in (("home", g["homeTeam"]), ("away", g["awayTeam"])):
                att = teams.get(team)
                if not att:
                    continue
                h = hist[team]
                tot = sum(h.values())
                est = max(h, key=h.get) if h else None
                clear = est is not None and ngames[team] >= cq.MIN_PRIOR and h[est] >= cq.SHARE * tot
                top = max(att, key=att.get)
                d1 = clear and top != est
                d2 = clear and att.get(est, 0) == 0
                info[side] = {"team": team, "clear": clear, "d1": d1, "d2": d2}
                if d2:
                    flags[(str(g["id"]), team)] = "D2"
                elif d1:
                    flags[(str(g["id"]), team)] = "D1only"
            for team, att in teams.items():
                for pid, n in att.items():
                    hist[team][pid] += n
                ngames[team] += 1
            l = cq._line(g)
            if l and g.get("homeClassification") == "fbs" and g.get("awayClassification") == "fbs":
                tagged.append((g, l, info))
        clean = [(g["homeTeam"], g["awayTeam"], -float(l["spread"]), bool(g.get("neutralSite"))) for g, l, info in tagged
                 if len(info) == 2 and all(v["clear"] and not v["d1"] for v in info.values())]
        if len(clean) < 200:
            continue
        r, hfa = cq._ratings(clean)
        for g, l, info in tagged:
            h, a = g["homeTeam"], g["awayTeam"]
            if h not in r or a not in r or len(info) < 2:
                continue
            pred = r[h] - r[a] + (0 if g.get("neutralSite") else hfa)
            close = -float(l["spread"])
            opn = -float(l["spreadOpen"]) if l.get("spreadOpen") is not None else None
            for side, sign in (("home", 1), ("away", -1)):
                v = info[side]
                o = info["away" if side == "home" else "home"]
                if not v["clear"] or o["d1"]:
                    continue
                rows.append({"season": year, "kind": "D2" if v["d2"] else "D1only" if v["d1"] else "in",
                             "rc": sign * (close - pred), "ro": None if opn is None or abs(opn - close) > 10 else sign * (opn - pred)})
    base = mean(x["rc"] for x in rows if x["kind"] == "in")
    out = {}
    for k in ("D2", "D1only"):
        sel = [x for x in rows if x["kind"] == k]
        out[f"discount_close_{k}"] = se_stats([base - x["rc"] for x in sel])
        out[f"moved_after_open_{k}"] = se_stats([x["ro"] - x["rc"] for x in sel if x["ro"] is not None])
        out[f"by_season_{k}"] = {s: se_stats([base - x["rc"] for x in sel if x["season"] == s]) for s in sorted({x["season"] for x in sel})}
    out["moved_after_open_in"] = se_stats([x["ro"] - x["rc"] for x in rows if x["kind"] == "in" and x["ro"] is not None])
    # model behaviour in D2 games (walk-forward test seasons)
    games = json.load(open(sys.argv[1]))
    gap, ats_w, ats_l, all_w = [], 0, 0, []
    for gm in games:
        if not gm["fbs"]:
            continue
        fh, fa = flags.get((gm["eid"], gm["home"])), flags.get((gm["eid"], gm["away"]))
        if (fh == "D2") == (fa == "D2"):
            continue
        sgn = 1 if fh == "D2" else -1           # +1: home is missing its starter
        g_ = (gm["own"] - gm["close"]) * sgn    # how much more the model likes the short-handed team than the close does
        gap.append(g_)
        if abs(gm["own"] - gm["close"]) >= 3:
            r = (gm["actual"] - gm["close"]) * (1 if gm["own"] > gm["close"] else -1)
            ats_w += r > 0
            ats_l += r < 0
            all_w.append(g_ > 0)
    out["model_in_D2_games"] = {"gap_toward_shorthanded_team": se_stats(gap), "model_side_ats_gap3+": f"{ats_w}-{ats_l}",
                                "share_of_gap3+_picks_on_shorthanded_team": round(sum(all_w) / len(all_w), 3) if all_w else None,
                                "d2_games_in_test": len(gap),
                                "test_fbs_games": sum(1 for gm in games if gm["fbs"])}
    json.dump(out, sys.stdout, indent=1)
    if len(sys.argv) > 2:
        json.dump({f"{k[0]}|{k[1]}": v for k, v in flags.items()}, open(sys.argv[2], "w"))


if __name__ == "__main__":
    main()
