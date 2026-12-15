"""Research 42: the pre-registered history tests (M market map, T early-season turnover, E4 totals level, V venue).
Pre-registration: docs/research/42-college-basketball.md (committed 55f1ced before this script was run).
Usage: python3 scripts/research42/tests.py [M|T|E4|V ...]   (run from the repo root; standard library only)"""
import collections, json, glob, math, sys, os
from datetime import timedelta

sys.path.insert(0, os.path.dirname(__file__))
import data as D

SIG_SIDE = 11.3        # spread miss SD (PT close RMS 11.33, CBBD 11.22)
SIG_TOT = 16.8         # total miss SD (CBBD closing totals, 2014-2027)
NEED = 0.024           # win chance a -110 bet must beat the close by
MONTHS = {11: "Nov", 12: "Dec", 1: "Jan", 2: "Feb", 3: "Mar", 4: "Mar"}


def pr(*a):
    print(*a, flush=True)


def prize(moves, sig):
    """Average win chance a bet at the opener gains when it takes the side the line later moved to (the close as the truth).
    This is the most a stale opener could be worth if you always knew the direction, e.g. by reading Pinnacle first."""
    return sum(D.phi(abs(d) / sig) - 0.5 for d in moves) / len(moves) if moves else float("nan")


def fmt_moves(label, moves, sig):
    n = len(moves)
    if not n:
        return f"  {label:28s} n=0"
    a = sum(abs(d) for d in moves) / n
    ge1 = sum(abs(d) >= 1 for d in moves) / n
    ge2 = sum(abs(d) >= 2 for d in moves) / n
    return (f"  {label:28s} n={n:6d}  avg move {a:4.2f} pts  moved 1+: {ge1*100:4.1f}%  2+: {ge2*100:4.1f}%  "
            f"worth {prize(moves, sig)*100:4.2f}% if you knew the direction ({'above' if prize(moves, sig) > NEED else 'below'} 2.4%)")


def pt_with_open(pt):
    # A zero opener on a game whose line is 3+ points is a missing opener in the older files, not a pick'em.
    return [g for g in pt if g["open"] is not None and not (g["open"] == 0 and abs(g["line"]) > 2)]


