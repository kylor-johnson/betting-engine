"""Research 42, test W (pre-registered in docs/research/42-college-basketball.md): is Wagerhouse slow on the CBB long tail?

Reads the live log of decision 0067 (`cbb_lines`: Wagerhouse and Pinnacle, same read time, matched by rotation number). For every game
and market (spread, total), the first read where Wagerhouse's number is better for one side than Pinnacle's: that is the bet a "read
Pinnacle, bet the stale Wagerhouse number" lane would make. Graded against Pinnacle's last line before tip (the close), no vig.

Prints, by tier (power / mid / low conference) and market:
- gaps: how many, how big, how long Wagerhouse stayed off Pinnacle;
- CLV on the number (Pinnacle's no-vig closing chance at Wagerhouse's number, minus 50%) and after Wagerhouse's price;
- fresh gaps only (Pinnacle moved since the previous read) and standing gaps;
- followed: when Pinnacle moves half a point or more between reads, how often Wagerhouse has matched by the next read.
Pass bar: CLV after Wagerhouse's price above 0 with its luck range above 0, on 100+ gaps in one tier.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research42/w_test.py [path to a copy of engine.duckdb]
(Use a copy: the scheduled jobs hold the live file.)"""
import collections, glob, json, math, os, sys
from statistics import NormalDist

import duckdb

sys.path.insert(0, os.path.dirname(__file__))
import data as D

N = NormalDist()
SIG = {"spread": 11.3, "total": 16.8}


def prob(american):
    if american is None:
        return None
    a = float(american)
    return 100 / (a + 100) if a > 0 else -a / (-a + 100)


def novig(a, b):
    pa, pb = prob(a), prob(b)
    if pa is None or pb is None:
        return None
    return pa / (pa + pb)


def tier_lookup():
    """Normalised team-name variants -> conference tier, from this season's Action Network team records."""
    from tests import conf_an
    m = {}
    for f in glob.glob(f"{D.RAW}/an_cbb/*.json"):
        for g in json.load(open(f)).get("games") or []:
            for t in g.get("teams") or []:
                tr = D.tier(conf_an(t.get("conference_type")), 2027)
                for k in ("full_name", "location", "display_name"):
                    if t.get(k):
                        m[D.norm(t[k])] = tr
    return m


def tier_of(lk, home, away):
    order = {"power": 0, "mid": 1, "low": 2}
    t = [lk.get(D.norm(x)) or lk.get(D.norm(x.replace("St.", "State"))) for x in (home, away)]
    if None in t:
        return "unknown"
    return max(t, key=lambda x: order[x])


def side_chance(p_close, line_close, line_bet, sig):
    """Chance the bet wins at `line_bet` given Pinnacle's no-vig chance `p_close` at `line_close` (lines from the bettor's side:
    more points is better). Normal shift on the probit scale."""
    return N.cdf(N.inv_cdf(min(max(p_close, 1e-4), 1 - 1e-4)) + (line_bet - line_close) / sig)


