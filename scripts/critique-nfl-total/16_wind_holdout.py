"""Declared before running: forecast wind against the CLOSE, slope above 6 mph fitted on 2024-2025, judged on 2026 (squared error and
unders at the close when the adjustment is 1+ point)."""
import math, sys
from pathlib import Path
from engine.models import weather, wind_totals
weather.CACHE = Path(sys.argv[1]) / "weather"
gs = wind_totals.outdoor_games(2024)
wind_totals.attach_weather(gs, forecast=True)
fc = [g for g in gs if g.fwind is not None]
fit = [g for g in fc if g.season in (2024, 2025)]; te = [g for g in fc if g.season == 2026]
xs = [max(0, g.fwind - 6) for g in fit]; ys = [g.actual - g.close for g in fit]
mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
base = sum((g.actual - g.close)**2 for g in te)/len(te)
withw = sum((g.actual - g.close - b*max(0, g.fwind - 6))**2 for g in te)/len(te)
u = [g for g in te if b*max(0, g.fwind - 6) <= -1]
w = sum(g.actual < g.close for g in u); l = sum(g.actual > g.close for g in u)
print(f"fit 2024-25 n={len(fit)} slope {b:+.3f}/mph above 6; 2026 n={len(te)}: mse close {base:.2f}, close+wind {withw:.2f}; unders at adj<=-1: {w}-{l}")