def test_M(pt, cb):
    pr("\n=== M. Market map: how far CBB lines move from open to close, and how wrong the close is ===")
    cm = D.conf_map(cb)
    po = pt_with_open(pt)
    pr("\nSpreads, Prediction Tracker opener -> late line, 2003-04 to 2025-26:")
    pr(fmt_moves("all", [g["line"] - g["open"] for g in po], SIG_SIDE))
    for era, lo, hi in (("2004-2014", 2004, 2014), ("2015-2026", 2015, 2026)):
        pr(fmt_moves(era, [g["line"] - g["open"] for g in po if lo <= g["season"] <= hi], SIG_SIDE))
    for m in ("Nov", "Dec", "Jan", "Feb", "Mar"):
        pr(fmt_moves(f"month {m}", [g["line"] - g["open"] for g in po if MONTHS.get(g["date"].month) == m], SIG_SIDE))
    for lo, hi in ((0, 5), (5, 10), (10, 20), (20, 99)):
        pr(fmt_moves(f"|line| {lo}-{hi}", [g["line"] - g["open"] for g in po if lo <= abs(g["line"]) < hi], SIG_SIDE))
    tiers = collections.defaultdict(list)
    for g in po:
        if g["season"] >= 2014:
            t = D.game_tier(D.pt_conf(cm, g["season"], g["home"]), D.pt_conf(cm, g["season"], g["away"]), g["season"])
            tiers[t].append(g["line"] - g["open"])
    for t in ("power", "mid", "low"):
        pr(fmt_moves(f"tier {t} (2014-2026)", tiers[t], SIG_SIDE))

    pr("\nThis season and last (CBBD: DraftKings/Bovada/ESPN BET opener -> close), spreads and totals:")
    for season in (2026, 2027):
        sp = [g for g in cb if g["season"] == season and g["open"] is not None and g["line"] is not None]
        to = [g for g in cb if g["season"] == season and g["total_open"] is not None and g["total"] is not None]
        pr(f" season {season - 1}-{str(season)[2:]}:")
        for t in ("power", "mid", "low"):
            pr(fmt_moves(f"spread, {t}", [g["line"] - g["open"] for g in sp if g["tier"] == t], SIG_SIDE))
        for t in ("power", "mid", "low"):
            pr(fmt_moves(f"total, {t}", [g["total"] - g["total_open"] for g in to if g["tier"] == t], SIG_TOT))
        for m in ("Nov", "Dec", "Jan", "Feb", "Mar"):
            x = [g["total"] - g["total_open"] for g in to if MONTHS.get(g["start"].month) == m]
            if x:
                pr(fmt_moves(f"total, {m}", x, SIG_TOT))

    pr("\nHow wrong the close is (RMS miss of the final; lower = sharper), CBBD 2014-2027:")
    for t in ("power", "mid", "low"):
        s = [g["margin"] - g["line"] for g in cb if g["tier"] == t and g["line"] is not None]
        o = [g["total_pts"] - g["total"] for g in cb if g["tier"] == t and g["total"] is not None]
        pr(f"  {t:6s} spread RMS {math.sqrt(sum(x*x for x in s)/len(s)):5.2f} (n={len(s)})   total RMS {math.sqrt(sum(x*x for x in o)/len(o)):5.2f} (n={len(o)})")
    for m in ("Nov", "Dec", "Jan", "Feb", "Mar"):
        s = [g["margin"] - g["line"] for g in cb if MONTHS.get(g["start"].month) == m and g["line"] is not None]
        pr(f"  {m}    spread RMS {math.sqrt(sum(x*x for x in s)/len(s)):5.2f} (n={len(s)})")

    pr("\nBooks disagreeing at the close, this season (Action Network: FanDuel, DraftKings, BetRivers, BetMGM, bet365 vs consensus):")
    names = {"68": "draftkings", "69": "fanduel", "71": "betrivers", "75": "betmgm", "79": "bet365"}
    gaps = collections.defaultdict(list)
    for f in sorted(glob.glob(f"{D.RAW}/an_cbb/*.json")):
        for g in json.load(open(f)).get("games") or []:
            teams = {t["id"]: t for t in g.get("teams") or []}
            h, a = teams.get(g.get("home_team_id")), teams.get(g.get("away_team_id"))
            if not h or not a:
                continue
            tr = D.game_tier(*(conf_an(x.get("conference_type")) for x in (h, a)), 2027)
            mk = g.get("markets") or {}
            def hs(b):
                for o in ((mk.get(b) or {}).get("event") or {}).get("spread") or []:
                    if o.get("team_id") == g["home_team_id"]:
                        return o.get("value")
            c = hs("15")
            if c is None:
                continue
            for b in names:
                v = hs(b)
                if v is not None:
                    gaps[tr].append(abs(v - c))
    for t in ("power", "mid", "low", None):
        x = gaps[t]
        if x:
            pr(f"  tier {str(t):6s} book-quotes {len(x):5d}  half point or more off consensus: {sum(v >= .5 for v in x)/len(x)*100:4.1f}%   "
               f"1.5+: {sum(v >= 1.5 for v in x)/len(x)*100:4.1f}%")


AN_CONF = {"ACC": "ACC", "BIG12": "Big 12", "BIGEAST": "Big East", "BIGTEN": "Big Ten", "SEC": "SEC", "PAC12": "Pac-12",
           "A10": "Atlantic 10", "AMERICAN": "American", "MOUNTAINWEST": "Mountain West", "WCC": "WCC", "MISSOURIVALLEY": "MVC"}


def conf_an(c):
    if not c:
        return None
    return AN_CONF.get(c.upper().replace("-", "").replace(" ", ""), "other-" + c)


def season_start(games, key):
    first = {}
    for g in games:
        d = key(g)
        if g["season"] not in first or d < first[g["season"]]:
            first[g["season"]] = d
    return first


def ratings(games, ridge=1.0, iters=200):
    """Least-squares team ratings from closing lines: line = r_home - r_away + h * (not neutral). Gauss-Seidel with a small ridge."""
    teams = sorted({g["home"] for g in games} | {g["away"] for g in games})
    r = {t: 0.0 for t in teams}
    h = 3.0
    by = collections.defaultdict(list)
    for g in games:
        by[g["home"]].append((g, 1))
        by[g["away"]].append((g, -1))
    for _ in range(iters):
        for t in teams:
            num, den = 0.0, ridge
            for g, s in by[t]:
                other = r[g["away"]] if s == 1 else r[g["home"]]
                hc = h * (0 if g["neutral"] else 1)
                num += s * (g["line"] - hc) + other if s == 1 else -(g["line"] - hc) + other
                den += 1
            r[t] = num / den
        hs = [g["line"] - (r[g["home"]] - r[g["away"]]) for g in games if not g["neutral"]]
        h = sum(hs) / len(hs) if hs else 3.0
    return r, h


