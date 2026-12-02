"""Does forecast wind add anything over the CLOSING total since 2024? And what the live term (slope -0.273 above 6 mph, added to own, blended
at 0.35) does to the held-out bets. Weather cache is a scratch copy; no network writes into the repo."""
import math, pickle, sys
from pathlib import Path
from engine.models import weather, wind_totals, script
S = sys.argv[1]
weather.CACHE = Path(S) / "weather"
gs = wind_totals.outdoor_games(2015)
wind_totals.attach_weather(gs, forecast=True)
have = [g for g in gs if g.wind is not None]
fc = [g for g in have if g.fwind is not None]
print("outdoor games with reanalysis", len(have), "with day-before forecast", len(fc), "seasons", sorted({g.season for g in fc}))
def reg(pairs):
    xs, ys = zip(*pairs); n = len(xs); mx, my = sum(xs)/n, sum(ys)/n
    sxx = sum((x-mx)**2 for x in xs)
    if not sxx: return 0, 0, n
    b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sxx
    se = math.sqrt(sum((y-my-b*(x-mx))**2 for x, y in zip(xs, ys))/(n-2)/sxx)
    return b, se, n
# 1) slope of (actual - close) on max(0, wind - 6): reanalysis by era, forecast 2024+
for lo, hi in ((2010, 2018), (2019, 2023), (2024, 2026)):
    b, se, n = reg([(max(0, g.wind - 6), g.actual - g.close) for g in have if lo <= g.season <= hi])
    print(f"actual wind, {lo}-{hi}: slope of (actual - close) per mph above 6: {b:+.3f} ± {se:.3f} (n {n})")
b, se, n = reg([(max(0, g.fwind - 6), g.actual - g.close) for g in fc])
print(f"FORECAST wind, 2024-2026: slope of (actual - close) per mph above 6: {b:+.3f} ± {se:.3f} (n {n})")
for k in (10, 12, 15):
    sel = [g for g in fc if g.fwind >= k]
    w = sum(g.actual < g.close for g in sel); l = sum(g.actual > g.close for g in sel)
    print(f"  forecast wind >= {k} mph: unders {w}-{l} at the close; mean actual-close {sum(g.actual-g.close for g in sel)/max(1,len(sel)):+.2f}")
# 2) wind_totals' own walk-forward with forecast (Conditionals model)
r = wind_totals.walk_forward(gs, 2024, use_forecast=True)
print("wind_totals walk-forward on forecasts 2024-2026:", r["games"], "games; mse close", r["mse_close"], "model", r["mse_model"], r["records"])
# 3) held-out script own total + live forecast term: does it change totals bets at the close?
res = pickle.load(open(f"{S}/wf.pkl", "rb"))
fw = {g.game_id: g.fwind for g in fc}
G = [g for g in res["game"] if g["game_id"] in fw]
for label, add in (("own without wind", lambda g: 0.0), ("own + live wind term", lambda g: script.forecast_wind_points(fw[g["game_id"]]))):
    xs = [(g["own_total"] + add(g) - g["total"], g["actual_total"] - g["total"]) for g in G]
    b, se, n = reg(xs)
    mse = sum((g["own_total"] + add(g) - g["actual_total"])**2 for g in G)/len(G)
    print(f"{label}: outdoor forecast games n {n}; mse of own {mse:.2f}; slope (actual-close) on (own-close) {b:+.3f} ± {se:.3f}")
print("mse of close on same games", round(sum((g["total"]-g["actual_total"])**2 for g in G)/len(G), 2))
