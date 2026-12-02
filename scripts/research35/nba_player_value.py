"""Research 35: what each NBA player is worth to the market (research 34's method, applied to the NBA).

Data: ESPN box scores with closing spread and total (engine.models.nba_data, 2023-24 to now), ESPN BET openers (data.nosync/raw/espn_nba/odds).

Settings declared before looking (not searched):
  * a "regular" = averaged 25+ minutes in the games he played for this team this season, over 5+ games;
  * "out" = a regular who did not play in this game and is still the team's (he has a box row for this game, or appears for the team
    again later this season: this drops traded players; it also drops players who never return this season, a stated limit);
  * impact per minute from EARLIER games only, this season and last: (points + 0.5 rebounds + assists - turnovers - 0.5 x (shots + 0.44
    free throws)) per minute, shrunk with 400 minutes at the replacement level (the average of players under 15 minutes a game);
  * value V = (impact - replacement) x his minutes a game (points-like scale);
  * market ratings per season: ridge on closing spreads of "clean" games (no regular out on either side), home edge, like research 21/34;
  * train seasons 2023-24 and 2024-25; test seasons 2025-26 and 2026-27 so far.

Game-level fit, so both teams' absences count: residual (home spread from ratings) = -[a x (count out, home - away) + b x (sum V, home -
away)]. The flat model uses the count only. Same for the total, with the sum over both teams.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

sys.path.insert(0, "src")
from engine.models import nba_data  # noqa: E402
from engine.models.college_qb import _ratings  # noqa: E402
from engine.models.script import _solve  # noqa: E402

REG_MIN, REG_GAMES = 25.0, 5
K_MIN = 400.0
TRAIN, TEST = (2024, 2025), (2026, 2027)
ODDS = Path("data.nosync/raw/espn_nba/odds")


def impact(p: dict) -> float:
    return p.get("pts", 0) + 0.5 * p.get("reb", 0) + p.get("ast", 0) - p.get("tov", 0) - 0.5 * (p.get("fga", 0) + 0.44 * p.get("fta", 0))


def se(v):
    m = mean(v)
    return (sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v)) ** 0.5


def build():
    games = [g for g in nba_data.load() if g.get("players")]
    # future appearances per (season, team, player), for the "still the team's" rule
    seen_after = defaultdict(list)
    for i, g in enumerate(games):
        for p in g["players"]:
            seen_after[(g["season"], p["team"], p["id"])].append(i)
    prod = defaultdict(lambda: [0.0, 0.0])           # (player, season) -> minutes, impact (all teams)
    team_min = defaultdict(lambda: defaultdict(lambda: [0, 0.0]))   # (season, team) -> player -> [games played, minutes]
    names = {}
    repl_pool = defaultdict(lambda: [0.0, 0.0])      # season -> minutes, impact of players under 15 minutes a game (running)
    rows = []
    for i, g in enumerate(games):
        s = g["season"]
        info = {}
        rp = repl_pool[s] if repl_pool[s][0] > 2000 else repl_pool[s - 1]
        repl = rp[1] / rp[0] if rp[0] else -0.1
        for team in (g["home"], g["away"]):
            played = {p["id"] for p in g["players"] if p["team"] == team and p.get("min", 0) > 0}
            listed = {p["id"] for p in g["players"] if p["team"] == team}
            outs = []
            for pid, (gp, mins) in team_min[(s, team)].items():
                if gp < REG_GAMES or mins / gp < REG_MIN or pid in played:
                    continue
                later = [j for j in seen_after[(s, team, pid)] if j > i]
                if pid not in listed and not later:
                    continue
                m, e = prod[(pid, s)][0] + prod[(pid, s - 1)][0], prod[(pid, s)][1] + prod[(pid, s - 1)][1]
                rate = (e + K_MIN * repl) / (m + K_MIN)
                outs.append({"id": pid, "name": names.get(pid), "mpg": mins / gp, "V": (rate - repl) * mins / gp})
            info[team] = outs
        rows.append((g, info))
        for p in g["players"]:
            names[p["id"]] = p["name"]
            if p.get("min", 0) > 0:
                prod[(p["id"], s)][0] += p["min"]
                prod[(p["id"], s)][1] += impact(p)
                tm = team_min[(s, p["team"])][p["id"]]
                tm[0] += 1
                tm[1] += p["min"]
        for p in g["players"]:
            if p.get("min", 0) > 0:
                tm = team_min[(s, p["team"])][p["id"]]
                if tm[1] / tm[0] < 15:
                    repl_pool[s][0] += p["min"]
                    repl_pool[s][1] += impact(p)
    return rows


def opener(event_id: str):
    p = ODDS / f"odds_NBA_{event_id}.json"
    if not p.exists():
        return None
    for it in json.loads(p.read_text()).get("items") or []:
        if (it.get("provider") or {}).get("name") != "ESPN BET":
            continue
        h = it.get("homeTeamOdds") or {}
        try:
            o = float(h["open"]["pointSpread"]["american"])
            c = float(h["close"]["pointSpread"]["american"])
            ot, ct = float(it["open"]["total"]["american"]), float(it["close"]["total"]["american"])
            return o, c, ot, ct
        except (KeyError, TypeError, ValueError):
            return None
    return None


def lstsq(X, y):
    k = len(X[0])
    A = [[sum(x[i] * x[j] for x in X) for j in range(k)] for i in range(k)]
    b = [sum(x[i] * t for x, t in zip(X, y)) for i in range(k)]
    return _solve(A, b)


def main():
    rows = build()
    games = []
    for s in sorted({g["season"] for g, _ in rows}):
        sg = [(g, i) for g, i in rows if g["season"] == s and g.get("home_spread") is not None and g.get("total") is not None]
        clean = [(g["home"], g["away"], -g["home_spread"], False) for g, i in sg if not i[g["home"]] and not i[g["away"]]]
        if len(clean) < 150:
            continue
        rat, hfa = _ratings(clean, lam=2.0)
        # totals ratings: total = mu + o_h + o_a (+ allowing), on clean games
        teams = sorted({t for g, _ in sg for t in (g["home"], g["away"])})
        ix = {t: n for n, t in enumerate(teams)}
        n = len(teams)
        X, Y = [], []
        for g, i in sg:
            if not i[g["home"]] and not i[g["away"]]:
                x = [0.0] * (2 * n + 1)
                x[ix[g["home"]]] += 1; x[ix[g["away"]]] += 1; x[n + ix[g["home"]]] += 1; x[n + ix[g["away"]]] += 1; x[-1] = 1
                X.append(x); Y.append(g["total"])
        A = [[sum(x[a] * x[b] for x in X) + (3.0 if a == b and a < 2 * n else 0.0) for b in range(2 * n + 1)] for a in range(2 * n + 1)]
        bb = [sum(x[a] * t for x, t in zip(X, Y)) for a in range(2 * n + 1)]
        beta = _solve(A, bb)
        for g, i in sg:
            h, a = g["home"], g["away"]
            if h not in rat or a not in rat:
                continue
            exp_m = rat[h] - rat[a] + hfa
            exp_t = beta[ix[h]] + beta[ix[a]] + beta[n + ix[h]] + beta[n + ix[a]] + beta[-1]
            oh, oa = i[h], i[a]
            if not oh and not oa:
                continue
            games.append({"season": s, "event_id": g["event_id"], "resid_m": -g["home_spread"] - exp_m, "resid_t": g["total"] - exp_t,
                          "kh": len(oh), "ka": len(oa), "vh": sum(o["V"] for o in oh), "va": sum(o["V"] for o in oa),
                          "outs": [(o["name"], round(o["V"], 1), round(o["mpg"], 1)) for o in oh + oa]})
    out = {"team_games_with_outs": sum(x["kh"] > 0 for x in games) + sum(x["ka"] > 0 for x in games),
           "players_out": sum(x["kh"] + x["ka"] for x in games), "games": len(games),
           "by_season": {s: sum(1 for x in games if x["season"] == s) for s in (2024, 2025, 2026, 2027)}}
    tr = [x for x in games if x["season"] in TRAIN]
    te = [x for x in games if x["season"] in TEST]
    # spread: resid_m (home margin, market minus ratings) = -(a*(kh-ka) + b*(vh-va))
    flat = lstsq([[-(x["kh"] - x["ka"])] for x in tr], [x["resid_m"] for x in tr])
    per = lstsq([[-(x["kh"] - x["ka"]), -(x["vh"] - x["va"])] for x in tr], [x["resid_m"] for x in tr])
    pv = lstsq([[-(x["vh"] - x["va"])] for x in tr], [x["resid_m"] for x in tr])
    ef = [abs(x["resid_m"] + flat[0] * (x["kh"] - x["ka"])) for x in te]
    ep = [abs(x["resid_m"] + per[0] * (x["kh"] - x["ka"]) + per[1] * (x["vh"] - x["va"])) for x in te]
    e0 = [abs(x["resid_m"]) for x in te]
    d = [a - b for a, b in zip(ef, ep)]
    out["spread"] = {"flat_points_per_player": round(flat[0], 2), "per_player": {"a": round(per[0], 2), "b": round(per[1], 3)},
                     "value_only_b": round(pv[0], 3), "test_games": len(te), "test_mae_none": round(mean(e0), 2),
                     "test_mae_flat": round(mean(ef), 2), "test_mae_per_player": round(mean(ep), 2),
                     "gain": round(mean(d), 3), "gain_se": round(se(d), 3)}
    # single absence on one side only: the discount in the team's points, by value quarter (all seasons, descriptive)
    single = [(x["vh"] if x["kh"] else x["va"], (-x["resid_m"]) if x["kh"] else x["resid_m"]) for x in games
              if (x["kh"] == 1 and x["ka"] == 0) or (x["ka"] == 1 and x["kh"] == 0)]
    single.sort()
    q = len(single) // 4
    out["single_absence"] = {"n": len(single), "mean_discount": round(mean(v for _, v in single), 2), "se": round(se([v for _, v in single]), 2),
                             "by_value_quarter": [(round(mean(a for a, _ in c), 1), round(mean(b for _, b in c), 2), round(se([b for _, b in c]), 2), len(c))
                                                  for c in (single[:q], single[q:2 * q], single[2 * q:3 * q], single[3 * q:])]}
    # does summing overstate? multi-absence team-games: compare per-player prediction to actual by count
    multi = defaultdict(list)
    for x in te:
        for k, v, sgn in ((x["kh"], x["vh"], -1), (x["ka"], x["va"], 1)):
            if k and not (x["kh"] and x["ka"]):
                multi[min(k, 3)].append(sgn * x["resid_m"] - (per[0] * k + per[1] * v))   # actual discount minus predicted
    out["sum_check_test"] = {k: (len(v), round(mean(v), 2), round(se(v), 2) if len(v) > 2 else None) for k, v in sorted(multi.items())}
    # totals: resid_t = -(c*(kh+ka) + d*(vh+va))
    tflat = lstsq([[-(x["kh"] + x["ka"])] for x in tr], [x["resid_t"] for x in tr])
    tper = lstsq([[-(x["kh"] + x["ka"]), -(x["vh"] + x["va"])] for x in tr], [x["resid_t"] for x in tr])
    tf = [abs(x["resid_t"] + tflat[0] * (x["kh"] + x["ka"])) for x in te]
    tp = [abs(x["resid_t"] + tper[0] * (x["kh"] + x["ka"]) + tper[1] * (x["vh"] + x["va"])) for x in te]
    t0 = [abs(x["resid_t"]) for x in te]
    td = [a - b for a, b in zip(tf, tp)]
    out["total"] = {"flat_points_per_player": round(tflat[0], 2), "per_player": {"c": round(tper[0], 2), "d": round(tper[1], 3)},
                    "test_mae_none": round(mean(t0), 2), "test_mae_flat": round(mean(tf), 2), "test_mae_per_player": round(mean(tp), 2),
                    "gain": round(mean(td), 3), "gain_se": round(se(td), 3)}
    # timing: games with exactly one side missing players; opener to close move in that team's direction
    tim = []
    for x in games:
        if (x["kh"] > 0) == (x["ka"] > 0):
            continue
        o = opener(x["event_id"])
        if not o:
            continue
        sgn = 1 if x["kh"] else -1                     # home spread rising = home worse
        tim.append(((o[1] - o[0]) * sgn, x["vh"] if x["kh"] else x["va"]))
    out["open_to_close_worse_points"] = {"n": len(tim), "mean": round(mean(m for m, _ in tim), 2), "se": round(se([m for m, _ in tim]), 2)}
    big = [m for m, v in tim if v >= 4]
    if len(big) > 2:
        out["open_to_close_value_4plus"] = {"n": len(big), "mean": round(mean(big), 2), "se": round(se(big), 2)}
    print(json.dumps(out, indent=1))
    return games, per, tper


if __name__ == "__main__":
    main()
