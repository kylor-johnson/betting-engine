"""Research 41: Kylor's own graded Wagerhouse wagers since Thanksgiving (Nov 26), by kind, with props split out. Read-only.
Uses the tracker's latest account-history pull."""
import glob
import math
import os
from collections import defaultdict
from datetime import datetime

from engine.bets.history import category, load_wagers

files = ["data.nosync/raw/wagerhouse_graded_master.json"]
ws = load_wagers(files[-1])
since = datetime(2026, 11, 26, 7)
g = defaultdict(lambda: [0, 0, 0, 0.0, 0.0, []])
for w in ws:
    if w.accepted is None or w.accepted.replace(tzinfo=None) < since or w.status not in ("W", "L"):
        continue
    is_prop = "PLRPROPS" in " ".join(w.sports) or "prop" in w.description.lower()
    k = ("NFL player props" if is_prop and "NFL" in " ".join(w.sports) else "Player props (other)" if is_prop else category(w))
    r = g[k]
    r[0] += w.status == "W"
    r[1] += w.status == "L"
    r[3] += w.risk
    r[4] += w.net
    r[5].append(w.net / w.risk if w.risk else 0)
print(f"pull: {files[-1]}")
print("| Kind | Record | Risked | Net | Return on risk (luck) |")
print("|---|---|---|---|---|")
tot = [0, 0, 0.0, 0.0, []]
for k, (wn, l, _, risk, net, rets) in sorted(g.items(), key=lambda kv: -kv[1][3]):
    n = len(rets)
    m = sum(rets) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in rets) / (n - 1)) if n > 1 else float("nan")
    print(f"| {k} | {wn}-{l} | ${risk:,.0f} | ${net:+,.0f} | {100 * net / risk:+.1f}% (±{200 * sd / math.sqrt(n):.0f}%) |")
    tot[0] += wn; tot[1] += l; tot[2] += risk; tot[3] += net; tot[4] += rets
print(f"| All | {tot[0]}-{tot[1]} | ${tot[2]:,.0f} | ${tot[3]:+,.0f} | {100 * tot[3] / tot[2]:+.1f}% |")
