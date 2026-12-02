"""Critique nba-total, step 3: held-out betting tests. Variants are declared here BEFORE any result was seen (14 in all).

Model for test season s is fitted on seasons < s only (nba_script features, ridge lam 50, games >= 3), exactly the live machinery.
Graded at the closing total from ESPN (provider varies: Betfair 2024, ESPN BET 2025, DraftKings 2026-27) against the final score.
Price assumed -110 both ways (break-even 52.38%). Pushes dropped. SE = sqrt(p(1-p)/n).

V0a/V0b  game total, model as built: bet the model's side when |own - close| >= 3 / >= 6 (6 ~ the live rule with no Wagerhouse gap:
         blend 0.35, 3% edge at SD 18 needs the blend 2.4 off the line).
V1a/V1b  same, level corrected: own minus this season's running mean (own - actual) per team-game over games before that date
         (0 until 100 team-games are in).
V2a/V2b  under when at least one team is on the 2nd night of a back-to-back / when both are (no model).
V3a/V3b  pace: over when the pair's pre-game possessions (o_poss + opp's d_poss etc., mean of the four) is in the top 20% of earlier
         seasons' distribution; under when in the bottom 20% (no model; cut points from earlier seasons only).
V4a/V4b  team total vs the market-implied team points (no team-total prices in history): raw / level-corrected, |gap| >= 4.
V5a/V5b  at the OPENING total: raw / level-corrected, |gap| >= 3; graded on result and on the move open -> close in our direction.
Also: slope b in (actual - close) = b (own - close) per season, raw and corrected, with SE: the weight the model earns over the close.
"""
from __future__ import annotations

import json
import math
import statistics as st
from collections import defaultdict
from pathlib import Path

from engine import config
from engine.models import nba_script, nba_data
from engine.models.script import ridge, predict

rows = nba_script.build()
games = {g["event_id"]: g for g in nba_data.load()}
for r in rows:
    r["date"] = games[r["event_id"]]["date"]
use = [r for r in rows if r["games"] >= 3 and nba_script.vector(r) is not None]
ODDS = config.DATA / "raw" / "espn_nba" / "odds"


def open_total(eid):
    p = ODDS / f"odds_NBA_{eid}.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    if not d.get("items"):
        return None
    t = (d["items"][0].get("open") or {}).get("total") or {}
    try:
        return float(str(t.get("american")).lstrip("ou"))
    except (TypeError, ValueError):
        return None


def rec(name, outcomes):
    """outcomes: list of +1 win / -1 loss / 0 push."""
    w = sum(1 for o in outcomes if o > 0)
    l = sum(1 for o in outcomes if o < 0)
    n = w + l
    if not n:
        print(f"  {name}: no bets")
        return
    p = w / n
    se = math.sqrt(p * (1 - p) / n)
    u = w * 100 / 110 - l
    print(f"  {name}: {w}-{l} ({p:.1%} ± {se:.1%}, break-even 52.4%) {u:+.1f} units at -110")


def slope(xs, ys):
    sxx = sum(x * x for x in xs)
    b = sum(x * y for x, y in zip(xs, ys)) / sxx
    res = [y - b * x for x, y in zip(xs, ys)]
    se = math.sqrt(sum(e * e for e in res) / (len(xs) - 1) / sxx)
    return b, se