def main(path):
    con = duckdb.connect(path, read_only=True)
    rows = con.execute("""
      SELECT p.ts_utc, p.rot, p.home, p.away, p.start_utc,
             p.home_spread, p.home_spread_price, p.away_spread_price, p.total, p.over_price, p.under_price, p.spread_limit, p.total_limit,
             w.home_spread, w.home_spread_price, w.away_spread_price, w.total, w.over_price, w.under_price
      FROM cbb_lines p LEFT JOIN cbb_lines w
        ON w.source = 'wagerhouse' AND w.rot = p.rot AND w.ts_utc = p.ts_utc AND abs(epoch(w.start_utc) - epoch(p.start_utc)) < 3 * 3600
      WHERE p.source = 'pinnacle' AND p.ts_utc < p.start_utc
      ORDER BY p.rot, p.start_utc, p.ts_utc""").fetchall()
    games = collections.defaultdict(list)
    for r in rows:
        games[(r[1], r[4])].append(r)
    lk = tier_lookup()
    out = collections.defaultdict(list)       # (tier, market, kind) -> [(clv_number, clv_price, gap_pts, minutes_open)]
    follow = collections.defaultdict(lambda: [0, 0])
    unknown = 0
    for (rot, start), rs in games.items():
        tr = tier_of(lk, rs[0][2], rs[0][3])
        unknown += tr == "unknown"
        close = rs[-1]
        if (start - close[0]).total_seconds() > 3 * 3600:      # no read within 3 hours of tip: no usable close
            continue
        for market in ("spread", "total"):
            # Every line as the points the bettor receives (more is better): home spread s -> home gets s, away gets -s;
            # total t -> over gets -t, under gets t. Columns: Pinnacle 5-10, Wagerhouse 13-18 (see the SELECT).
            if market == "spread":
                pc = novig(close[6], close[7])
                sides = {"home": (lambda r, o: None if r[o] is None else r[o], 1, 2),
                         "away": (lambda r, o: None if r[o] is None else -r[o], 2, 1)}
                cols = {"pin": (5, 6, 7), "wh": (13, 14, 15)}
            else:
                pc = novig(close[9], close[10])
                sides = {"over": (lambda r, o: None if r[o] is None else -r[o], 1, 2),
                         "under": (lambda r, o: None if r[o] is None else r[o], 2, 1)}
                cols = {"pin": (8, 9, 10), "wh": (16, 17, 18)}
            if pc is None or close[cols["pin"][0]] is None:
                continue
            for side, (pts, own, _other) in sides.items():
                p_c = pc if own == 1 else 1 - pc
                close_pts = pts(close, cols["pin"][0])
                done = False
                prev_pin = None
                for i, r in enumerate(rs):
                    pp, wp_pts = pts(r, cols["pin"][0]), pts(r, cols["wh"][0])
                    wprice = r[cols["wh"][own]]
                    fresh = prev_pin is not None and pp is not None and abs(pp - prev_pin) >= 0.5
                    if fresh and own == 1 and i + 1 < len(rs):
                        nxt = rs[i + 1]
                        nw, npin = pts(nxt, cols["wh"][0]), pts(nxt, cols["pin"][0])
                        follow[(tr, market)][0] += 1
                        follow[(tr, market)][1] += nw is not None and npin is not None and abs(nw - npin) < 0.25
                    prev_pin = pp if pp is not None else prev_pin
                    if done or pp is None or wp_pts is None or wprice is None or wp_pts - pp < 0.5:
                        continue
                    done = True
                    p = side_chance(p_c, close_pts, wp_pts, SIG[market])
                    mins = 0
                    for r2 in rs[i:]:
                        w2, p2 = pts(r2, cols["wh"][0]), pts(r2, cols["pin"][0])
                        if w2 is None or p2 is None or w2 - p2 < 0.5:
                            break
                        mins = (r2[0] - r[0]).total_seconds() / 60
                    rec = (p - 0.5, p - prob(wprice), wp_pts - pp, mins)
                    out[(tr, market, "all")].append(rec)
                    out[(tr, market, "fresh" if fresh else "standing")].append(rec)
    print(f"games with a Pinnacle line: {len(games)}; tier unknown for {unknown}")
    print("\nGaps where Wagerhouse's number was better than Pinnacle's (first read per game, market and side):")
    print(f"{'tier':8s}{'market':8s}{'kind':10s}{'n':>5s} {'avg gap':>8s} {'stood (min)':>11s}  CLV on the number   CLV after Wagerhouse's price   verdict")
    for k in sorted(out):
        x = out[k]
        n = len(x)
        mu1, se1, _ = D.mean_se([a for a, *_ in x])
        mu2, se2, _ = D.mean_se([b for _, b, *_ in x])
        gap = sum(c for *_, c, _ in x) / n
        mins = sorted(d for *_, d in x)[n // 2]
        verdict = ("PASS" if n >= 100 and mu2 - 2 * se2 > 0 else "too early" if n < 100 else "fail") if k[2] == "all" else ""
        print(f"{k[0]:8s}{k[1]:8s}{k[2]:10s}{n:5d} {gap:8.2f} {mins:11.0f}  {mu1*100:+5.2f}% (±{2*se1*100:4.2f})   "
              f"{mu2*100:+5.2f}% (±{2*se2*100:4.2f})              {verdict}")
    print("\nWhen Pinnacle moved half a point or more between reads, Wagerhouse had matched by the next read:")
    for k, (n, ok) in sorted(follow.items()):
        print(f"  {k[0]:8s}{k[1]:8s} {ok}/{n} ({ok/n*100 if n else 0:.0f}%)")
    lim = con.execute("""SELECT median(spread_limit), median(total_limit), count(*) FROM cbb_lines WHERE source='pinnacle'""").fetchone()
    print(f"\nPinnacle's median maximum stake: spreads {lim[0]}, totals {lim[1]} (over {lim[2]} Pinnacle rows)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data.nosync/engine.duckdb")
