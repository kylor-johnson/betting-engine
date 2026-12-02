"""Critique nba-spread (Dec 2, 2026): independent walk-forward tests of NBA spread models against the close.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run --with numpy python scripts/critique-nba-spread/variants.py

Every variant was declared before any result was looked at (see the findings file, Method). Each one produces a predicted HOME margin from
information available before tip-off; the signal is (predicted margin - market margin), market margin = -closing home spread (ESPN's
provider, usually DraftKings or Betfair). Scored:
  * ATS at the close at -110 where |signal| >= 1, 2, 3 points (one bet per game, the side the signal points to; pushes dropped);
  * the weight w in  actual - mkt = w * (pred - mkt), with its standard error (w > 0 means the model adds information over the close);
  * the weight on the OPEN -> CLOSE move (does the signal predict where the line goes? that is closing-line value, the live yardstick).
Test seasons: 2025-26 (season 2026) and 2026-27 to date (2027); 2024-25 (2025) too where a variant needs only one earlier season.
Variants:
  A  live script (nba_script ridge on box-score form), as the engine runs it, fitted on earlier seasons
  C  market ratings: team ratings fitted to earlier CLOSING spreads (decayed, half-life 30 days), home edge fitted
  D  results ratings: the same fit on earlier actual margins, each capped at +/-20
  E  rest and travel: rest days, back-to-back, 3 games in 4 nights, miles travelled, time zones crossed; ridge on earlier seasons' ATS residual
  F  known absences: minutes of regulars (15+ mpg, played in one of the last three) who ALSO missed the team's previous game, so known before
     tip-off without this game's box score; ATS residual slope fitted on earlier seasons
  G  C + D + E + F together, ridge on earlier seasons' ATS residual
"""
from __future__ import annotations

import json
import math
from collections import defaultdict, deque
from datetime import date
from pathlib import Path

import numpy as np

from engine import config
from engine.models import nba_data, nba_script
from engine.models.script import predict, ridge

ODDS = config.DATA / "raw" / "espn_nba" / "odds"
HALF_LIFE = 30.0
ARENA = {  # lat, lon, UTC offset in winter
    "ATL": (33.76, -84.40, -5), "BOS": (42.37, -71.06, -5), "BKN": (40.68, -73.98, -5), "CHA": (35.23, -80.84, -5), "CHI": (41.88, -87.67, -6),
    "CLE": (41.50, -81.69, -5), "DAL": (32.79, -96.81, -6), "DEN": (39.75, -105.01, -7), "DET": (42.34, -83.06, -5), "GS": (37.77, -122.39, -8),
    "HOU": (29.75, -95.36, -6), "IND": (39.76, -86.16, -5), "LAC": (33.94, -118.34, -8), "LAL": (34.04, -118.27, -8), "MEM": (35.14, -90.05, -6),
    "MIA": (25.78, -80.19, -5), "MIL": (43.05, -87.92, -6), "MIN": (44.98, -93.28, -6), "NO": (29.95, -90.08, -6), "NY": (40.75, -73.99, -5),
    "OKC": (35.46, -97.52, -6), "ORL": (28.54, -81.38, -5), "PHI": (39.90, -75.17, -5), "PHX": (33.45, -112.07, -7), "POR": (45.53, -122.67, -8),
    "SAC": (38.58, -121.50, -8), "SA": (29.43, -98.44, -6), "TOR": (43.64, -79.38, -5), "UTAH": (40.77, -111.90, -7), "WSH": (38.90, -77.02, -5),
}


def miles(a, b) -> float:
    (la1, lo1, _), (la2, lo2, _) = ARENA[a], ARENA[b]
    p1, p2, dl = math.radians(la1), math.radians(la2), math.radians(lo2 - lo1)
    return 3959 * math.acos(max(-1, min(1, math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(dl))))


def opener(eid: str):
    p = ODDS / f"odds_NBA_{eid}.json"
    if not p.exists():
        return None, None
    try:
        it = json.loads(p.read_text())["items"][0]
        v = it["homeTeamOdds"]["open"]["pointSpread"]["american"]
        return float(v), it.get("provider", {}).get("name")
    except Exception:
        return None, None


def pts(g, t):
    return sum(p.get("pts", 0) for p in g["players"] if p["team"] == t)


