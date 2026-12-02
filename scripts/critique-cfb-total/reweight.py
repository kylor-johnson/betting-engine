"""The 7 staked college totals re-priced at the weight the model earns (0.1) instead of 0.35. Read-only."""
from engine.models import openers
from engine.picks.pricing import Landing
g = [x for x in openers.cfb_games(2021) if x.close_margin is not None and x.close_total is not None]
lt = Landing([(x.close_total, x.points) for x in g], "total", window=3.0, min_n=600)
need = 110 / 210
picks = [("Minnesota at Wisconsin", 37.5, 40.8, 37.0), ("Michigan at Ohio St", 38.5, 45.0, 38.5), ("NDSU at San Jose St", 40.1, 44.0, 40.0),
         ("Sacramento St at Hawaii", 39.7, 44.5, 39.5), ("Pittsburgh at California", 47.3, 51.5, 47.0), ("UCLA at Indiana", 39.5, 45.3, 39.5),
         ("NDSU at New Mexico", 40.3, 45.2, 40.0)]
tot = 0
for name, mkt, own, line in picks:
    out = []
    for w in (0.35, 0.1):
        ours = mkt + w * (own - mkt)
        win, push, lose = lt.probs(ours, line, "over")
        p = win / (win + lose)
        out.append(f"w={w}: {p:.3f} (edge {p-need:+.3f})")
        if w == 0.1:
            tot += 0.5 * (p * 100 / 110 - (1 - p))
    print(f"{name:<26} {'  '.join(out)}")
print(f"expected units on the 7 at weight 0.1: {tot:+.3f}")
