"""Critique nba-spread: what history is on disk and how the market's close fared."""
import statistics as st
from collections import defaultdict
from engine.models import nba_data
g = nba_data.load()
by = defaultdict(list)
for x in g:
    by[x["season"]].append(x)
for s, xs in sorted(by.items()):
    wl = [x for x in xs if x.get("home_spread") is not None and x.get("total") is not None and x.get("players")]
    pts = []
    res = []
    for x in wl:
        h = sum(p.get("pts", 0) for p in x["players"] if p["team"] == x["home"])
        a = sum(p.get("pts", 0) for p in x["players"] if p["team"] == x["away"])
        pts.append(h + a - x["total"])
        res.append((h - a) + x["home_spread"])
    print(s, len(xs), "with lines", len(wl), "dates", xs[0]["date"], xs[-1]["date"],
          "total-close mean %.2f" % st.mean(pts) if pts else "", "margin vs close mean %.2f sd %.2f" % (st.mean(res), st.pstdev(res)) if res else "")
