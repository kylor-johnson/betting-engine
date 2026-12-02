"""Check the College total landing table (win chance per point) against a direct count, by total level. Read-only."""
import math, statistics
from engine.picks.pricing import Landing
from engine.models import openers
games = [g for g in openers.cfb_games(2021) if g.close_margin is not None and g.close_total is not None]
rows = [(g.close_total, g.points) for g in games]
lt = Landing(rows, "total", window=3.0, min_n=600)
print("n rows", len(rows))
for fair in (37.5, 40.0, 44.0, 48.0, 52.0, 56.0, 60.0, 66.0):
    pmf, n = lt._pmf(fair)
    sel = [o for l, o in rows if abs(l - fair) <= 3]
    resid = [o - l for l, o in rows if abs(l - fair) <= 3]
    sd = statistics.pstdev(resid)
    # chance the over at line fair-1.5 wins when fair is the truth
    w, p, l = lt.probs(fair, fair - 1.5, "over")
    bell = 0.5 + (0.5 * (1 + math.erf(1.5 / sd / math.sqrt(2))) - 0.5)
    print(f"fair {fair}: n {n}, mean outcome {statistics.mean(o for o in sel):.1f}, resid sd {sd:.1f}, slope/pt {lt.slope(fair):.3f}, "
          f"P(over {fair-1.5}) {w/(w+l):.3f} vs bell on resid sd {bell:.3f}")
# the live picks, recomputed
for ours, line in ((38.66, 37.0), (40.8, 38.5), (41.5, 40.0), (41.4, 39.5), (48.8, 47.0), (41.5, 39.5), (42.0, 40.0)):
    w, p, l = lt.probs(ours, line, "over")
    print(f"ours {ours} line {line}: p {w/(w+l):.3f} edge {w/(w+l)-1/1.9091:.3f}")