allres = defaultdict(list)
for s in (2025, 2026, 2027):
    tr = [r for r in use if r["season"] < s]
    te = sorted([r for r in use if r["season"] == s], key=lambda r: r["date"])
    model = ridge([nba_script.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
    for r in te:
        r["own"] = predict(model, nba_script.vector(r))
    # running level correction from earlier dates in this season
    bydate = defaultdict(list)
    for r in te:
        bydate[r["date"]].append(r)
    cum, n = 0.0, 0
    for d in sorted(bydate):
        corr = cum / n if n >= 100 else 0.0
        for r in bydate[d]:
            r["corr"] = r["own"] - corr
        for r in bydate[d]:
            cum += r["own"] - r["points"]
            n += 1
    # pace cut points from earlier seasons
    def pace(r):
        return (r["o_poss"] + r["d_poss"] + r["opp_o_poss"] + r["opp_d_poss"]) / 4
    trp = sorted(pace(r) for r in tr if r["home"])
    lo, hi = trp[int(0.2 * len(trp))], trp[int(0.8 * len(trp))]
    # pair into games
    pg = defaultdict(dict)
    for r in te:
        pg[r["event_id"]]["h" if r["home"] else "a"] = r
    gl = []
    for eid, d in pg.items():
        if "h" not in d or "a" not in d:
            continue
        h, a = d["h"], d["a"]
        gl.append({"eid": eid, "close": h["total"], "actual": h["points"] + a["points"], "own": h["own"] + a["own"],
                   "corr": h["corr"] + a["corr"], "b2b_any": h["b2b"] or a["b2b"], "b2b_both": h["b2b"] and a["b2b"],
                   "pace": pace(h), "open": open_total(eid)})
    print(f"\n== test season {s}: {len(gl)} games; model fitted on {sorted({r['season'] for r in tr})}")
    print(f"  mean own-close {st.mean(g['own']-g['close'] for g in gl):+.2f}, corrected {st.mean(g['corr']-g['close'] for g in gl):+.2f}, "
          f"actual-close {st.mean(g['actual']-g['close'] for g in gl):+.2f}; overs among raw |gap|>=6: "
          f"{sum(1 for g in gl if g['own']-g['close']>=6)}/{sum(1 for g in gl if abs(g['own']-g['close'])>=6)}")

    def side_out(pred, line, actual):
        d = pred - line
        r = actual - line
        if r == 0:
            return 0
        return 1 if (d > 0) == (r > 0) else -1

    V = {}
    for k, tag in ((3, "a"), (6, "b")):
        V[f"V0{tag} raw |gap|>={k}"] = [side_out(g["own"], g["close"], g["actual"]) for g in gl if abs(g["own"] - g["close"]) >= k]
        V[f"V1{tag} corrected |gap|>={k}"] = [side_out(g["corr"], g["close"], g["actual"]) for g in gl if abs(g["corr"] - g["close"]) >= k]
    V["V2a under, a team on b2b"] = [side_out(-1, 0, g["actual"] - g["close"]) for g in gl if g["b2b_any"]]
    V["V2b under, both on b2b"] = [side_out(-1, 0, g["actual"] - g["close"]) for g in gl if g["b2b_both"]]
    V["V3a over, fast pair (top 20%)"] = [side_out(1, 0, g["actual"] - g["close"]) for g in gl if g["pace"] >= hi]
    V["V3b under, slow pair (bottom 20%)"] = [side_out(-1, 0, g["actual"] - g["close"]) for g in gl if g["pace"] <= lo]
    V["V4a team raw |gap|>=4"] = [side_out(r["own"], r["implied"], r["points"]) for r in te if abs(r["own"] - r["implied"]) >= 4]
    V["V4b team corrected |gap|>=4"] = [side_out(r["corr"], r["implied"], r["points"]) for r in te if abs(r["corr"] - r["implied"]) >= 4]
    go = [g for g in gl if g["open"]]
    for key, tag in (("own", "a raw"), ("corr", "b corrected")):
        sel = [g for g in go if abs(g[key] - g["open"]) >= 3]
        V[f"V5{tag} at open |gap|>=3"] = [side_out(g[key], g["open"], g["actual"]) for g in sel]
        mv = [(g["close"] - g["open"]) * (1 if g[key] > g["open"] else -1) for g in sel]
        if mv:
            print(f"  V5{tag}: n {len(sel)} mean move open->close our way {st.mean(mv):+.2f} pts (sd {st.pstdev(mv):.2f}, "
                  f"se {st.pstdev(mv)/math.sqrt(len(mv)):.2f}); moved our way {sum(m>0 for m in mv)}, against {sum(m<0 for m in mv)}")
    for name, outs in V.items():
        rec(name, outs)
        allres[name] += outs
    for key in ("own", "corr"):
        b, se = slope([g[key] - g["close"] for g in gl], [g["actual"] - g["close"] for g in gl])
        print(f"  slope ({key}): actual-close = {b:+.3f} (± {se:.3f}) x ({key}-close)")
    b, se = slope([r["own"] - r["implied"] for r in te], [r["points"] - r["implied"] for r in te])
    b2, se2 = slope([r["corr"] - r["implied"] for r in te], [r["points"] - r["implied"] for r in te])
    print(f"  team slope raw {b:+.3f} (± {se:.3f}), corrected {b2:+.3f} (± {se2:.3f})")

print("\n== all held-out seasons pooled (2025, 2026, 2027 to date)")
for name, outs in allres.items():
    rec(name, outs)
