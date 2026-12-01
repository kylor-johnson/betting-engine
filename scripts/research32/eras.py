"""Research 32: has the modern NFL (4th-down aggression, 2024-25 kickoff rules) changed key numbers, Wong teasers, totals and home field?
Read-only. Data: data.nosync/raw/nflverse_games.csv (closing spread_line, total_line, result, season, game_type).
Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research32/eras.py"""
import numpy as np, pandas as pd
G = pd.read_csv("data.nosync/raw/nflverse_games.csv")
G = G[(G.season >= 2010) & G.result.notna() & G.spread_line.notna()].copy()
if "game_type" in G: G = G[G.game_type == "REG"]
G["pts"] = G.home_score + G.away_score
m = G.result.abs()
print("season games  margin=3  =7  =6  =10  =1-2  pts/g  over%  closeTot  home_cover%  home_margin  home_atsmargin  sd(result+line)")
for s, g in G.groupby("season"):
    mm = g.result.abs(); ats = g.result - g.spread_line
    over = (g.pts > g.total_line).sum() / ((g.pts != g.total_line).sum())
    print(f"{s}  {len(g):4d}  {(mm==3).mean():.3f}  {(mm==7).mean():.3f}  {(mm==6).mean():.3f}  {(mm==10).mean():.3f}  {mm.between(1,2).mean():.3f}"
          f"  {g.pts.mean():5.1f}  {over:.3f}  {g.total_line.mean():5.1f}  {(ats>0).sum()/((ats!=0).sum()):.3f}  {g.result.mean():+5.2f}  {ats.mean():+5.2f}  {ats.std():5.2f}")
# Wong legs by season
rows = []
for _, g in G.iterrows():
    for side in ("home", "away"):
        line = -g.spread_line if side == "home" else g.spread_line
        margin = g.result if side == "home" else -g.result
        rows.append(dict(season=g.season, line=line, margin=margin, total=g.total_line))
L = pd.DataFrame(rows)
w = L[(L.line.between(-8.5, -7.5) | L.line.between(1.5, 2.5)) & (L.total <= 49)]
v = w.margin + w.line + 6
print("\nWong legs (total<=49) by season: legs, won%  (break-even 72.4% at -110)")
for s, d in w.assign(v=v).groupby("season"):
    print(f"  {s} {len(d):3d} {(d.v>0).sum()/((d.v!=0).sum()):.3f}")
for lab, lo, hi in (("2018-2023", 2018, 2023), ("2024-2026 (new kickoff)", 2024, 2026)):
    d = w.assign(v=v)[w.season.between(lo, hi)]
    k = (d.v > 0).sum(); n = (d.v != 0).sum(); p = k / n; se = (p * (1 - p) / n) ** .5
    print(f"  {lab}: {k}/{n} = {p:.3f} (95% {p-2*se:.3f} to {p+2*se:.3f})")
    for nm, c in (("favs", d.line < 0), ("dogs", d.line > 0)):
        x = d[c]; print(f"     {nm}: {(x.v>0).sum()}/{(x.v!=0).sum()} = {(x.v>0).sum()/max(1,(x.v!=0).sum()):.3f}")
