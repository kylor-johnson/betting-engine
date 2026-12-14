"""Research 40: the props paper suggestions (model disagrees with Pinnacle's price by 5%+), every model version, graded at the price first
seen (Pinnacle's, not Wagerhouse's: Wagerhouse props cannot be read), with closing-line value against Pinnacle's last no-vig read at the
same line, and the close's expected wins against actual. Read-only, on a copy of the database.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/props_paper.py
"""
from __future__ import annotations

import math
import os
from collections import defaultdict

import duckdb

DB = os.environ.get("R40_DB", "/private/tmp/claude-501/s/100019774370/scratchpad/engine.duckdb")


def implied(price):
    return -price / (-price + 100) if price < 0 else 100 / (price + 100)


def payout(price):
    return 100 / -price if price < 0 else price / 100


def main():
    con = duckdb.connect(DB, read_only=True)
    picks = con.execute("""SELECT sport, model_version, side, line, price, player_id, stat, start_utc, first_seen_utc
                           FROM prop_paper_picks""").fetchall()
    groups = defaultdict(list)
    for sport, ver, side, line, price, pid, stat, start, seen in picks:
        out = con.execute("SELECT outcome FROM prop_evals WHERE player_id=? AND stat=? AND start_utc=? AND outcome IS NOT NULL LIMIT 1",
                          [pid, stat, start]).fetchone()
        if out is None or out[0] == line:
            continue
        won = (out[0] > line) if side == "Over" else (out[0] < line)
        close = con.execute("""SELECT line, market_p_over FROM prop_evals WHERE player_id=? AND stat=? AND start_utc=?
                               AND market_p_over IS NOT NULL AND ts_utc < CAST(replace(start_utc,'Z','') AS TIMESTAMP)
                               ORDER BY ts_utc DESC LIMIT 1""", [pid, stat, start]).fetchone()
        pc = None
        if close is not None and close[0] == line:
            pc = close[1] if side == "Over" else 1 - close[1]
        hours = None
        rec = dict(won=won, price=price, pc=pc, need=implied(price))
        for key in ((sport, "all versions", "both"), (sport, "all versions", side), (sport, ver, "both"), (sport, ver, side)):
            groups[key].append(rec)
    print("| Sport | Model version | Side | Graded | Record | Flat units at Pinnacle's price | Luck (±) | With a same-line close | "
          "CLV after Pinnacle's price | Wins the close expected | Wins got |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for key in sorted(groups):
        rs = groups[key]
        w = sum(r["won"] for r in rs)
        u = sum(payout(r["price"]) if r["won"] else -1 for r in rs)
        # luck for a bettor with no edge at those prices
        luck = 2 * math.sqrt(sum(r["need"] * (1 - r["need"]) * (payout(r["price"]) + 1) ** 2 for r in rs))
        wc = [r for r in rs if r["pc"] is not None]
        if wc:
            xs = [r["pc"] - r["need"] for r in wc]
            m = sum(xs) / len(xs)
            se = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) / math.sqrt(len(xs)) if len(xs) > 1 else 0
            ew = sum(r["pc"] for r in wc)
            gw = sum(r["won"] for r in wc)
            cl = f"{100 * m:+.1f}% (±{200 * se:.1f})"
        else:
            cl, ew, gw = "n/a", 0, 0
        print(f"| {key[0]} | {key[1]} | {key[2]} | {len(rs)} | {w}-{len(rs) - w} | {u:+.1f} | {luck:.1f} | {len(wc)} | {cl} | {ew:.1f} | {gw} |")


if __name__ == "__main__":
    main()