def test_T(pt):
    pr("\n=== T. Early-season turnover: does the early-season close underrate last season's strength? ===")
    pr("Signal = last season's market rating gap (fitted on each team's closing lines in the last 30 days of the prior season) minus this line.")
    pr("Measured on weeks 1-4. Slope of (final margin - line) on the signal; also of (close - open) on (prior gap - open).")
    by_season = collections.defaultdict(list)
    for g in pt:
        if g["neutral"] is None:
            g = dict(g, neutral=False)
        by_season[g["season"]].append(g)
    start = season_start(pt, lambda g: g["date"])
    rows = collections.defaultdict(list)       # half -> (signal, y)
    moves = collections.defaultdict(list)
    per = {}
    for s in range(2005, 2027):
        prev = by_season.get(s - 1)
        if not prev:
            continue
        end = max(g["date"] for g in prev)
        last = [g for g in prev if g["date"] >= end - timedelta(days=30)]
        r, h = ratings(last)
        early = [g for g in by_season[s] if (g["date"] - start[s]).days < 28]
        xs, ys = [], []
        for g in early:
            if g["home"] not in r or g["away"] not in r:
                continue
            prior = r[g["home"]] - r[g["away"]] + (0 if g["neutral"] else h)
            sig = prior - g["line"]
            xs.append(sig); ys.append(g["margin"] - g["line"])
            if g["open"] is not None and not (g["open"] == 0 and abs(g["line"]) > 2):
                moves["early" if s <= 2014 else "late"].append((prior - g["open"], g["line"] - g["open"]))
        half = "2005-2014" if s <= 2014 else "2015-2026"
        rows[half] += list(zip(xs, ys))
        if len(xs) > 30:
            b, se, n = D.slope(xs, ys)
            per[s] = (b, se, n, h)
    for s, (b, se, n, h) in sorted(per.items()):
        pr(f"  season {s-1}-{str(s)[2:]}: n={n:4d} slope {b:+.3f} (luck {b-2*se:+.3f} to {b+2*se:+.3f})  prior-season home court {h:.2f}")
    for half in ("2005-2014", "2015-2026"):
        x, y = zip(*rows[half])
        b, se, n = D.slope(x, y)
        pr(f"  {half}: n={n} slope on the result {b:+.3f} (luck {b-2*se:+.3f} to {b+2*se:+.3f})")
    for k, lab in (("early", "2005-2014"), ("late", "2015-2026")):
        x, y = zip(*moves[k])
        b, se, n = D.slope(x, y)
        pr(f"  {lab}: share of (prior - opener) the close moved toward: {b:+.3f} (luck {b-2*se:+.3f} to {b+2*se:+.3f}), n={n}")
    x, y = zip(*rows["2015-2026"])
    b, se, n = D.slope(x, y)
    ok = b >= 0.2 and b - 2 * se > 0
    x2, y2 = zip(*rows["2005-2014"])
    b2, _, _ = D.slope(x2, y2)
    pr(f"  VERDICT T: {'PASS' if ok and (b2 > 0) else 'FAIL'} (bar: slope 0.2+ with luck above 0 on 2015-2026, same sign 2005-2014)")


