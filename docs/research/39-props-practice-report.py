"""Research 39: does practice-report news on a teammate (and his recent share) make the props model more accurate?

Pregame world, held-out seasons. For each team-game the model only knows the injury report (report status + last practice),
not who actually played. Variants:
  live_now : regulars listed Out/Doubtful count as out (today's live rule), vacated share = season-long share
  q_prac   : + Questionable regulars count as out with weight = earlier seasons' miss rate for their last practice (DNP/LP/FP)
  recent   : live_now, but an out player's vacated share = max(season-long, last two games)
  both     : q_prac + recent
`r` (how much vacated share transfers) is fitted on earlier seasons with hindsight absences (as the live model does),
per share mode. Scored on the actual stat: median absolute error and Brier at three lines around the base median.
"""
from __future__ import annotations
import math, sys
from collections import defaultdict
from itertools import groupby
import duckdb
from engine.models import props as P, props_news as N

LAST = 2025
HIND = "any" if "--hind-any" in sys.argv else "reported"
TEST = range(2021, LAST + 1)
STATS = ("carries", "rushing_yards", "receptions", "receiving_yards")
GROUP = {"RB": ("RB", "FB"), "FB": ("RB", "FB"), "WR": ("WR", "TE"), "TE": ("WR", "TE"), "QB": ("QB",), "K": ("K",)}
BUCKET = {"Did Not Participate In Practice": "DNP", "Limited Participation in Practice": "LP", "Full Participation in Practice": "FP"}


def vacated(regs, out_w, hist, season, mode, pos_of=None, pos=None):
    total, gone, named = defaultdict(float), defaultdict(float), []
    for p in regs:
        if pos is not None and pos_of.get(p) not in GROUP[pos]:
            continue
        ls = N.long_share(hist.get(p, []), season)
        if ls is None:
            continue
        rs = N.recent_share(hist.get(p, [])) if mode == "recent" else None
        w = out_w.get(p, 0.0)
        for u, k in N.SHARE_KEY.items():
            s = ls[k]
            if w > 0 and rs is not None:
                s = max(s, rs[k])
            if s < N.REGULAR_MIN_SHARE or (w > 0 and s < N.OUT_MIN_SHARE):
                continue
            total[u] += s
            if w > 0 and s >= N.OUT_MIN_SHARE:
                gone[u] += s * w
    return {u: (min(1.5, gone[u] / max(0.05, total[u] - gone[u])) if gone[u] > 0 else 0.0) for u in N.SHARE_KEY}


