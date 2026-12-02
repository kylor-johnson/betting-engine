"""Do low college totals go over? Over rate and mean (points - close) by season and total band, from the cached closes. Read-only."""
import math
from collections import defaultdict
from engine.models import openers
games = [g for g in openers.cfb_games(2021) if g.close_total is not None and g.points is not None]
print("fields:", [k for k in vars(games[0])][:30])
b = defaultdict(list)
for g in games:
    band = "<42" if g.close_total < 42 else "42-48" if g.close_total < 48.5 else "48.5-54" if g.close_total < 54.5 else "54.5+"
    b[(g.season, band)].append(g.points - g.close_total)
    b[("all", band)].append(g.points - g.close_total)
for k in sorted(b, key=str):
    v = b[k]
    o = sum(x > 0 for x in v); u = sum(x < 0 for x in v)
    m = sum(v) / len(v); se = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v))
    print(k, f"n {len(v)} mean {m:+.2f} ± {2*se:.2f}  over {o}-{u} ({o/(o+u):.1%})")
