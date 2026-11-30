"""Research 27: replay a pick rule over past seasons, walk-forward, on seasons the rule never saw.

What it does, per sport:
  1. Fits the sport's live script model (the same features and ridge as src/engine/models/*_script.py) on every season BEFORE the test
     season and predicts each team's points in the test season. Nothing from the test season is used to fit.
  2. Builds the landing tables (points -> win chance) from seasons before the test season only (the live NFL table includes every season
     from 2015, which is look-ahead in a replay).
  3. Applies a RULE exactly as `picks.playbook.candidates` + `grade_all` do: our number = market + weight x (own - market); edge = win
     chance at the bet price minus the chance -110 needs; a pick clears at the minimum edge; CHECK (own far from market) holds the pick
     unless the variant clears it; one position per game, the biggest edge.
  4. Bets at the CLOSING line at -110 (the only line history has), so the market is the line: every pick's edge is handicap, none is
     price. That is the part in question (research 26) and the harshest fair test of it.
  5. Grades on the final score: record, win rate, units at -110, the luck range, per season and pooled.

No live code or setting is changed. Usage (from the project root, UV_PROJECT_ENVIRONMENT=.venv.nosync):
    uv run python scripts/research27/replay.py [NFL|NBA|College ...] [--json out.json]
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict

from engine import config
from engine.models import college_script, nba_script, script
from engine.models.script import fit_weight, predict, ridge
from engine.picks.pricing import Landing, bell_rows

PRICE = -110
NEED = 110 / 210                      # 52.38%
WIN_UNITS = 100 / 110                 # profit on a 1-unit stake at -110

LIVE = {"weights": {"side": 0.25, "total": 0.35, "team_total": 0.4}, "min_edge": {"side": 0.03, "total": 0.03, "team_total": 0.03}}
CHECK = {"NFL": {"side": 3.0, "total": 4.0, "team_total": 4.0}, "NBA": {"side": 4.0, "total": 6.0, "team_total": 5.0},
         "College": {"side": 6.0, "total": 7.0, "team_total": 6.0}}
TT_SD = {"NFL": 9.0, "NBA": 11.5, "College": 11.0}
TT_RANGE = {"NFL": (3, 50), "College": (0, 75), "NBA": (70, 165)}


# ---------------------------------------------------------------- walk-forward predictions, keeping each row's game

def _sport_rows(sport: str):
    if sport == "NFL":
        rows = script.build_features()
        use = [r for r in rows if r["season"] >= 2016 and r["games"] >= 2.0 and script.vector(r) is not None]
        return use, script.vector, "game_id", "home", 2019
    if sport == "NBA":
        rows = nba_script.build()
        use = [r for r in rows if r["games"] >= 3 and nba_script.vector(r) is not None]
        return use, nba_script.vector, "event_id", "home", None
    rows = college_script.build()
    return college_script._usable(rows), college_script.vector, "event_id", "_is_home", None


def walk_forward(sport: str) -> list[dict]:
    """One dict per game in every test season: market, own and actual numbers for side, total and both team totals,
    plus the blend weights fitted on the last training season (what the data would have chosen then)."""
    use, vec, gid, homek, first = _sport_rows(sport)
    seasons = sorted({r["season"] for r in use})
    tests = [s for s in seasons if s >= first] if first else seasons[2:]
    games = []
    for s in tests:
        tr = [r for r in use if r["season"] < s]
        te = [r for r in use if r["season"] == s]
        if not te or len(tr) < 500:
            continue
        model = ridge([vec(r) for r in tr], [r["points"] for r in tr], 50.0)
        inner_tr = [r for r in tr if r["season"] < s - 1]
        inner_te = [r for r in tr if r["season"] == s - 1]
        inner = ridge([vec(r) for r in inner_tr], [r["points"] for r in inner_tr], 50.0) if len(inner_tr) > 500 else model
        gi = _pair(inner_te, [predict(inner, vec(r)) for r in inner_te], gid, homek)
        fitted = {"team_total": fit_weight([o for g in gi for o in (g["own_h"], g["own_a"])], [m for g in gi for m in (g["imp_h"], g["imp_a"])],
                                           [p for g in gi for p in (g["pts_h"], g["pts_a"])]),
                  "total": fit_weight([g["own_h"] + g["own_a"] for g in gi], [g["total"] for g in gi], [g["pts_h"] + g["pts_a"] for g in gi]),
                  "side": fit_weight([g["own_h"] - g["own_a"] for g in gi], [g["margin"] for g in gi], [g["pts_h"] - g["pts_a"] for g in gi])}
        for g in _pair(te, [predict(model, vec(r)) for r in te], gid, homek):
            g.update(season=s, fitted=fitted)
            games.append(g)
    return games


def _pair(rows, own, gid, homek) -> list[dict]:
    by = defaultdict(dict)
    for r, o in zip(rows, own):
        by[r[gid]]["h" if r[homek] else "a"] = (r, o)
    out = []
    for k, d in by.items():
        if "h" in d and "a" in d:
            (h, oh), (a, oa) = d["h"], d["a"]
            out.append({"id": k, "margin": h["spread"], "total": h["total"], "imp_h": h["implied"], "imp_a": a["implied"],
                        "own_h": oh, "own_a": oa, "pts_h": h["points"], "pts_a": a["points"], "week": h.get("week")})
    return out


# ---------------------------------------------------------------- landing tables from earlier seasons only

def landings(sport: str, season: int) -> tuple[Landing, Landing, Landing]:
    lo, hi = TT_RANGE[sport]
    tl = Landing(bell_rows("total", TT_SD[sport], lo, hi), "total", window=0.25, min_n=100)
    if sport == "NFL":
        from engine.picks import sources
        rows = [r for r in sources.nfl_games(config.DATA / "raw" / "nflverse_games.csv")
                if r["result"] not in ("", None) and r["spread_line"] not in ("", None) and 2006 <= int(r["season"]) < season]
        return (Landing([(-float(r["spread_line"]), float(r["result"])) for r in rows], "spread", window=1.0),
                Landing([(float(r["total_line"]), float(r["total"])) for r in rows if r["total_line"] not in ("", None)], "total", window=3.0), tl)
    if sport == "NBA":
        sd = config.load_config()["margin_sd"]["NBA"]
        return (Landing(bell_rows("spread", sd["spread"], -25, 25), "spread", window=0.25, min_n=100),
                Landing(bell_rows("total", sd["total"], 180, 270), "total", window=0.25, min_n=100), tl)
    from engine.models import openers
    gs = [g for g in openers.cfb_games(2021) if g.close_margin is not None and g.season < season]
    return (Landing([(-g.close_margin, g.margin) for g in gs], "spread", window=1.5, min_n=600),
            Landing([(g.close_total, g.points) for g in gs if g.close_total is not None], "total", window=3.0, min_n=600), tl)


def _edge(land: Landing, fair: float, line: float, side: str) -> float:
    try:
        w, _, l = land.probs(fair, line, side)
    except ValueError:
        return -1.0
    return (w / (w + l) if w + l else 0.0) - NEED


# ---------------------------------------------------------------- a rule, applied to one game

def picks_for(g: dict, sport: str, rule: dict, lands) -> list[dict]:
    """Every candidate of this game that clears, before one-per-game. Bets are at the close."""
    ls, lt, tl = lands
    w = g["fitted"] if rule.get("weights") == "fitted" else rule["weights"]
    chk = CHECK[sport]
    out = []
    markets = rule.get("markets", ("side", "total", "team_total"))
    if "side" in markets:
        ours = g["margin"] + w["side"] * ((g["own_h"] - g["own_a"]) - g["margin"])
        far = abs((g["own_h"] - g["own_a"]) - g["margin"]) > chk["side"]
        for side in ("home", "away"):
            out.append({"market": "side", "side": side, "edge": _edge(ls, -ours, -g["margin"], side), "check": far})
    if "total" in markets:
        ours = g["total"] + w["total"] * ((g["own_h"] + g["own_a"]) - g["total"])
        far = abs(g["own_h"] + g["own_a"] - g["total"]) > chk["total"]
        for side in ("over", "under"):
            out.append({"market": "total", "side": side, "edge": _edge(lt, ours, g["total"], side), "check": far})
    if "team_total" in markets:
        for who in ("h", "a"):
            mkt = g[f"imp_{who}"]
            ours = mkt + w["team_total"] * (g[f"own_{who}"] - mkt)
            far = abs(g[f"own_{who}"] - mkt) > chk["team_total"]
            for side in ("over", "under"):
                out.append({"market": "team_total", "side": f"{who}_{side}", "edge": _edge(tl, ours, mkt, side), "check": far})
    keep = []
    for c in out:
        if c["edge"] < rule["min_edge"][c["market"]]:
            continue
        if c["check"] and not rule.get("clear_checks"):
            continue
        keep.append(c)
    if rule.get("one_per_game", True) and keep:
        keep = [max(keep, key=lambda c: c["edge"])]
    for c in keep:
        c["result"] = settle(g, c)
    return keep


def settle(g: dict, c: dict) -> float:
    """+1 win, -1 loss, 0 push, betting at the close."""
    if c["market"] == "side":
        r = (g["pts_h"] - g["pts_a"]) - g["margin"]          # home covers when the home margin beats the expected margin
        r = r if c["side"] == "home" else -r
    elif c["market"] == "total":
        r = (g["pts_h"] + g["pts_a"]) - g["total"]
        r = r if c["side"] == "over" else -r
    else:
        who, side = c["side"].split("_")
        r = g[f"pts_{who}"] - g[f"imp_{who}"]
        r = r if side == "over" else -r
    return (r > 0) - (r < 0)


# ---------------------------------------------------------------- variants and the report

def variants(sport: str) -> dict[str, dict]:
    live = {**LIVE, "clear_checks": False, "one_per_game": True}
    return {
        "live rule": live,
        "live, every CHECK cleared": {**live, "clear_checks": True},
        "weights fitted on the season before": {**live, "weights": "fitted"},
        "live, minimum edge 5%": {**live, "min_edge": {k: 0.05 for k in LIVE["min_edge"]}},
        "live, sides only": {**live, "markets": ("side",)},
        "live, game totals only": {**live, "markets": ("total",)},
        "live, team totals only": {**live, "markets": ("team_total",)},
        "live, no team totals": {**live, "markets": ("side", "total")},
    }


def record(res: list[dict]) -> dict:
    w = sum(c["result"] > 0 for c in res)
    l = sum(c["result"] < 0 for c in res)
    p = len(res) - w - l
    n = w + l
    rate = w / n if n else None
    units = w * WIN_UNITS - l
    luck = 1.96 * math.sqrt(NEED * (1 - NEED) / n) if n else None      # 95% range of a coin at break-even
    z = (rate - NEED) / math.sqrt(NEED * (1 - NEED) / n) if n else None
    return {"w": w, "l": l, "p": p, "n": n, "rate": rate, "units": units, "roi": units / len(res) if res else None, "luck": luck, "z": z}


def run(sport: str) -> dict:
    games = walk_forward(sport)
    seasons = sorted({g["season"] for g in games})
    lands = {s: landings(sport, s) for s in seasons}
    vs = variants(sport)
    out = {"sport": sport, "seasons": seasons, "games": len(games), "variants": {}, "by_market": {}}
    per = {}
    for name, rule in vs.items():
        by_season = {s: [] for s in seasons}
        for g in games:
            by_season[g["season"]] += [{**c, "season": g["season"], "id": g["id"]} for c in picks_for(g, sport, rule, lands[g["season"]])]
        per[name] = by_season
        allp = [c for s in seasons for c in by_season[s]]
        out["variants"][name] = {"pooled": record(allp), "seasons": {s: record(by_season[s]) for s in seasons},
                                 "markets": {m: record([c for c in allp if c["market"] == m]) for m in ("side", "total", "team_total")}}
    # honest selection: for each season, the variant with the best units on EARLIER replay seasons, scored on this season
    chosen = []
    for i, s in enumerate(seasons):
        if i == 0:
            continue
        best = max(vs, key=lambda n: sum(record(per[n][t])["units"] / max(1, len(per[n][t])) for t in seasons[:i]))
        chosen.append({"season": s, "variant": best, **record(per[best][s])})
    pooled_sel = [c for row in chosen for c in per[row["variant"]][row["season"]]]
    out["selected_on_earlier_seasons"] = {"by_season": chosen, "pooled": record(pooled_sel)}
    out["fitted_weights"] = {s: next(g["fitted"] for g in games if g["season"] == s) for s in seasons}
    out["variants_tried"] = len(vs)
    return out


def fmt(r: dict) -> str:
    if not r["n"]:
        return "no picks"
    return (f"{r['w']}-{r['l']}-{r['p']}  {r['rate']:.1%} (break-even 52.4%, luck range ±{r['luck']:.1%})  "
            f"{r['units']:+.1f} units, {r['roi']:+.1%} a bet")


def main(argv: list[str]) -> int:
    sports = [a for a in argv if a in ("NFL", "NBA", "College")] or ["NFL", "College", "NBA"]
    dump = argv[argv.index("--json") + 1] if "--json" in argv else None
    allres = {}
    for sp in sports:
        res = run(sp)
        allres[sp] = res
        print(f"\n## {sp}: {res['games']} games, test seasons {res['seasons'][0]}-{res['seasons'][-1]}, {res['variants_tried']} variants")
        print("weights the data chose (fitted on the season before each test season):",
              {s: {k: round(v, 2) for k, v in w.items()} for s, w in res["fitted_weights"].items()})
        for name, v in res["variants"].items():
            print(f"  {name:38} {fmt(v['pooled'])}")
        live = res["variants"]["live rule"]
        print("  live rule by season:")
        for s, r in live["seasons"].items():
            print(f"    {s}: {fmt(r)}")
        print("  live rule by market:")
        for m, r in live["markets"].items():
            print(f"    {m:10}: {fmt(r)}")
        sel = res["selected_on_earlier_seasons"]
        print("  variant chosen on earlier seasons, scored on the next:", [(x["season"], x["variant"]) for x in sel["by_season"]])
        print(f"    pooled: {fmt(sel['pooled'])}")
    if dump:
        json.dump(allres, open(dump, "w"), indent=1, default=str)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