def main():
    rows = P.load_rows(LAST)
    inj_files = [str(P.injuries_file(y, False)) for y in range(P.FIRST_SEASON, LAST + 1)]
    rep = defaultdict(dict)    # (season, week, team) -> pid -> (status, practice bucket)
    for gid, s, w, t, st, pr in duckdb.connect().execute(f"""SELECT gsis_id, CAST(season AS INT), CAST(week AS INT), team, report_status, practice_status
            FROM read_parquet({inj_files!r}, union_by_name=true) WHERE gsis_id IS NOT NULL AND report_status IS NOT NULL""").fetchall():
        rep[(s, w, t)][gid] = (st, BUCKET.get(pr, "none"))
    # pass 1: miss rates of Questionable regulars by last practice, per season
    hist = defaultdict(list); teams = N.TeamState(); pos_of = {}
    qcount = defaultdict(lambda: [0, 0])     # (season, bucket) -> [listed, missed]
    games = []
    for _, grp in groupby(rows, key=lambda r: (r["game_id"], r["team"])):
        grp = list(grp)
        team, season, week = grp[0]["team"], grp[0]["season"], grp[0]["week"]
        played = {r["player_id"] for r in grp}
        regs = teams.regulars(team)
        r_ = rep.get((season, week, team), {})
        for p in regs:
            st = r_.get(p)
            if st and st[0] == "Questionable":
                qcount[(season, st[1])][0] += 1
                qcount[(season, st[1])][1] += p not in played
        if HIND == "any":
            hind = {p: 1.0 for p in (regs - played) | {p for p in regs if r_.get(p, ("",))[0] in ("Out", "Doubtful")}}
        else:          # only absences on the injury report: a healthy scratch or a cut player moves nothing
            hind = {p: 1.0 for p in ((regs - played) & set(r_)) | {p for p in regs if r_.get(p, ("",))[0] in ("Out", "Doubtful")}}
        live = {p: 1.0 for p in regs if r_.get(p, ("",))[0] in ("Out", "Doubtful")}
        qs = {p: r_[p][1] for p in regs if r_.get(p, ("",))[0] == "Questionable"}
        for r in grp:
            pos_of[r["player_id"]] = r["position"]
        b = {m: vacated(regs, hind, hist, season, m) for m in ("long", "recent")}
        hind_any = {p: 1.0 for p in (regs - played) | {p for p in regs if r_.get(p, ("",))[0] in ("Out", "Doubtful")}}
        b["any"] = vacated(regs, hind_any, hist, season, "long")
        lv = {m: vacated(regs, live, hist, season, m) for m in ("long", "recent")}
        bp = {pp: vacated(regs, hind, hist, season, "recent", pos_of, pp) for pp in ("RB", "WR")}
        lvp = {pp: vacated(regs, live, hist, season, "recent", pos_of, pp) for pp in ("RB", "WR")}
        for r in grp:
            h = hist[r["player_id"]]
            pg = "RB" if r["position"] in ("RB", "FB") else "WR" if r["position"] in ("WR", "TE") else None
            hbp = dict(b); lvd = dict(lv); lvd["any"] = lv["long"]
            hbp["pos"] = bp[pg] if pg else {u: 0.0 for u in N.SHARE_KEY}
            lvd["pos"] = lvp[pg] if pg else {u: 0.0 for u in N.SHARE_KEY}
            rec = {"row": r, "by_decay": {}, "hb": hbp, "lv": lvd, "pg": pg, "pos_of": pos_of, "qs": qs, "regs": regs, "live": live,
                   "role": N.features(r["player_id"], hist, season, {}, bool(r.get("questionable")))}
            for d in P.DECAYS:
                got = P._weighted(h, season, d)
                if got:
                    rec["by_decay"][d] = got
            if rec["by_decay"]:
                rec["hist_snapshot"] = None
                games.append(rec)
        # q_prac boosts need the miss rates of earlier seasons: computed after pass 1 using a snapshot of hist
        if qs:
            for r in grp:
                pass
        for r in grp:
            hist[r["player_id"]].append(P._hist_entry(r))
        teams.record(team, played)
        if qs:
            snap = {p: list(hist[p][:-1]) if p in played else list(hist[p]) for p in regs}
            for rec in games[-len(grp):]:
                if rec["row"]["game_id"] == grp[0]["game_id"]:
                    rec["hist_snapshot"] = snap
    print("Questionable regulars: share who did not play, by last practice")
    for bkt in ("DNP", "LP", "FP", "none"):
        n = sum(v[0] for (s, b_), v in qcount.items() if b_ == bkt); m = sum(v[1] for (s, b_), v in qcount.items() if b_ == bkt)
        if n:
            print(f"  {bkt:4s} {m}/{n} = {m/n:.0%}")

    def miss_rate(season, bkt):
        n = sum(v[0] for (s, b_), v in qcount.items() if b_ == bkt and s < season)
        m = sum(v[1] for (s, b_), v in qcount.items() if b_ == bkt and s < season)
        return m / n if n >= 30 else 0.0

    def news(rec, variant, mode_boost):
        return {"B": mode_boost, "R": rec["role"]["R"], "q": rec["role"]["q"]}

    out = {}
    paired = defaultdict(list)
    for stat in STATS:
        kind = P.KIND[stat]
        sc = defaultdict(lambda: {"n": 0, "mae": 0.0, "brier": 0.0, "nb": 0})
        for season in TEST:
            train = [r for r in games if P.FIRST_SEASON < r["row"]["season"] < season]
            test = [r for r in games if r["row"]["season"] == season]
            d, a = P.fit_stat(train, stat)
            pool = [r for r in train if d in r["by_decay"] and P.ROLE[stat](r["by_decay"][d][0])]
            par, dist = {}, {}
            for m in ("long", "recent", "pos", "any"):
                par[m] = N.fit([(P._proj_one(r, stat, d, a), news(r, None, r["hb"][m]), float(r["row"][stat])) for r in pool], stat)
                dist[m] = P.Distribution([(P._proj_one(r, stat, d, a) * N.factor(news(r, None, r["hb"][m]), stat, par[m]), float(r["row"][stat]))
                                          for r in pool], kind)
            print(stat, season, {m: par[m] for m in par}, file=sys.stderr)
            base_dist = P.Distribution([(P._proj_one(r, stat, d, a), float(r["row"][stat])) for r in pool], kind)
            for r in test:
                if d not in r["by_decay"] or not P.ROLE[stat](r["by_decay"][d][0]):
                    continue
                base = P._proj_one(r, stat, d, a)
                boosts = {"live_now": ("long", r["lv"]["long"]), "recent": ("recent", r["lv"]["recent"]), "pos": ("pos", r["lv"]["pos"]), "production": ("any", r["lv"]["long"])}
                if r["qs"] and r["hist_snapshot"] is not None:
                    w = dict(r["live"])
                    for p, bkt in r["qs"].items():
                        w[p] = miss_rate(season, bkt)
                    for m, name in (("long", "q_prac"), ("recent", "both")):
                        boosts[name] = (m, vacated(r["regs"], w, r["hist_snapshot"], season, m))
                    boosts["pos+q_prac"] = ("pos", vacated(r["regs"], w, r["hist_snapshot"], season, "recent", r["pos_of"], r["pg"])
                                            if r["pg"] else {u: 0.0 for u in N.SHARE_KEY})
                else:
                    boosts["q_prac"], boosts["both"], boosts["pos+q_prac"] = boosts["live_now"], boosts["recent"], boosts["pos"]
                projs = {k: (m, base * N.factor(news(r, k, bb), stat, par[m])) for k, (m, bb) in boosts.items()}
                differs = len({round(p, 3) for _, p in projs.values()}) > 1
                actual = float(r["row"][stat])
                med = base_dist.median(base)
                step = 0.5 if kind == "count" else max(5.0, round(med * 0.15))
                lines = [math.floor(x) + 0.5 for x in (med - step, med, med + step)]
                per = {}
                for k, (m, proj) in projs.items():
                    per[k] = sum((dist[m].p_over(proj, ln) - (actual > ln)) ** 2 for ln in lines) / 3
                for k in per:
                    paired[(stat, season, k)].append(per[k] - per["production"])
                for k, (m, proj) in projs.items():
                    for key in ([k] + ([k + " (games where they differ)"] if differs else [])):
                        s = sc[key]; s["n"] += 1; s["mae"] += abs(actual - dist[m].median(proj))
                        for ln in lines:
                            s["brier"] += (dist[m].p_over(proj, ln) - (actual > ln)) ** 2; s["nb"] += 1
        out[stat] = sc
        print(f"\n{stat}")
        for k in sorted(sc):
            s = sc[k]
            print(f"  {k:40s} n={s['n']:6d}  error {s['mae']/s['n']:.3f}  Brier {s['brier']/s['nb']:.5f}")
    print("\nPaired Brier change vs the production rule, per season (negative = better; ±2 standard errors)")
    for stat in STATS:
        for k in ("pos+q_prac", "pos", "live_now"):
            cells = []
            for season in TEST:
                d = paired[(stat, season, k)]
                m = sum(d) / len(d); sd = (sum((x - m) ** 2 for x in d) / (len(d) - 1)) ** 0.5
                cells.append(f"{season}: {m*1e4:+.1f}±{2*sd/len(d)**0.5*1e4:.1f}")
            allv = [x for season in TEST for x in paired[(stat, season, k)]]
            m = sum(allv) / len(allv); sd = (sum((x - m) ** 2 for x in allv) / (len(allv) - 1)) ** 0.5
            print(f"  {stat:16s} {k:11s} all {m*1e4:+.1f}±{2*sd/len(allv)**0.5*1e4:.1f}  | " + "  ".join(cells))
    return out


