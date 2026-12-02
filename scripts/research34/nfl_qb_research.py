"""Research 34 draft: what an NFL starting quarterback is worth to the market, and can we predict it per quarterback.

A. Market discount (like research 21): per season, ridge team ratings on closing spreads of games where both teams' established starters
   started; in a starter-out game, how far the close sits from those ratings, in the starter's team's points (positive = market charged).
B. Per-quarterback prediction, honest: V = (established starter's EPA per dropback - actual starter's EPA per dropback) x the team's
   dropbacks per game, every input from EARLIER games only, shrunk toward a backup-level prior. Fit discount = a + b*V on 2016-2022,
   judged on 2023-2026 against the flat average (one size for every quarterback, what the engine's flag does now).
C. Timing (2023+, ESPN BET openers): how much of the discount was in the opener vs moved after it.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from statistics import mean, median

import duckdb

sys.path.insert(0, "src")
from engine import config  # noqa: E402
from engine.models import openers  # noqa: E402
from engine.models.college_qb import _ratings  # noqa: E402

RAW = config.DATA / "raw" / "nflverse"
GAMES = config.DATA / "raw" / "nflverse_games.csv"
SHARE, MIN_PRIOR = 0.6, 2
K, PRIOR = 250.0, -0.10          # shrink: 250 dropbacks at a backup-level EPA per dropback (declared before looking; not searched)
TRAIN, TEST = range(2016, 2023), range(2023, 2027)


def qb_dropbacks():
    con = duckdb.connect()
    files = ",".join(f"'{RAW}/pbp_{y}.parquet'" for y in range(2015, 2027))
    rows = con.sql(f"""SELECT game_id, posteam, coalesce(passer_player_id, rusher_player_id) AS qb, count(*)::DOUBLE, sum(epa)
                       FROM read_parquet([{files}], union_by_name=true)
                       WHERE qb_dropback = 1 AND epa IS NOT NULL AND posteam IS NOT NULL GROUP BY ALL""").fetchall()
    by_game = defaultdict(list)
    for g, t, q, n, e in rows:
        by_game[g].append((t, q, n, e))
    return by_game


def build():
    by_game = qb_dropbacks()
    games = [r for r in csv.DictReader(open(GAMES)) if 2015 <= int(r["season"]) <= 2026 and r["result"] not in ("", None) and r["spread_line"]]
    games.sort(key=lambda r: (r["gameday"], r["gametime"] or "", r["game_id"]))
    qs = defaultdict(lambda: [0.0, 0.0])               # (qb, season) -> dropbacks, epa
    starts = defaultdict(lambda: defaultdict(int))     # (season, team) -> qb -> starts
    ngames = defaultdict(int)
    tdb = defaultdict(list)
    last_start = {}                                    # (season, team) -> qb who started the previous game
    names = {}
    tagged = []

    def quality(q, s):
        n = qs[(q, s)][0] + qs[(q, s - 1)][0]
        e = qs[(q, s)][1] + qs[(q, s - 1)][1]
        return (e + K * PRIOR) / (n + K), n

    for r in games:
        s = int(r["season"])
        info = {}
        for side, team in (("home", r["home_team"]), ("away", r["away_team"])):
            q = r[f"{side}_qb_id"]
            names[q] = r[f"{side}_qb_name"]
            st = starts[(s, team)]
            tot = sum(st.values())
            est = max(st, key=st.get) if st else None
            clear = est is not None and ngames[(s, team)] >= MIN_PRIOR and st[est] >= SHARE * tot
            out = bool(clear and q and q != est)
            db = mean(tdb[(s, team)][-8:]) if tdb[(s, team)] else (mean(tdb[(s - 1, team)]) if tdb[(s - 1, team)] else 37.0)
            qe, ne = quality(est, s) if est else (None, 0)
            qa, na = quality(q, s)
            info[side] = {"team": team, "clear": clear, "out": out, "est": est, "qb": q, "qe": qe, "ne": ne, "qa": qa, "na": na, "db": db,
                          "V": (qe - qa) * db if out else 0.0, "prev": last_start.get((s, team))}
        tagged.append((r, info))
        for side, team in (("home", r["home_team"]), ("away", r["away_team"])):
            starts[(s, team)][r[f"{side}_qb_id"]] += 1
            ngames[(s, team)] += 1
            last_start[(s, team)] = r[f"{side}_qb_id"]
        for t, q, n, e in by_game.get(r["game_id"], []):
            if q:
                qs[(q, s)][0] += n
                qs[(q, s)][1] += e
        tot = defaultdict(float)
        for t, q, n, e in by_game.get(r["game_id"], []):
            tot[t] += n
        for t, n in tot.items():
            tdb[(s, t)].append(n)

    rows = []
    for s in range(2016, 2027):
        sg = [(r, i) for r, i in tagged if int(r["season"]) == s]
        clean = [(r["home_team"], r["away_team"], float(r["spread_line"]), r["location"] == "Neutral")
                 for r, i in sg if i["home"]["clear"] and i["away"]["clear"] and not i["home"]["out"] and not i["away"]["out"]]
        rat, hfa = _ratings(clean, lam=2.0)
        for r, i in sg:
            h, a = r["home_team"], r["away_team"]
            if h not in rat or a not in rat or (i["home"]["out"] and i["away"]["out"]):
                continue
            exp = rat[h] - rat[a] + (0 if r["location"] == "Neutral" else hfa)
            resid = float(r["spread_line"]) - exp
            for side, sign in (("home", 1), ("away", -1)):
                x = i[side]
                if x["out"]:
                    rows.append({"season": s, "week": int(r["week"]), "game": r["game_id"], "team": x["team"], "espn": r["espn"], "sign": sign,
                                 "starter": names.get(x["est"]), "backup": names.get(x["qb"]), "disc": -sign * resid, "V": x["V"],
                                 "qe": x["qe"], "qa": x["qa"], "na": x["na"], "ne": x["ne"],
                                 "fresh": x["prev"] == x["est"]})   # the starter started the team's previous game: news this week
    return rows, tagged, names, qs


def fit(xs, ys):
    mx, my = mean(xs), mean(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b


def mae(p, y):
    return mean(abs(a - b) for a, b in zip(p, y))


def se(v):
    m = mean(v)
    return (sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v)) ** 0.5


def main():
    rows, tagged, names, qs = build()
    out = {"n": len(rows)}
    allD = [x["disc"] for x in rows]
    out["discount_all"] = {"mean": round(mean(allD), 2), "median": round(median(allD), 2), "se": round(se(allD), 2)}
    out["by_season"] = {s: (len([x for x in rows if x["season"] == s]), round(mean(x["disc"] for x in rows if x["season"] == s), 2))
                        for s in range(2016, 2027) if any(x["season"] == s for x in rows)}
    tr = [x for x in rows if x["season"] in TRAIN]
    te = [x for x in rows if x["season"] in TEST]
    a, b = fit([x["V"] for x in tr], [x["disc"] for x in tr])
    flat = mean(x["disc"] for x in tr)
    yt = [x["disc"] for x in te]
    out["model"] = {"a": round(a, 2), "b": round(b, 3), "train_n": len(tr), "test_n": len(te),
                    "test_mae_flat": round(mae([flat] * len(te), yt), 2), "test_mae_perqb": round(mae([a + b * x["V"] for x in te], yt), 2),
                    "test_mae_V_raw": round(mae([x["V"] for x in te], yt), 2), "flat": round(flat, 2)}
    # paired difference with its standard error
    d = [abs(flat - y) - abs(a + b * x["V"] - y) for x, y in zip(te, yt)]
    out["model"]["gain_points"] = round(mean(d), 2)
    out["model"]["gain_se"] = round(se(d), 2)
    # quintiles of V on the test seasons: does the market charge more for a bigger gap?
    te_sorted = sorted(te, key=lambda x: x["V"])
    q = len(te_sorted) // 4
    out["test_by_V_quarter"] = [{"V_mean": round(mean(x["V"] for x in chunk), 1), "disc": round(mean(x["disc"] for x in chunk), 1),
                                 "se": round(se([x["disc"] for x in chunk]), 1), "n": len(chunk)}
                                for chunk in (te_sorted[:q], te_sorted[q:2 * q], te_sorted[2 * q:3 * q], te_sorted[3 * q:])]
    out["fresh_vs_not"] = {k: (len(v), round(mean(x["disc"] for x in v), 2)) for k, v in
                           (("starter played last game", [x for x in rows if x["fresh"]]), ("starter already out", [x for x in rows if not x["fresh"]]))}
    # C. timing on 2023+ with ESPN BET openers
    tim = []
    for x in rows:
        if x["season"] < 2023 or not x["espn"]:
            continue
        l = openers.nfl_lines(x["espn"])
        if not l or l[0] is None or l[1] is None:
            continue
        os_, cs = l[0], l[1]                       # home spread, negative = home favored
        tim.append((x, (cs - os_) * x["sign"]))   # points the team got worse, open to close (home spread rising = home worse)
    for k, sel in (("all", lambda x: True), ("starter played last game", lambda x: x["fresh"]), ("starter already out", lambda x: not x["fresh"])):
        v = [m for x, m in tim if sel(x)]
        if v:
            out.setdefault("open_to_close_worse_points", {})[k] = {"n": len(v), "mean": round(mean(v), 2), "se": round(se(v), 2) if len(v) > 2 else None}
    out["examples"] = sorted(({k: (round(v, 2) if isinstance(v, float) else v) for k, v in x.items() if k in ("season", "week", "team", "starter", "backup", "disc", "V")}
                              for x in te), key=lambda z: -z["V"])[:12]
    print(json.dumps(out, indent=1, default=str))
    return rows, a, b, qs, names, tagged


if __name__ == "__main__":
    main()
