"""Research 40: is Wagerhouse slow, or shading on purpose? Read-only, on a copy of the database.

1. Paper lane L1 (bet Wagerhouse's number where it trails Pinnacle): CLV split into the number and the price, fresh against standing gaps.
2. Every gap we ever read (not only L1's picks): the first read of each game and market where Wagerhouse's spread or total differed from
   Pinnacle's at the same read. Who moved by the close: did Pinnacle come to Wagerhouse's number (Wagerhouse was right) or Wagerhouse
   to Pinnacle's (Wagerhouse was slow)? And what the better Wagerhouse number was worth on the line at Pinnacle's close, before and after -110.
   "Fresh" = Pinnacle reached its number within 90 minutes before the read (the engine's own FRESH_GAP), else "standing".
3. How old Pinnacle's copy was at each gap's read (pinnacle_copies), against the gap's value.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/gaps.py
"""
from __future__ import annotations

import math
import os
import sys
from collections import defaultdict
from datetime import timedelta

import duckdb

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))
from engine import clv as clv_mod, config  # noqa: E402

DB = os.environ.get("R40_DB", "/private/tmp/claude-501/s/100019774370/scratchpad/engine.duckdb")
FRESH = timedelta(minutes=90)


def need(price):
    return -price / (-price + 100) if price < 0 else 100 / (price + 100)


def ms(xs):
    if not xs:
        return None, None
    m = sum(xs) / len(xs)
    se = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) / math.sqrt(len(xs)) if len(xs) > 1 else 0.0
    return m, se


def f(m, se):
    return "n/a" if m is None else f"{100 * m:+.1f}% (±{200 * se:.1f})"


def l1(con):
    print("## L1 paper lane: the number against the price\n")
    print("| Sport | Gap | Graded | Record | CLV after price | On the number | Price |")
    print("|---|---|---|---|---|---|---|")
    rows = con.execute("""SELECT p.sport, coalesce(p.gap_kind,'?'), p.price, g.clv, g.result FROM paper_lane_picks p JOIN paper_lane_grades g USING (key)
                          WHERE p.lane='L1' AND g.clv IS NOT NULL""").fetchall()
    groups = defaultdict(list)
    for s, k, pr, c, res in rows:
        for key in ((s, k), (s, "both"), ("all", k), ("all", "both")):
            groups[key].append((pr, c, res))
    for key in sorted(groups):
        rs = groups[key]
        a = ms([c for _, c, _ in rs])
        n = ms([c + need(pr) - 0.5 for pr, c, _ in rs])
        price = sum(0.5 - need(pr) for pr, _, _ in rs) / len(rs)
        w = sum(r == "W" for *_, r in rs)
        l = sum(r == "L" for *_, r in rs)
        print(f"| {key[0]} | {key[1]} | {len(rs)} | {w}-{l} | {f(*a)} | {f(*n)} | {100 * price:+.1f}% |")