if __name__ == "__main__" and "--diagnose" not in sys.argv:
    main()


def diagnose():
    """Actual / base projection for running backs, by how much same-position carry share was vacated (hindsight)."""
    import builtins
    global main
    rows = P.load_rows(LAST)
    inj_files = [str(P.injuries_file(y, False)) for y in range(P.FIRST_SEASON, LAST + 1)]
    reported = defaultdict(set)
    for gid, s_, w_, t_ in duckdb.connect().execute(f"""SELECT gsis_id, CAST(season AS INT), CAST(week AS INT), team
            FROM read_parquet({inj_files!r}, union_by_name=true) WHERE gsis_id IS NOT NULL AND report_status IS NOT NULL""").fetchall():
        reported[(s_, w_, t_)].add(gid)
    hist = defaultdict(list); teams = N.TeamState(); pos_of = {}
    buckets = defaultdict(lambda: [0, 0.0, 0.0])
    for _, grp in groupby(rows, key=lambda r: (r["game_id"], r["team"])):
        grp = list(grp)
        team, season = grp[0]["team"], grp[0]["season"]
        played = {r["player_id"] for r in grp}
        for r in grp:
            pos_of[r["player_id"]] = r["position"]
        regs = teams.regulars(team)
        rep_ = reported.get((season, grp[0]["week"], team), set())
        inj = {p: 1.0 for p in (regs - played) & rep_}
        other = {p: 1.0 for p in (regs - played) - rep_}
        bi = vacated(regs, inj, hist, season, "recent", pos_of, "RB")["c"]
        bo = vacated(regs, other, hist, season, "recent", pos_of, "RB")["c"]
        bpos = bi if bi > 0 else (bo + 100 if bo > 0 else 0)
        for r in grp:
            if r["position"] not in ("RB", "FB"):
                continue
            got = P._weighted(hist[r["player_id"]], season, 0.85)
            if not got or got[0]["carries"] < 6:
                continue
            k = 0 if bpos == 0 else 4 if bpos >= 100 else 1 if bpos < 0.25 else 2 if bpos < 0.6 else 3
            b = buckets[k]; b[0] += 1; b[1] += got[0]["carries"]; b[2] += r["carries"]
        for r in grp:
            hist[r["player_id"]].append(P._hist_entry(r))
        teams.record(team, played)
    for k, (n, proj, act) in sorted(buckets.items()):
        print(["no RB out", "injured RB out, small (<0.25)", "injured RB out, medium (0.25-0.6)", "injured RB out, large (0.6+)", "RB missing, not on injury report"][k], n, f"projected {proj/n:.1f} carries, got {act/n:.1f} ({act/proj:.2f}x)")


if __name__ == "__main__" and "--diagnose" in sys.argv:
    diagnose()