def build_rows():
    games = [g for g in nba_data.load() if g.get("players")]
    # A: live script predictions, walk-forward by season (fitted on seasons before)
    srows = nba_script.build()
    use = [r for r in srows if r["games"] >= 3 and nba_script.vector(r) is not None]
    own = {}
    for s in sorted({r["season"] for r in use}):
        tr = [r for r in use if r["season"] < s]
        if len({r["season"] for r in tr}) < 1:
            continue
        m = ridge([nba_script.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
        for r in use:
            if r["season"] == s:
                own[(r["event_id"], r["team"])] = predict(m, nba_script.vector(r))
    hist = []          # (day, home, away, close home margin, actual home margin)
    last = {}          # team -> (day, arena team)
    recent = defaultdict(lambda: deque(maxlen=4))
    mins = defaultdict(lambda: deque(maxlen=10))      # team -> recent {pid: min}
    out = []
    teams = sorted(ARENA)
    idx = {t: i for i, t in enumerate(teams)}
    for g in games:
        h, a = g["home"], g["away"]
        day = date.fromisoformat(g["date"])
        hs = g.get("home_spread")
        played = {h: {}, a: {}}
        for p in g["players"]:
            if p["team"] in played:
                played[p["team"]][p["id"]] = p.get("min", 0.0) or 0.0
        if hs is not None and h in ARENA and a in ARENA:
            row = {"event_id": g["event_id"], "season": g["season"], "day": day, "home": h, "away": a, "mkt": -float(hs),
                   "actual": pts(g, h) - pts(g, a)}
            op, prov = opener(g["event_id"])
            row["open_mkt"] = -op if op is not None else None
            row["provider"] = prov
            oh, oa = own.get((g["event_id"], h)), own.get((g["event_id"], a))
            row["A"] = oh - oa if oh is not None and oa is not None else None
            # C and D: decayed weighted least squares on earlier games (last 150 days)
            past = [x for x in hist if 0 < (day - x[0]).days <= 150]
            if len(past) >= 150:
                X = np.zeros((len(past), 31)); yc = np.zeros(len(past)); yd = np.zeros(len(past)); wts = np.zeros(len(past))
                for i, (d0, ph, pa, cm, am) in enumerate(past):
                    X[i, idx[ph]] = 1; X[i, idx[pa]] = -1; X[i, 30] = 1
                    yc[i], yd[i] = cm, max(-20, min(20, am))
                    wts[i] = 0.5 ** ((day - d0).days / HALF_LIFE)
                W = np.sqrt(wts)[:, None]
                reg = np.eye(31) * 1.0; reg[30, 30] = 0.0
                A_ = (X * W).T @ (X * W) + reg
                bc = np.linalg.solve(A_, (X * W).T @ (yc * W[:, 0]))
                bd = np.linalg.solve(A_, (X * W).T @ (yd * W[:, 0]))
                row["C"] = bc[idx[h]] - bc[idx[a]] + bc[30]
                row["D"] = bd[idx[h]] - bd[idx[a]] + bd[30]
            # E: rest and travel
            for side, t in (("h", h), ("a", a)):
                ld = last.get(t)
                rest = min((day - ld[0]).days, 4) if ld else 4
                row[f"rest_{side}"] = rest
                row[f"b2b_{side}"] = int(rest == 1)
                row[f"3in4_{side}"] = int(len(recent[t]) >= 2 and (day - recent[t][-2]).days <= 3)
                frm = ld[1] if ld else t
                row[f"mi_{side}"] = miles(frm, h) / 1000
                row[f"tz_{side}"] = abs(ARENA[frm][2] - ARENA[h][2])
            # F: regulars who also missed the previous game (known before tip-off)
            for side, t in (("h", h), ("a", a)):
                past_m = list(mins[t])
                lost = 0.0
                if len(past_m) >= 5:
                    avg = defaultdict(list)
                    for gm in past_m:
                        for pid, m in gm.items():
                            if m > 0:
                                avg[pid].append(m)
                    rec3 = {pid for gm in past_m[-3:] for pid, m in gm.items() if m > 0}
                    prev = past_m[-1]
                    for pid, ms in avg.items():
                        mean = sum(ms) / len(ms)
                        if mean >= 15 and pid in rec3 and prev.get(pid, 0.0) == 0.0:
                            lost += mean
                row[f"known_out_{side}"] = lost / 10
            out.append(row)
            hist.append((day, h, a, -float(hs), pts(g, h) - pts(g, a)))
        for t in (h, a):
            last[t] = (day, h)
            recent[t].append(day)
            mins[t].append(played.get(t, {}))
    return out


E_FEATS = ("rest_h", "rest_a", "b2b_h", "b2b_a", "3in4_h", "3in4_a", "mi_h", "mi_a", "tz_h", "tz_a")


def fit_resid(train, feats, lam=50.0):
    return ridge([[r[f] for f in feats] for r in train], [r["actual"] - r["mkt"] for r in train], lam)


def score(name, rows, key):
    rs = [r for r in rows if r.get(key) is not None]
    if not rs:
        print(f"{name}: no rows"); return
    s = np.array([r[key] - r["mkt"] for r in rs]); y = np.array([r["actual"] - r["mkt"] for r in rs])
    w = (s @ y) / (s @ s); res = y - w * s; se = math.sqrt((res @ res) / (len(s) - 1) / (s @ s))
    # E, F, G are built ON the close, so for them the signal against the open is their predicted residual alone (no look-ahead)
    mv = [((r[key] - r["mkt"]) if key in ("E", "F", "G") else (r[key] - r["open_mkt"]), r["mkt"] - r["open_mkt"])
          for r in rs if r.get("open_mkt") is not None]
    so = np.array([a for a, _ in mv]); yo = np.array([b for _, b in mv])
    wo = (so @ yo) / (so @ so); reso = yo - wo * so; seo = math.sqrt((reso @ reso) / (len(so) - 1) / (so @ so))
    line = f"{name:<26} n={len(rs):5d} sd(signal)={s.std():4.2f}  weight vs close {w:+.3f} ±{se:.3f}  move open->close {wo:+.3f} ±{seo:.3f} |"
    for thr in (1, 2, 3):
        win = loss = 0
        for a_, b_ in zip(s, y):
            if abs(a_) < thr or b_ == 0:
                continue
            if a_ * b_ > 0:
                win += 1
            else:
                loss += 1
        n = win + loss
        pct = win / n if n else 0
        luck = 1.96 * math.sqrt(0.25 / n) if n else 0
        units = win * (100 / 110) - loss
        line += f" {thr}+: {win}-{loss} {pct:.1%} ±{luck:.1%} {units:+.1f}u |"
    print(line)


def main():
    rows = build_rows()
    provs = defaultdict(int)
    for r in rows:
        provs[(r["season"], r["provider"])] += 1
    print("providers", dict(provs))
    by = defaultdict(list)
    for r in rows:
        by[r["season"]].append(r)
    for s in sorted(by):
        if s == 2024:
            continue
        tr = [r for r in rows if r["season"] < s]
        te = by[s]
        # E, F, G fitted on earlier seasons' residuals
        mE = fit_resid(tr, E_FEATS)
        trF = [r for r in tr]
        mF = fit_resid(trF, ("known_out_h", "known_out_a"))
        for r in te:
            r["E"] = r["mkt"] + predict(mE, [r[f] for f in E_FEATS])
            r["F"] = r["mkt"] + predict(mF, [r["known_out_h"], r["known_out_a"]])
        trG = [r for r in tr if r.get("C") is not None]
        gfe = E_FEATS + ("known_out_h", "known_out_a", "Cg", "Dg")
        for r in trG + [r for r in te if r.get("C") is not None]:
            r["Cg"], r["Dg"] = r["C"] - r["mkt"], r["D"] - r["mkt"]
        mG = fit_resid(trG, gfe)
        for r in te:
            if r.get("C") is not None:
                r["G"] = r["mkt"] + predict(mG, [r[f] for f in gfe])
        print(f"\n== test season {s} ({len(te)} games) ==")
        for k, nm in (("A", "A live script"), ("C", "C market ratings"), ("D", "D results ratings"), ("E", "E rest+travel"),
                      ("F", "F known absences"), ("G", "G all together")):
            score(nm, te, k)
        # F raw slope on test season, for the record
        x = np.array([r["known_out_a"] - r["known_out_h"] for r in te]); y = np.array([r["actual"] - r["mkt"] for r in te])
        b = (x @ y) / (x @ x); res = y - b * x
        print(f"   F raw: home beat close by {b:+.2f} pts per 10 known-out minutes difference (±{math.sqrt(res@res/(len(x)-1)/(x@x)):.2f})")
        for k in ("b2b_h", "b2b_a"):
            sub = [r["actual"] - r["mkt"] for r in te if r[k]]
            if sub:
                print(f"   {k}: n={len(sub)} home vs close {np.mean(sub):+.2f} (±{1.96*np.std(sub)/math.sqrt(len(sub)):.2f})")


if __name__ == "__main__":
    main()