def all_gaps(con):
    cfg = config.load_config()
    print("\n## Every gap we read: first read of each game and market where Wagerhouse and Pinnacle differed\n")
    rows = con.execute("""
        SELECT w.sport, w.event_id, w.ts_utc, w.start_utc, w.home_spread, w.home_spread_price, w.away_spread_price, w.total, w.over_price, w.under_price,
               p.home_spread, p.total
        FROM line_snapshots w JOIN line_snapshots p ON p.event_id = w.event_id AND p.ts_utc = w.ts_utc AND p.source = 'pinnacle'
        WHERE w.source = 'wagerhouse' AND w.ts_utc < w.start_utc ORDER BY w.ts_utc""").fetchall()
    seen = set()
    out = defaultdict(list)
    for sport, eid, ts, start, whs, hp, ap, wht, op, up, pins, pint in rows:
        for market, wl, pl in (("spread", whs, pins), ("total", wht, pint)):
            if wl is None or pl is None or wl == pl or (eid, market) in seen:
                continue
            seen.add((eid, market))
            # Wagerhouse's better side against Pinnacle's number
            if market == "spread":
                side = "home" if wl > pl else "away"
                price = hp if side == "home" else ap
            else:
                side = "under" if wl > pl else "over"
                price = op if side == "over" else up
            # fresh or standing: when did Pinnacle reach pl?
            prev = con.execute(f"""SELECT ts_utc FROM line_snapshots WHERE source='pinnacle' AND event_id=? AND ts_utc < ?
                                   AND {'home_spread' if market == 'spread' else 'total'} IS NOT NULL
                                   AND {'home_spread' if market == 'spread' else 'total'} <> ? ORDER BY ts_utc DESC LIMIT 1""",
                               [eid, ts, pl]).fetchone()
            kind = "fresh" if (prev is not None and ts - prev[0] <= FRESH) else "standing"
            col = "home_spread" if market == "spread" else "total"
            cl = con.execute(f"SELECT {col} FROM line_snapshots WHERE source=? AND event_id=? AND ts_utc <= ? AND {col} IS NOT NULL ORDER BY ts_utc DESC LIMIT 1",
                             ["pinnacle", eid, start]).fetchone()
            wcl = con.execute(f"SELECT {col} FROM line_snapshots WHERE source=? AND event_id=? AND ts_utc <= ? AND {col} IS NOT NULL ORDER BY ts_utc DESC LIMIT 1",
                              ["wagerhouse", eid, start]).fetchone()
            age = con.execute("SELECT epoch(ts_utc) - epoch(copy_utc) FROM pinnacle_copies WHERE sport=? AND ts_utc <= ? ORDER BY ts_utc DESC LIMIT 1",
                              [sport, ts + timedelta(minutes=1)]).fetchone()
            if cl is None:
                continue
            pc = cl[0]
            on_num = clv_mod.chance(cfg, sport, market, side, wl, pc)
            if on_num is None or price is None:
                continue
            toward_wh = abs(pc - wl) < abs(pc - pl)
            moved_wh = wcl is not None and abs(wcl[0] - pl) < abs(wl - pl)
            hrs = (start - ts).total_seconds() / 3600
            rec = dict(on=on_num, after=on_num + 0.5 - need(price), toward=toward_wh, whmoved=moved_wh, gap=abs(wl - pl),
                       age=None if age is None else age[0], hrs=hrs)
            for key in ((sport, market, kind), (sport, market, "both"), ("all", "all", kind), ("all", "all", "both")):
                out[key].append(rec)
    print("| Sport | Market | Gap | Gaps | Pinnacle's close ended nearer Wagerhouse's number | Wagerhouse moved toward Pinnacle | "
          "Wagerhouse's better number on the line | After Wagerhouse's price |")
    print("|---|---|---|---|---|---|---|---|")
    for key in sorted(out):
        rs = out[key]
        print(f"| {key[0]} | {key[1]} | {key[2]} | {len(rs)} | {sum(r['toward'] for r in rs)} ({100 * sum(r['toward'] for r in rs) / len(rs):.0f}%) | "
              f"{sum(r['whmoved'] for r in rs)} ({100 * sum(r['whmoved'] for r in rs) / len(rs):.0f}%) | {f(*ms([r['on'] for r in rs]))} | "
              f"{f(*ms([r['after'] for r in rs]))} |")
    allr = out[("all", "all", "both")]
    print("\nBy the age of Pinnacle's copy at the read (all gaps):\n")
    print("| Copy age | Gaps | On the line | After the price | Close nearer Wagerhouse |")
    print("|---|---|---|---|---|")
    for lo, hi, lab in ((0, 300, "under 5 min"), (300, 600, "5-10 min"), (600, 1e9, "10+ min")):
        rs = [r for r in allr if r["age"] is not None and lo <= r["age"] < hi]
        if rs:
            print(f"| {lab} | {len(rs)} | {f(*ms([r['on'] for r in rs]))} | {f(*ms([r['after'] for r in rs]))} | "
                  f"{100 * sum(r['toward'] for r in rs) / len(rs):.0f}% |")
    print(f"| unknown | {sum(r['age'] is None for r in allr)} | | | |")
    print("\nBy hours before the start (all gaps):\n")
    print("| Hours out | Gaps | On the line | After the price |")
    print("|---|---|---|---|")
    for lo, hi, lab in ((0, 6, "under 6"), (6, 24, "6-24"), (24, 72, "24-72"), (72, 1e9, "72+")):
        rs = [r for r in allr if lo <= r["hrs"] < hi]
        if rs:
            print(f"| {lab} | {len(rs)} | {f(*ms([r['on'] for r in rs]))} | {f(*ms([r['after'] for r in rs]))} |")
    print("\nBy gap size (all gaps):\n")
    print("| Gap (points) | Gaps | On the line | After the price |")
    print("|---|---|---|---|")
    for lo, hi in ((0, 0.75), (0.75, 1.25), (1.25, 99)):
        rs = [r for r in allr if lo <= r["gap"] < hi]
        if rs:
            print(f"| {lo}-{hi} | {len(rs)} | {f(*ms([r['on'] for r in rs]))} | {f(*ms([r['after'] for r in rs]))} |")


def main():
    con = duckdb.connect(DB, read_only=True)
    l1(con)
    all_gaps(con)


if __name__ == "__main__":
    main()
