"""Research 41: Sharp's Dec 13-14 props against Pinnacle. Red team only. Read-only, on a copy of the database.

For each pick on a market Pinnacle posts: Pinnacle's first read and last read before kickoff (line, no-vig chance of the over), the result,
and closing-line value at his number and price. When his line differs from Pinnacle's close, the close is moved to his line on the props
model's own outcome distribution (the projection that reproduces Pinnacle's closing chance at Pinnacle's line, then read at his line).

Run: R40_DB=<copy> UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research41/grade_sharp.py
"""
from __future__ import annotations

import math
import os
import re
import sys

import duckdb

sys.path.insert(0, os.path.dirname(__file__))
from sharp_picks import P  # noqa: E402

from engine.models import props  # noqa: E402
from engine.picks.playbook import chance_needed  # noqa: E402

DB = os.environ["R40_DB"]


def key(name):
    return re.sub(r"[^a-z]", "", name.lower().replace(" jr.", "").replace(" iii", "").replace(" ii", ""))


def fair_at(dist, line_c, p_c, line_x):
    """Pinnacle's closing chance of the over at line_c, moved to line_x on the model's distribution."""
    if line_x == line_c:
        return p_c
    lo, hi = 0.01, 600.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if dist.p_over(mid, line_c) < p_c:
            lo = mid
        else:
            hi = mid
    return dist.p_over((lo + hi) / 2, line_x)


def main():
    con = duckdb.connect(DB, read_only=True)
    model = props.Model(2026)
    rows = con.execute("""SELECT player, team, stat, start_utc, ts_utc, line, over_price, under_price, market_p_over, outcome FROM prop_evals
                          WHERE coalesce(sport,'NFL')='NFL' AND start_utc BETWEEN '2026-12-11' AND '2026-12-15T12' ORDER BY ts_utc""").fetchall()
    by = {}
    for pl, tm, st, start, ts, line, op, up, p, out in rows:
        by.setdefault((key(pl), st), []).append((ts, line, op, up, p, out, start, tm))
    print("| Pick | Book price | Pinnacle first read | Pinnacle close | His number vs close | Fair chance at his number (close) | Needed | CLV | Result |")
    print("|---|---|---|---|---|---|---|---|---|")
    clvs, res, units_w = [], [], []
    unposted = 0
    for pl, tm, st, side, line, price, book, u in P:
        if st is None:
            unposted += 1
            continue
        rs = by.get((key(pl), st))
        if not rs:
            print(f"| {pl} {side} {line} {st} | {price:+d} {book} | not posted | | | | | | |")
            continue
        start = rs[-1][6]
        pre = [r for r in rs if r[4] is not None and str(r[0]) < start.replace("T", " ").replace("Z", "")]
        if not pre:
            continue
        first, close = pre[0], pre[-1]
        outcome = next((r[5] for r in rs if r[5] is not None), None)
        dist = model.dists.get(st)
        p_over = fair_at(dist, close[1], close[4], line) if dist else (close[4] if close[1] == line else None)
        need = chance_needed(price)
        mine = None if p_over is None else (p_over if side == "over" else 1 - p_over)
        clv = None if mine is None else mine - need
        moved = (close[1] - line) if side == "over" else (line - close[1])
        if outcome is None:
            r = "-"
        elif outcome == line:
            r = "P"
        else:
            won = outcome > line if side == "over" else outcome < line
            r = ("W" if won else "L") + f" ({outcome:g})"
            res.append(won)
            units_w.append(u * ((100 / -price if price < 0 else price / 100) if won else -1))
        if clv is not None:
            clvs.append(clv)
        print(f"| {pl} {side} {line:g} {st.replace('_', ' ')} | {price:+d} {book} | {first[1]:g} ({100 * first[4]:.0f}% over) | "
              f"{close[1]:g} ({100 * close[4]:.0f}% over) | {moved:+g} | {'-' if mine is None else f'{100 * mine:.1f}%'} | {100 * need:.1f}% | "
              f"{'-' if clv is None else f'{100 * clv:+.1f}%'} | {r} |")
    n = len(clvs)
    m = sum(clvs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in clvs) / (n - 1))
    print(f"\nGraded against Pinnacle: {n} picks. Average CLV at his number and price: {100 * m:+.1f}% (luck ±{200 * sd / math.sqrt(n):.1f}).")
    print(f"Positive CLV on {sum(c > 0 for c in clvs)} of {n}. Record on these: {sum(res)}-{len(res) - sum(res)}, {sum(units_w):+.2f} units at his sizes.")
    print(f"Markets Pinnacle does not post (longest reception/rush/completion): {unposted} picks.")


if __name__ == "__main__":
    main()
