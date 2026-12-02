"""Summarise tails.py output: said vs happened per stat and line position, with standard errors; per-bucket calibration."""
import math, pickle, sys
from collections import defaultdict
res = pickle.load(open(sys.argv[1], "rb"))
agg = defaultdict(lambda: [0, 0.0, 0, 0.0])
for S, stat, pos, p, y, med, proj in res:
    for key in ((stat, pos), ("ALL", pos), (stat, "ALL")):
        a = agg[key]; a[0] += 1; a[1] += p; a[2] += y; a[3] += (p - y) ** 2
print("stat | line | n | said | happened | gap (happened-said) | se")
for (stat, pos), (n, sp, sy, br) in sorted(agg.items()):
    if n < 100: continue
    said, hap = sp / n, sy / n
    se = math.sqrt(hap * (1 - hap) / n)
    flag = " <<" if abs(hap - said) > 2.5 * se and abs(hap - said) > 0.01 else ""
    print(f"{stat} | {pos} | {n} | {said:.3f} | {hap:.3f} | {hap - said:+.3f} | {se:.3f}{flag}")
print()
b = defaultdict(lambda: [0, 0.0, 0])
for S, stat, pos, p, y, med, proj in res:
    k = min(19, int(p * 20)); b[k][0] += 1; b[k][1] += p; b[k][2] += y
print("bucket calibration (all stats, all lines):")
for k, (n, sp, sy) in sorted(b.items()):
    print(f"  said {sp/n:.3f} happened {sy/n:.3f} n={n}")
by_season = defaultdict(lambda: [0, 0.0, 0])
for S, stat, pos, p, y, med, proj in res:
    if pos == "median":
        a = by_season[(S, stat)]; a[0] += 1; a[1] += p; a[2] += y
print("\nat the median line, by season (over rate said vs happened):")
for (S, stat), (n, sp, sy) in sorted(by_season.items()):
    print(f"  {S} {stat}: n={n} said {sp/n:.3f} happened {sy/n:.3f}")