def test_E4(cb):
    pr("\n=== E4. Totals level: do closing totals miss early in the season and at the start of conference play? ===")
    tot = [g for g in cb if g["total"] is not None]
    start = season_start(tot, lambda g: g["start"])
    confstart = {}
    for g in tot:
        if g["hconf"] and g["hconf"] == g["aconf"]:
            k = (g["season"], g["hconf"])
            if k not in confstart or g["start"] < confstart[k]:
                confstart[k] = g["start"]
    pts_per_point = 0.3989 / SIG_TOT
    need_pts = NEED / pts_per_point
    pr(f"  A total miss is worth {pts_per_point*100:.1f}% of win chance a point, so a bias must reach {need_pts:.2f} points to pay at -110.")
    res = {}
    for label, sel in (("weeks 1-4", lambda g: (g["start"] - start[g["season"]]).days < 28),
                       ("conference weeks 1-2", lambda g: g["hconf"] and g["hconf"] == g["aconf"] and
                        (g["start"] - confstart[(g["season"], g["hconf"])]).days < 14),
                       ("rest of season (reference)", lambda g: (g["start"] - start[g["season"]]).days >= 28 and not (
                           g["hconf"] and g["hconf"] == g["aconf"] and (g["start"] - confstart[(g["season"], g["hconf"])]).days < 14))):
        pr(f"  {label}:")
        res[label] = {}
        for s in range(2014, 2028):
            x = [g["total_pts"] - g["total"] for g in tot if g["season"] == s and sel(g)]
            if len(x) < 30:
                continue
            mu, se, n = D.mean_se(x)
            res[label][s] = (mu, se)
            flag = "over" if mu - 2 * se > 0 else "under" if mu + 2 * se < 0 else "inside luck"
            pr(f"    {s-1}-{str(s)[2:]}: n={n:4d}  final minus closing total {mu:+5.2f} (luck {mu-2*se:+5.2f} to {mu+2*se:+5.2f})  {flag}")
    for label in ("weeks 1-4", "conference weeks 1-2"):
        last5 = [res[label].get(s) for s in range(2022, 2027) if res[label].get(s)]
        pos = sum(mu - 2 * se > 0 for mu, se in last5)
        neg = sum(mu + 2 * se < 0 for mu, se in last5)
        avg = sum(mu for mu, _ in last5) / len(last5)
        ok = max(pos, neg) >= 3 and abs(avg) >= need_pts
        pr(f"  VERDICT E4 {label}: {'PASS' if ok else 'FAIL'}  (last 5 completed seasons: {pos} over beyond luck, {neg} under beyond luck; "
           f"average {avg:+.2f} against {need_pts:.2f} needed)")


def test_V(pt, cb):
    pr("\n=== V. Venue: does the close misprice home court, at neutral sites or by tier? ===")
    need_pts = NEED / (0.3989 / SIG_SIDE)
    pr(f"  A spread point is worth {0.3989/SIG_SIDE*100:.1f}% of win chance, so a bias must reach {need_pts:.2f} points to pay at -110.")
    cm = D.conf_map(cb)
    cuts = {}
    for lab, sel in (("neutral site, listed home team", lambda g: g["neutral"] is True),
                     ("true home team", lambda g: g["neutral"] is False)):
        for half, lo, hi in (("2005-2014", 2005, 2014), ("2015-2026", 2015, 2026)):
            x = [g["margin"] - g["line"] for g in pt if lo <= g["season"] <= hi and sel(g)]
            mu, se, n = D.mean_se(x)
            cuts.setdefault(lab, []).append((mu, se))
            pr(f"  {lab:32s} {half}: n={n:6d}  margin minus line {mu:+.2f} (luck {mu-2*se:+.2f} to {mu+2*se:+.2f})")
    for t in ("power", "mid", "low"):
        for half, lo, hi in (("2014-2019", 2014, 2019), ("2020-2026", 2020, 2026)):
            x = []
            for g in pt:
                if lo <= g["season"] <= hi and g["neutral"] is False:
                    if D.game_tier(D.pt_conf(cm, g["season"], g["home"]), D.pt_conf(cm, g["season"], g["away"]), g["season"]) == t:
                        x.append(g["margin"] - g["line"])
            mu, se, n = D.mean_se(x)
            cuts.setdefault(f"home team, {t}", []).append((mu, se))
            pr(f"  {'true home team, tier ' + t:32s} {half}: n={n:6d}  margin minus line {mu:+.2f} (luck {mu-2*se:+.2f} to {mu+2*se:+.2f})")
    for lab, v in cuts.items():
        same = (v[0][0] > 0) == (v[1][0] > 0)
        beyond = all(abs(mu) - 2 * se > 0 for mu, se in v)
        big = abs(sum(mu for mu, _ in v) / 2) >= need_pts
        pr(f"  VERDICT V {lab}: {'PASS' if same and beyond and big else 'FAIL'} (same sign: {same}, beyond luck in both: {beyond}, size: {big})")


if __name__ == "__main__":
    which = sys.argv[1:] or ["M", "T", "E4", "V"]
    pt = D.pt_games()
    cb = D.cbbd_games()
    if "M" in which:
        test_M(pt, cb)
    if "T" in which:
        test_T(pt)
    if "E4" in which:
        test_E4(cb)
    if "V" in which:
        test_V(pt, cb)
