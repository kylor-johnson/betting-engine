"""Critique nba-props, part 1: re-test decision 0052 on the live NBA props (prop_evals), independently.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/critique-nba-props/retest_0052.py <copy of engine.duckdb>

Declared before running (variants counted in the findings file):
  V1 best fixed blend weight on all graded props, first read per player/stat/game; game-clustered bootstrap SE.
  V2 same, keyed per player/stat/game/line (the 0052 count), first and last read.
  V3 walk-forward: weight and stacking fitted on props whose games ended before day D, scored on day D (no look-ahead).
  V4 the live path: calibrate.fit-style re-centring learned only from earlier-graded props, then the live 0.25 blend.
  V5 subsets: stat, side of the model's lean, news ("out:" in the note), hours before tip at first read, size of the gap, model version.
  V6 closing-line value: does Pinnacle move toward the model between our first and last read? slope of the move on the gap.
"""
from __future__ import annotations

import math
import random
import sys
from collections import defaultdict
from datetime import datetime

import duckdb

sys.path.insert(0, "src")
from engine.models import calibrate  # noqa: E402

random.seed(7)
con = duckdb.connect(sys.argv[1], read_only=True)


def ll(p, y):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))


def logit(p):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def sig(x):
    return 1 / (1 + math.exp(-x))


def dec(a):
    return 1 + a / 100 if a > 0 else 1 + 100 / abs(a)


BASE = """
WITH r AS (
  SELECT *, row_number() OVER (PARTITION BY {key} ORDER BY ts_utc) rf,
            row_number() OVER (PARTITION BY {key} ORDER BY ts_utc DESC) rl,
            count(*) OVER (PARTITION BY {key}) nreads
  FROM prop_evals WHERE sport='NBA' AND market_p_over IS NOT NULL AND model_p_over IS NOT NULL
    AND over_price IS NOT NULL AND under_price IS NOT NULL AND ts_utc < CAST(replace(start_utc,'Z','') AS TIMESTAMP))
SELECT f.player_id, f.player, f.stat, f.line, f.start_utc, f.home, f.away, f.ts_utc, f.market_p_over, f.model_p_over,
       f.over_price, f.under_price, f.news, f.model_version, l.market_p_over AS last_mkt, l.line AS last_line, l.ts_utc AS last_ts,
       l.model_p_over AS last_model, f.outcome, f.projection, f.model_median, f.nreads
FROM r f JOIN r l ON {join} AND l.rl = 1
WHERE f.rf = 1 AND f.outcome IS NOT NULL AND f.outcome <> f.line
"""
K1 = "player_id, stat, start_utc"
J1 = "f.player_id=l.player_id AND f.stat=l.stat AND f.start_utc=l.start_utc"
K2 = "player_id, stat, start_utc, line"
J2 = J1 + " AND f.line=l.line"
cols = ["pid", "player", "stat", "line", "start", "home", "away", "ts", "mkt", "mod", "po", "pu", "news", "ver", "last_mkt",
        "last_line", "last_ts", "last_mod", "out", "proj", "med", "nreads"]


def load(key, join):
    rows = [dict(zip(cols, r)) for r in con.execute(BASE.format(key=key, join=join)).fetchall()]
    for r in rows:
        r["y"] = 1 if r["out"] > r["line"] else 0
        r["game"] = (r["home"], r["away"], r["start"][:10])
        st = datetime.fromisoformat(r["start"].replace("Z", ""))
        r["hours"] = (st - r["ts"]).total_seconds() / 3600
        r["day"] = r["start"][:10]
        r["news_out"] = "out:" in (r["news"] or "")
    return rows


def blend_ll(rows, w, which="mod"):
    return sum(ll(r["mkt"] + w * (r[which] - r["mkt"]), r["y"]) for r in rows) / len(rows)


def best_w(rows, which="mod"):
    return min((blend_ll(rows, w / 100, which), w / 100) for w in range(0, 101))


def boot_gain(rows, w, B=400):
    """Game-clustered bootstrap of (Pinnacle log loss - blend log loss) at weight w, x1000. + = blend better."""
    by = defaultdict(list)
    for r in rows:
        by[r["game"]].append(r)
    games = list(by)
    vals = []
    for _ in range(B):
        s = [r for g in (random.choice(games) for _ in games) for r in by[g]]
        vals.append(1000 * (sum(ll(r["mkt"], r["y"]) for r in s) - sum(ll(r["mkt"] + w * (r["mod"] - r["mkt"]), r["y"]) for r in s)) / len(s))
    m = sum(vals) / B
    return m, (sum((v - m) ** 2 for v in vals) / (B - 1)) ** 0.5


