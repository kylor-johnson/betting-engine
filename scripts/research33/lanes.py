"""Research 33, part 1: live evidence by lane, on a COPY of the engine database.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research33/lanes.py /path/to/copy/engine.duckdb

Read-only. For every lane, sent and tracked: record, units at the grade's size, closing-line value after Wagerhouse's price on one scale
(playbook.clv_after_price), its luck range (2 standard errors) and how many picks it would take before a true +1% would show above luck.
"""
import math
import sys

import duckdb

from engine import config
from engine.picks import playbook, teasers, paper_lanes


def mean_se(xs):
    xs = [x for x in xs if x is not None]
    n = len(xs)
    if n == 0:
        return None, 0, None, None
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else None
    return m, n, (None if sd is None else 2 * sd / math.sqrt(n)), sd


def need_n(sd, edge=0.01):
    """Picks needed before a true `edge` sits 2 standard errors above zero."""
    return None if not sd else math.ceil((2 * sd / edge) ** 2)


def fmt(m, n, r):
    if m is None:
        return f"n/a (0 with a close)"
    return f"{100*m:+.1f}% on {n}" + ("" if r is None else f" (±{100*r:.1f})")


def main(path):
    cfg = config.load_config()
    con = duckdb.connect(path)  # a throwaway copy: some engine readers run CREATE IF NOT EXISTS
    print("# Playbook picks by sport, market, sent/tracked\n")
    rows = con.execute("""SELECT p.sport, p.market, (coalesce(p.units,0) > 0) AS sent, p.price, g.result, coalesce(g.nominal_profit, g.profit_units),
                                 g.clv_chance, p.first_seen_utc, p.kickoff_utc, p.grade, p.why
                          FROM playbook_picks p LEFT JOIN playbook_grades g USING (pick_key)""").fetchall()
    groups = {}
    for r in rows:
        groups.setdefault((r[0], r[1], "sent" if r[2] else "tracked"), []).append(r)
    allsd = []
    print("| sport | market | sent? | issued | W-L-P | units (grade size) | CLV after price | picks needed for +1% |")
    print("|---|---|---|---|---|---|---|---|")
    for k in sorted(groups):
        g = groups[k]
        w = sum(r[4] == "W" for r in g); l = sum(r[4] == "L" for r in g); p = sum(r[4] == "P" for r in g)
        u = sum(r[5] or 0 for r in g if r[4] in ("W", "L", "P"))
        xs = [playbook.clv_after_price(r[1], r[6], r[3]) for r in g if r[4] is not None]
        m, n, rng, sd = mean_se(xs)
        allsd += [x for x in xs if x is not None]
        print(f"| {k[0]} | {k[1]} | {k[2]} | {len(g)} | {w}-{l}-{p} | {u:+.2f} | {fmt(m, n, rng)} | {need_n(sd) or 'n/a'} |")
    m, n, rng, sd = mean_se(allsd)
    print(f"\nAll playbook picks with a close: {fmt(m, n, rng)}; per-pick sd {sd:.3f}; picks for +1% to clear luck: {need_n(sd)}")
    sent = [playbook.clv_after_price(r[1], r[6], r[3]) for r in rows if r[2] and r[4] is not None]
    trk = [playbook.clv_after_price(r[1], r[6], r[3]) for r in rows if not r[2] and r[4] is not None]
    print("Sent:", fmt(*mean_se(sent)[:3]), " Tracked:", fmt(*mean_se(trk)[:3]))
    # units actually staked
    real = con.execute("""SELECT sum(g.profit_units), count(*) FILTER (g.result IN ('W','L')) FROM playbook_grades g JOIN playbook_picks p USING (pick_key)
                          WHERE coalesce(p.units,0) > 0""").fetchone()
    print(f"Staked playbook profit (units at stake): {real[0]:+.2f} on {real[1]} decided")

    print("\n# Timing (all playbook full-game + props), CLV after price by hours before start\n")
    for lo, hi, lab in ((0, 6, "<6h"), (6, 24, "6-24h"), (24, 72, "1-3d"), (72, 1e9, "3d+")):
        xs = [playbook.clv_after_price(r[1], r[6], r[3]) for r in rows if r[4] is not None and r[7] and r[8]
              and lo <= (r[8] - r[7]).total_seconds() / 3600 < hi and r[1] != "prop"]
        print(lab, fmt(*mean_se(xs)[:3]))

    print("\n# Teasers\n")
    rec = teasers.record(con, cfg)
    print({k: rec[k] for k in ("legs", "graded", "w", "l", "p", "rate", "breakeven", "tickets_sent", "real_w", "real_l", "real_units")})
    print(teasers.by_kind_text(rec["by_kind"], rec["breakeven"]))
    tg = con.execute("""SELECT l.team, l.line, l.teased_line, g.result, g.pinnacle_close FROM teaser_legs l LEFT JOIN teaser_grades g USING (leg_key)
                        ORDER BY l.first_seen_utc""").fetchall()
    for r in tg:
        print("  leg", r)

    print("\n# Paper lanes (tracked, not sent): CLV after price\n")
    for lane in ("L1", "F1", "D1b", "T1"):
        for sport in (None, "NFL", "College", "NBA"):
            s = paper_lanes.lane_summary(con, lane, sport)
            if s["issued"]:
                sd = None
                xs = [r[0] for r in con.execute("SELECT g.clv FROM paper_lane_picks p JOIN paper_lane_grades g USING (key) WHERE p.lane=?"
                                                 + (" AND p.sport=?" if sport else "") + " AND g.clv IS NOT NULL", [lane] + ([sport] if sport else [])).fetchall()]
                m, n, rng, sd = mean_se(xs)
                print(f"{lane} {sport or 'all'}: issued {s['issued']}, {s['w']}-{s['l']}-{s['p']}, CLV {fmt(m, n, rng)}, need {need_n(sd)}")
        for kind in ("fresh", "standing"):
            s = paper_lanes.lane_summary(con, lane, None, kind)
            if s["issued"]:
                xs = [r[0] for r in con.execute("SELECT g.clv FROM paper_lane_picks p JOIN paper_lane_grades g USING (key) WHERE p.lane=? AND p.gap_kind=? AND g.clv IS NOT NULL", [lane, kind]).fetchall()]
                print(f"  {lane} {kind}: issued {s['issued']}, {s['w']}-{s['l']}-{s['p']}, CLV {fmt(*mean_se(xs)[:3])}")

    print("\n# Stale alerts (Wagerhouse off Pinnacle, the older L1)\n")
    xs = con.execute("""SELECT a.sport, a.market, g.result, g.clv_chance, a.price FROM stale_alerts a JOIN stale_grades g USING (alert_key)""").fetchall()
    for sp in sorted({x[0] for x in xs}):
        sub = [x for x in xs if x[0] == sp]
        vals = [playbook.clv_after_price(x[1] if x[1] in ("side", "total") else ("side" if x[1] == "spread" else x[1]), x[3], x[4]) for x in sub]
        print(sp, f"{sum(x[2]=='W' for x in sub)}-{sum(x[2]=='L' for x in sub)}", "CLV after price", fmt(*mean_se(vals)[:3]))

    print("\n# College openers (tracked): move toward our number\n")
    xs = con.execute("SELECT g.move, g.result FROM college_opener_grades g").fetchall()
    m, n, rng, sd = mean_se([x[0] for x in xs])
    print(f"move {m:+.2f} pts on {n} (±{rng:.2f}); W-L {sum(x[1]=='W' for x in xs)}-{sum(x[1]=='L' for x in xs)}")

    print("\n# Old agent picks (engine_picks), news props\n")
    print(con.execute("SELECT status, count(*), sum(profit_units), avg(clv_chance) FROM engine_pick_grades GROUP BY 1").fetchall())
    print(con.execute("SELECT count(*), count(result), avg(clv), count(clv) FROM news_prop_picks").fetchall())

    print("\n# Kylor's own Wagerhouse wagers since Nov 23\n")
    print(con.execute("""SELECT category, count(*), sum(risk), sum(net) FROM wagers WHERE accepted_utc >= '2026-11-23' GROUP BY 1 ORDER BY 2 DESC""").fetchall())
    print("latest wager row:", con.execute("SELECT max(accepted_utc) FROM wagers").fetchone())


if __name__ == "__main__":
    main(sys.argv[1])
