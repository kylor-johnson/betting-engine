"""Is the props model's distribution (500 nearest player-games) honest, including at the tails? Walk-forward, no market needed.

For each test season S in (2024, 2025, 2026 to date) the model is built exactly as `props.Model(S)` builds it (decay, alpha and the
news multipliers fitted on 2019..S-1; the neighbour pool from those seasons), then every role player-game in S is priced at fixed lines:
- counts: the median, and median -2, -1, +1, +2 (x.5 lines); touchdowns and passing TDs at 0.5, 1.5, 2.5;
- yards: median x 0.5, 0.75, 1.0, 1.25, 1.5 (x.5 lines).
Reported: said vs happened per stat, per line position (short line / at median / long line), per probability bucket, with the
standard error of each "happened". Variants declared up front: none beyond this grid.
"""
import math
import pickle
import sys
from collections import defaultdict

sys.path.insert(0, "src")
from engine.models import props, props_news  # noqa: E402

OUT = sys.argv[1]
rows = props.load_rows(2026)
recs = props.history_projections(rows, props.load_out_reports(2026))
res = []
for S in (2024, 2025, 2026):
    train = [r for r in recs if props.FIRST_SEASON < r["row"]["season"] < S]
    test = [r for r in recs if r["row"]["season"] == S]
    for stat in props.STATS:
        d, a = props.fit_stat(train, stat)
        pool = [r for r in train if d in r["by_decay"] and props.ROLE[stat](r["by_decay"][d][0])]
        npar = props_news.fit([(props._proj_one(r, stat, d, a), r["news"], float(r["row"][stat])) for r in pool], stat) \
            if stat in props.NEWS_STATS else props_news.NO_NEWS
        dist = props.Distribution([(props._proj_one(r, stat, d, a) * props_news.factor(r["news"], stat, npar), float(r["row"][stat]))
                                   for r in pool], props.KIND[stat])
        kind = props.KIND[stat]
        for r in test:
            if d not in r["by_decay"] or not props.ROLE[stat](r["by_decay"][d][0]):
                continue
            proj = props._proj_one(r, stat, d, a) * props_news.factor(r["news"], stat, npar)
            o = sorted(dist.outcomes(proj))
            med = o[len(o) // 2]
            actual = float(r["row"][stat])
            if stat in ("tds", "passing_tds"):
                lines = [(0.5, "0.5"), (1.5, "1.5"), (2.5, "2.5")]
            elif kind == "count":
                lines = [(math.floor(med + k) + 0.5, pos) for k, pos in ((-2, "short2"), (-1, "short1"), (0, "median"), (1, "long1"), (2, "long2"))]
            else:
                lines = [(math.floor(med * m) + 0.5, pos) for m, pos in ((0.5, "x0.5"), (0.75, "x0.75"), (1.0, "median"), (1.25, "x1.25"), (1.5, "x1.5"))]
            for line, pos in lines:
                if line < 0:
                    continue
                over = sum(1 for x in o if x > line)
                push = sum(1 for x in o if x == line)
                p = over / max(1, len(o) - push)
                res.append((S, stat, pos, p, 1 if actual > line else 0, med, proj))
        print(S, stat, d, a, npar, flush=True)
pickle.dump(res, open(OUT, "wb"))
print("rows", len(res))