def boot_bestw(rows, B=200):
    by = defaultdict(list)
    for r in rows:
        by[r["game"]].append(r)
    games = list(by)
    ws = []
    for _ in range(B):
        s = [r for g in (random.choice(games) for _ in games) for r in by[g]]
        ws.append(min((sum(ll(r["mkt"] + w / 50 * (r["mod"] - r["mkt"]), r["y"]) for r in s), w / 50) for w in range(0, 26))[1])
    ws.sort()
    return ws[int(0.05 * B)], ws[int(0.5 * B)], ws[int(0.95 * B)]


def summary(rows, label):
    n = len(rows)
    lp = sum(ll(r["mkt"], r["y"]) for r in rows) / n
    lm = sum(ll(r["mod"], r["y"]) for r in rows) / n
    l25 = blend_ll(rows, 0.25)
    bw = best_w(rows)
    print(f"{label}: n={n} games={len({r['game'] for r in rows})} | Pinnacle {lp:.4f} model {lm:.4f} live-0.25 {l25:.4f} best w={bw[1]:.2f} ({bw[0]:.4f})"
          f" | mean p_over model {sum(r['mod'] for r in rows)/n:.3f} pin {sum(r['mkt'] for r in rows)/n:.3f} hit {sum(r['y'] for r in rows)/n:.3f}")
    return bw


print("=== V1/V2: fixed weights ===")
R1 = load(K1, J1)
R2 = load(K2, J2)
bw = summary(R1, "V1 first read per player/stat/game")
g, se = boot_gain(R1, 0.25)
print(f"   live 0.25 vs Pinnacle, gain x1000 = {g:+.2f} ± {se:.2f} (game-clustered)")
g, se = boot_gain(R1, bw[1])
print(f"   at best w {bw[1]:.2f}: gain x1000 = {g:+.2f} ± {se:.2f} (in-sample, optimistic)")
print("   best-w bootstrap 5/50/95%:", boot_bestw(R1))
summary(R2, "V2 first read per player/stat/game/line")
R2L = [dict(r, mkt=r["last_mkt"], mod=r["last_mod"]) for r in R2]
summary(R2L, "V2 last read before tip, same line")
for ver in sorted({r["ver"] for r in R1}):
    summary([r for r in R1 if r["ver"] == ver], f"   version {ver}")

print("\n=== V3: walk-forward by day (fit on days before, score this day) ===")
days = sorted({r["day"] for r in R1})
tot = defaultdict(float)
n_scored = 0
wlog = []
for d in days:
    train = [r for r in R1 if r["day"] < d]
    test = [r for r in R1 if r["day"] == d]
    if len(train) < 300:
        continue
    w = best_w(train)[1]
    # stacking: logit(y) = a + b logit(pin) + c (logit(model)-logit(pin)), fitted by gradient steps on train
    a, b, c = 0.0, 1.0, 0.0
    for _ in range(300):
        ga = gb = gc = 0.0
        for r in train:
            x1, x2 = logit(r["mkt"]), logit(r["mod"]) - logit(r["mkt"])
            e = r["y"] - sig(a + b * x1 + c * x2)
            ga += e; gb += e * x1; gc += e * x2
        k = 1.0 / len(train)
        a += k * ga; b += k * gb; c += k * gc
    shifts = calibrate.fit_rows([(r["stat"], r["mod"], r["y"]) for r in train])
    wlog.append((d, len(train), round(w, 2), round(c, 3)))
    for r in test:
        n_scored += 1
        tot["pin"] += ll(r["mkt"], r["y"])
        tot["model"] += ll(r["mod"], r["y"])
        tot["wf_w"] += ll(r["mkt"] + w * (r["mod"] - r["mkt"]), r["y"])
        tot["stack"] += ll(sig(a + b * logit(r["mkt"]) + c * (logit(r["mod"]) - logit(r["mkt"]))), r["y"])
        mc = calibrate.apply(r["mod"], shifts, r["stat"])
        tot["live_recentred_0.25"] += ll(r["mkt"] + 0.25 * (mc - r["mkt"]), r["y"])
        tot["recentred_model"] += ll(mc, r["y"])
        r["mod_rc"] = mc
for k, v in tot.items():
    print(f"   {k:22s} {v / n_scored:.4f}  (diff vs Pinnacle x1000 {1000 * (tot['pin'] - v) / n_scored:+.2f})")
