"""Why the level is off: the ridge's partial effects against the identity points = possessions x points per possession, and the predicted
league shift from 2024-26 to 2026-27 feature means versus the actual shift."""
import statistics as st
from engine.models import nba_script as ns
from engine.models.script import ridge, predict
rows = ns.build()
use = [r for r in rows if r["games"] >= 3 and ns.vector(r) is not None]
tr = [r for r in use if r["season"] < 2027]; te = [r for r in use if r["season"] == 2027]
coef, mu, sd = m = ridge([ns.vector(r) for r in tr], [r["points"] for r in tr], 50.0)
for j, f in enumerate(ns.FEATURES):
    print(f"{f:<11} per unit {coef[j+1]/sd[j]:+8.2f}   train mean {mu[j]:8.3f}  2026-27 mean {st.mean(ns.vector(r)[j] for r in te):8.3f}")
mt = [st.mean(ns.vector(r)[j] for r in te) for j in range(len(ns.FEATURES))]
print("prediction at training means %.2f, at 2026-27 means %.2f; actual 2026-27 mean %.2f; market implied %.2f" %
      (predict(m, mu), predict(m, mt), st.mean(r["points"] for r in te), st.mean(r["implied"] for r in te)))
# identity check: what a team's points would move by if its own possessions and ppp moved like the league did
dp = mt[0] - mu[0]; dq = mt[1] - mu[1]
print("identity: own poss %+.2f x %.3f + %.1f x own ppp %+.4f = %+.2f points; model's own-side terms give %+.2f" %
      (dp, mu[1], mu[0], dq, dp * mu[1] + mu[0] * dq, coef[1] / sd[0] * dp + coef[2] / sd[1] * dq))
