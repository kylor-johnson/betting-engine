"""Research 29: can a narrow fix save a lane instead of stopping it? Walk-forward, games the fix never saw (read-only).

Every variant is fixed in advance below; nothing is chosen on the test games. For each sport and test season S:
  * the live script's ridge is fitted on seasons before S (as live and as research 27/28);
  * a FIX may then change our number using only information from BEFORE each game:
      - level:     add the average (market - ours) over this season's earlier team-games (closing lines of games already played);
      - level_res: add the average (result - ours) over this season's earlier team-games (scores of games already played);
      - cap2:      our team number may sit at most 2 points from the market (a cap, NBA only);
      - recent:    fit on the 2 seasons before S only (NFL);
      - usual_qb:  NFL only games where both teams start their usual quarterback (backup_qb = 0 on both rows);
  * the live rule is applied exactly as research 27's replay (blend 0.25/0.35/0.4, 3% minimum edge, CHECK holds, one per game), bets
    at the close; team totals are also graded at -115 and -120 (Wagerhouse's real prices), with the edge measured against that price.
Only team-games after the first WARM team-games of each season are scored, for every variant alike, so "level" has something to learn from.

Reported: unclipped weight on our number (result - market = w * (ours - market)) with its standard error, record, win rate, units and the
luck range (95% for a coin at break-even). Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research29/fixes.py [NFL|NBA|College]
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict

sys.path.insert(0, "scripts/research27")
import replay  # noqa: E402

from engine.models.script import predict, ridge  # noqa: E402

WARM = {"NFL": 64, "NBA": 200, "College": 400}       # team-games of the season seen before scoring starts (about weeks 1-2 / 3 weeks)
TEST = {"NFL": range(2019, 2027), "NBA": (2026, 2027), "College": range(2023, 2027)}
VARIANTS = {"NFL": ["live", "level", "level_res", "recent", "usual_qb", "recent+level"],
            "NBA": ["live", "level", "level_res", "cap2", "level+cap2"],
            "College": ["live", "level"]}
PRICES = {-110: 110 / 210, -115: 115 / 215, -120: 120 / 220}


def predictions(sport: str, variant: str) -> dict[int, list[tuple[dict, float]]]:
    use, vec, gid, homek, _ = replay._sport_rows(sport)
    out = {}
    for s in TEST[sport]:
        te = [r for r in use if r["season"] == s]
        tr = [r for r in use if r["season"] < s and ("recent" not in variant or r["season"] >= s - 2)]
        if not te or len(tr) < 500:
            continue
        m = ridge([vec(r) for r in tr], [r["points"] for r in tr], 50.0)
        own = [predict(m, vec(r)) for r in te]
        # time order inside the season: NFL/College by week, NBA by build order (built day by day)
        order = sorted(range(len(te)), key=lambda i: (te[i].get("week") or 0, i)) if sport != "NBA" else list(range(len(te)))
        fixed, seen_m, seen_r, n = {}, 0.0, 0.0, 0
        i = 0
        while i < len(order):
            # a block = same week (football) or same build position (NBA: one row); only earlier blocks inform the fix
            j = i
            wk = te[order[i]].get("week") if sport != "NBA" else None
            while j < len(order) and sport != "NBA" and te[order[j]].get("week") == wk:
                j += 1
            j = max(j, i + 1)
            for k in order[i:j]:
                o = own[k]
                if "level_res" in variant and n:
                    o += seen_r / n
                elif "level" in variant and n:
                    o += seen_m / n
                if "cap2" in variant:
                    o = min(max(o, te[k]["implied"] - 2.0), te[k]["implied"] + 2.0)
                fixed[k] = (o, n)
            for k in order[i:j]:
                seen_m += te[k]["implied"] - own[k]
                seen_r += te[k]["points"] - own[k]
                n += 1
            i = j
        rows = []
        for k in range(len(te)):
            o, seen = fixed[k]
            r = te[k]
            if seen < WARM[sport]:
                continue
            if variant == "usual_qb" and r.get("backup_qb"):
                r = {**r, "_skip": True}
            rows.append((r, o))
        out[s] = rows
    return out


KEYS = {"NFL": ("game_id", "home", None), "NBA": ("event_id", "home", None), "College": ("event_id", "_is_home", None)}


def weight(rows):
    d = [o - r["implied"] for r, o in rows if not r.get("_skip")]
    y = [r["points"] - r["implied"] for r, o in rows if not r.get("_skip")]
    sxx = sum(x * x for x in d)
    w = sum(a * b for a, b in zip(d, y)) / sxx
    se = math.sqrt(sum((b - w * a) ** 2 for a, b in zip(d, y)) / max(1, len(d) - 1) / sxx)
    return w, se, len(d), sum(d) / len(d)


def rec(res, price=-110):
    need = PRICES[price]
    win = 100 / -price
    w = sum(x > 0 for x in res)
    l = sum(x < 0 for x in res)
    n = w + l
    if not n:
        return "no picks"
    luck = 1.96 * math.sqrt(need * (1 - need) / n)
    u = w * win - l
    return f"{w}-{l} {w / n:.1%} (needs {need:.1%}, luck ±{luck:.1%}) {u:+.1f}u {u / len(res):+.1%}/bet"


def rule_picks(sport, games, season, price=-110, markets=("side", "total", "team_total")):
    lands = replay.landings(sport, season)
    old = replay.NEED
    replay.NEED = PRICES[price]
    try:
        out = []
        for g in games:
            g = {**g, "fitted": None}
            out += replay.picks_for(g, sport, {**replay.LIVE, "clear_checks": False, "one_per_game": True, "markets": markets}, lands)
    finally:
        replay.NEED = old
    return out


def main(argv):
    sports = [a for a in argv if a in TEST] or list(TEST)
    for sp in sports:
        print(f"\n######## {sp}  (scored after the first {WARM[sp]} team-games of each season)")
        for v in VARIANTS[sp]:
            preds = predictions(sp, v)
            allrows = [x for s in preds for x in preds[s]]
            w, se, n, bias = weight(allrows)
            print(f"\n== {sp} variant {v}: team-games {n}, ours-market {bias:+.2f}, weight {w:+.2f} ± {se:.2f}")
            for s, rows in preds.items():
                ws, ses, ns, bs = weight(rows)
                print(f"   {s}: n={ns} ours-mkt {bs:+.2f} weight {ws:+.2f} ± {ses:.2f}")
            gid, homek, _ = KEYS[sp]
            pooled = defaultdict(list)
            pooled_tt = defaultdict(list)
            for s, rows in preds.items():
                skip = {r[gid] for r, _ in rows if r.get("_skip")}
                games = [g for g in replay._pair([r for r, _ in rows], [o for _, o in rows], gid, homek) if g["id"] not in skip]
                ps = rule_picks(sp, games, s)
                for c in ps:
                    pooled[c["market"]].append(c["result"])
                    pooled["all"].append(c["result"])
                for price in (-115, -120):
                    tt = [c["result"] for c in rule_picks(sp, games, s, price, ("team_total",))]
                    pooled_tt[price] += tt
                    print(f"   {s} team totals at {price}: {rec(tt, price)}")
                pooled_tt[-110] += [c["result"] for c in rule_picks(sp, games, s, -110, ("team_total",))]
                print(f"   {s} live rule: {rec([c['result'] for c in ps])}")
            for m in ("all", "side", "total", "team_total"):
                print(f"   pooled {m:10}: {rec(pooled[m])}")
            for price in (-110, -115, -120):
                print(f"   team totals only, edge and grade at {price}: {rec(pooled_tt[price], price)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