print(f"   scored {n_scored} props on {len(wlog)} days; daily fitted (day, n_train, w, stack c):", wlog)

print("\n=== V5: subsets (first read, raw model; best w in-sample, and gain at w=0.25 / at recentred 0.25) ===")


def sub(label, rows):
    if len(rows) < 80:
        print(f"   {label}: n={len(rows)} too few")
        return
    n = len(rows)
    lp = sum(ll(r["mkt"], r["y"]) for r in rows) / n
    bw = best_w(rows)
    g, se = boot_gain(rows, 0.25, B=200)
    rc = [r for r in rows if "mod_rc" in r]
    grc = (1000 * sum(ll(r["mkt"], r["y"]) - ll(r["mkt"] + 0.25 * (r["mod_rc"] - r["mkt"]), r["y"]) for r in rc) / len(rc)) if rc else float("nan")
    print(f"   {label:38s} n={n:5d} Pin {lp:.4f} best w {bw[1]:.2f} | gain@0.25 {g:+6.2f}±{se:4.2f} | recentred gain@0.25 {grc:+6.2f} (n={len(rc)})"
          f" | model-pin {sum(r['mod']-r['mkt'] for r in rows)/n:+.3f} hit-pin {sum(r['y']-r['mkt'] for r in rows)/n:+.3f}")


for s in ("pts", "reb", "ast", "fg3m", "pra"):
    sub(f"stat {s}", [r for r in R1 if r["stat"] == s])
sub("model leans over (mod>mkt)", [r for r in R1 if r["mod"] > r["mkt"]])
sub("model leans under", [r for r in R1 if r["mod"] < r["mkt"]])
sub("news: teammate out in note", [r for r in R1 if r["news_out"]])
sub("no teammate-out note", [r for r in R1 if not r["news_out"]])
for lo, hi in ((0, 2), (2, 6), (6, 12), (12, 48)):
    sub(f"first read {lo}-{hi}h before tip", [r for r in R1 if lo <= r["hours"] < hi])
for lo, hi in ((0, .05), (.05, .10), (.10, .20), (.20, 1)):
    sub(f"|gap| {lo:.2f}-{hi:.2f}", [r for r in R1 if lo <= abs(r["mod"] - r["mkt"]) < hi])

print("\n=== V6: does Pinnacle move toward the model? (first read -> last read before tip, same line only) ===")
for label, rows in (("all", R2), ("news out", [r for r in R2 if r["news_out"]]), ("no news", [r for r in R2 if not r["news_out"]]),
                    ("first read 6h+ before tip", [r for r in R2 if r["hours"] >= 6])):
    rows = [r for r in rows if r["last_ts"] > r["ts"]]
    if len(rows) < 50:
        continue
    xs = [r["mod"] - r["mkt"] for r in rows]
    ys = [r["last_mkt"] - r["mkt"] for r in rows]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    res = [y - my - slope * (x - mx) for x, y in zip(xs, ys)]
    se = (sum(e * e for e in res) / (len(xs) - 2) / sxx) ** 0.5
    big = [(x, y) for x, y in zip(xs, ys) if abs(x) >= 0.05]
    toward = sum(y * (1 if x > 0 else -1) for x, y in big) / max(1, len(big))
    print(f"   {label:28s} n={len(rows)} slope of Pinnacle move on model gap {slope:+.3f} ± {se:.3f}; "
          f"on 5%+ gaps Pinnacle moved toward model by {100 * toward:+.2f} pts (n={len(big)})")

print("\n=== Flat bets at Pinnacle price where raw model beats price by 5%+ (the 0052 'disagreements' shape, first read per line) ===")
for label, rows in (("all", R2), ("news out", [r for r in R2 if r["news_out"]])):
    n = w = 0; u = 0.0; claimed = 0.0
    for r in rows:
        for side, p, price, yy in (("o", r["mod"], r["po"], r["y"]), ("u", 1 - r["mod"], r["pu"], 1 - r["y"])):
            e = p - 1 / dec(price)
            if e >= 0.05:
                n += 1; w += yy; claimed += e
                u += (dec(price) - 1) if yy else -1
    if n:
        print(f"   {label}: {n} bets, {w}-{n - w} ({100 * w / n:.1f}%), {u:+.1f} units ({100 * u / n:+.1f}% ROI, luck ±{100 * 1.0 / n ** 0.5:.1f}%), claimed edge {100 * claimed / n:.1f}%")
