"""Research 36: does a "who's out" input fix the tracked NBA game model? (Kylor, Dec 2: "yes to both", research 35 option 2.)

Absences come from research 35 (scripts/research35/nba_player_value.py): a regular = 25+ minutes a game over 5+ games for the team this
season; "out" = a regular with no minutes in this game who is still the team's; value V = his shrunk impact per minute above replacement x
his minutes, all from EARLIER games. Added to each NBA script team row (src/engine/models/nba_script.py):
  out_n / opp_out_n   the count of the team's / the opponent's regulars out;
  out_v / opp_out_v   the sum of their values.

Variants, declared before running (4, no others tried):
  live        the live NBA script inputs;
  counts      live + out_n, opp_out_n;
  counts+v    live + out_n, opp_out_n, out_v, opp_out_v;
  counts+v+level   counts+v plus research 29's level fix (add the average market-minus-ours over this season's earlier team-games).
Protocol as research 29 (scripts/research29/fixes.py): ridge (lambda 50) fitted on seasons before the test season; test seasons 2025-26
and 2026-27; every variant scored only after the first 200 team-games of the season. Live pick rule as research 27's replay: blend 0.25
side, 0.35 total, 0.4 team total, 3% minimum edge, CHECK distances held, one pick a game, bets at the close.
Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research36/nba_whos_out.py
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict
from statistics import mean

sys.path.insert(0, "src")
sys.path.insert(0, "scripts/research27")
sys.path.insert(0, "scripts/research35")
import nba_player_value as r35  # noqa: E402
import replay  # noqa: E402

from engine.models import nba_script  # noqa: E402
from engine.models.script import fit_weight, predict, ridge  # noqa: E402

TEST = (2026, 2027)
WARM = 200
BASE = nba_script.FEATURES
VARIANTS = {"live": (BASE, False), "counts": (BASE + ("out_n", "opp_out_n"), False),
            "counts+v": (BASE + ("out_n", "opp_out_n", "out_v", "opp_out_v"), False),
            "counts+v+level": (BASE + ("out_n", "opp_out_n", "out_v", "opp_out_v"), True)}


def rows_with_absences() -> list[dict]:
    outs = {}
    for g, info in r35.build():
        for team, lst in info.items():
            outs[(g["event_id"], team)] = (len(lst), sum(o["V"] for o in lst))
    rows = [r for r in nba_script.build() if r["games"] >= 3]
    for r in rows:
        n, v = outs.get((r["event_id"], r["team"]), (0, 0.0))
        on, ov = outs.get((r["event_id"], r["opp"]), (0, 0.0))
        r.update(out_n=n, out_v=v, opp_out_n=on, opp_out_v=ov)
    return rows


def vec(feats):
    def f(r):
        x = [r.get(k) for k in feats]
        return None if any(v is None for v in x) else [float(v) for v in x]
    return f


def se(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v))


def run(rows, feats, level):
    v = vec(feats)
    use = [r for r in rows if v(r) is not None]
    scored, blends = [], {}
    for s in TEST:
        tr = [r for r in use if r["season"] < s]
        te = [r for r in use if r["season"] == s]
        m = ridge([v(r) for r in tr], [r["points"] for r in tr], 50.0)
        # blend weights the data would have chosen then: fitted on the last training season with a model trained before it
        itr, ite = [r for r in tr if r["season"] < s - 1], [r for r in tr if r["season"] == s - 1]
        inner = ridge([v(r) for r in itr], [r["points"] for r in itr], 50.0)
        gi = replay._pair(ite, [predict(inner, v(r)) for r in ite], "event_id", "home")
        blends[s] = {"team_total": fit_weight([o for g in gi for o in (g["own_h"], g["own_a"])], [x for g in gi for x in (g["imp_h"], g["imp_a"])],
                                              [p for g in gi for p in (g["pts_h"], g["pts_a"])]),
                     "total": fit_weight([g["own_h"] + g["own_a"] for g in gi], [g["total"] for g in gi], [g["pts_h"] + g["pts_a"] for g in gi]),
                     "side": fit_weight([g["own_h"] - g["own_a"] for g in gi], [g["margin"] for g in gi], [g["pts_h"] - g["pts_a"] for g in gi])}
        own = [predict(m, v(r)) for r in te]
        seen_m, n = 0.0, 0
        for r, o in zip(te, own):                 # build order = day by day: only earlier rows inform the level
            o2 = o + (seen_m / n if level and n else 0.0)
            if n >= WARM:
                scored.append((r, o2))
            seen_m += r["implied"] - o
            n += 1
    return scored, blends


def weight(pairs):
    d = [o - r["implied"] for r, o in pairs]
    y = [r["points"] - r["implied"] for r, o in pairs]
    sxx = sum(x * x for x in d)
    w = sum(a * b for a, b in zip(d, y)) / sxx
    return w, math.sqrt(sum((b - w * a) ** 2 for a, b in zip(d, y)) / (len(d) - 1) / sxx)


def rec(res):
    w, l = sum(x > 0 for x in res), sum(x < 0 for x in res)
    n = w + l
    if not n:
        return "no picks"
    luck = 1.96 * math.sqrt(replay.NEED * (1 - replay.NEED) / n)
    return f"{w}-{l} {w / n:.1%} (needs {replay.NEED:.1%}, luck ±{luck:.1%}) {w * replay.WIN_UNITS - l:+.1f}u"


def main():
    rows = rows_with_absences()
    print(f"team-games {len(rows)}; with a regular out {sum(r['out_n'] > 0 for r in rows)}; mean out per team-game {mean(r['out_n'] for r in rows):.2f}")
    for name, (feats, level) in VARIANTS.items():
        pairs, blends = run(rows, feats, level)
        w, wse = weight(pairs)
        own_tp = mean((o - r["points"]) ** 2 for r, o in pairs)
        mkt_tp = mean((r["implied"] - r["points"]) ** 2 for r, o in pairs)
        bias = mean(o - r["implied"] for r, o in pairs)
        games = replay._pair([r for r, _ in pairs], [o for _, o in pairs], "event_id", "home")
        side_own = mean(((g["own_h"] - g["own_a"]) - (g["pts_h"] - g["pts_a"])) ** 2 for g in games)
        side_mkt = mean((g["margin"] - (g["pts_h"] - g["pts_a"])) ** 2 for g in games)
        tot_own = mean(((g["own_h"] + g["own_a"]) - (g["pts_h"] + g["pts_a"])) ** 2 for g in games)
        tot_mkt = mean((g["total"] - (g["pts_h"] + g["pts_a"])) ** 2 for g in games)
        # weights against the market for side and total on the test games (unclipped, with standard errors)
        def wfit(xs, ys):
            sxx = sum(a * a for a in xs)
            ww = sum(a * b for a, b in zip(xs, ys)) / sxx
            return ww, math.sqrt(sum((b - ww * a) ** 2 for a, b in zip(xs, ys)) / (len(xs) - 1) / sxx)
        ws = wfit([(g["own_h"] - g["own_a"]) - g["margin"] for g in games], [(g["pts_h"] - g["pts_a"]) - g["margin"] for g in games])
        wt = wfit([(g["own_h"] + g["own_a"]) - g["total"] for g in games], [(g["pts_h"] + g["pts_a"]) - g["total"] for g in games])
        print(f"\n== {name}: team-games {len(pairs)}, games {len(games)}, ours minus market {bias:+.2f}")
        print(f"   weight on ours (result - market = w x (ours - market)): team points {w:+.3f} ± {wse:.3f}; side {ws[0]:+.3f} ± {ws[1]:.3f}; total {wt[0]:+.3f} ± {wt[1]:.3f}")
        print(f"   squared error, ours / market: team points {own_tp:.1f} / {mkt_tp:.1f}; side {side_own:.1f} / {side_mkt:.1f}; total {tot_own:.1f} / {tot_mkt:.1f}")
        print(f"   blend weights fitted one season back (what live would have chosen): " +
              "; ".join(f"{s}: side {b['side']:.2f}, total {b['total']:.2f}, team total {b['team_total']:.2f}" for s, b in blends.items()))
        picks = []
        for s in TEST:
            gs = [g for g in replay._pair([r for r, _ in pairs if r["season"] == s], [o for r, o in pairs if r["season"] == s], "event_id", "home")]
            lands = replay.landings("NBA", s)
            for g in gs:
                picks += replay.picks_for({**g, "fitted": None}, "NBA", {**replay.LIVE, "clear_checks": False, "one_per_game": True}, lands)
        overs = [c for c in picks if c["market"] != "side" and c["side"].endswith("over")]
        unders = [c for c in picks if c["market"] != "side" and c["side"].endswith("under")]
        print(f"   live rule at the close: {len(picks)} picks; {len(overs)} overs, {len(unders)} unders, {len(picks) - len(overs) - len(unders)} sides; "
              f"all {rec([c['result'] for c in picks])}")
        for m in ("side", "total", "team_total"):
            print(f"      {m:10}: {rec([c['result'] for c in picks if c['market'] == m])}")


if __name__ == "__main__":
    main()
