"""Research 33, part 2: does Wagerhouse lag Pinnacle in a way we can bet? (the charter's one hypothesis, option c).

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research33/chase.py /path/to/copy/engine.duckdb

No look-ahead. At each stored read where Pinnacle's line moved by at least THR since its previous read (within 3 hours), and Wagerhouse
at that same read is still at least 0.5 better than Pinnacle's new line for the side Pinnacle moved toward, take Wagerhouse's line and
price. First trigger per game and market only. Graded as closing-line value after Wagerhouse's price against Pinnacle's last read before
the start (same scale as playbook.clv_after_price). Variants: THR 0.5, 1.0, 1.5 (3 per sport and market; every one is printed).
"""
import math
import sys
from collections import defaultdict
from datetime import timedelta

import os
from pathlib import Path

import duckdb

from engine import config, clv

# Landing tables read data.nosync/raw (nflverse, CFBD cache). Point them at a copy so nothing is written into the project folder.
if os.environ.get("R33_DATA"):
    config.DATA = Path(os.environ["R33_DATA"])
from engine.picks.playbook import chance_needed


def main(path):
    cfg = config.load_config()
    con = duckdb.connect(path, read_only=True)
    rows = con.execute("""SELECT ts_utc, source, sport, event_id, start_utc, home_spread, home_spread_price, away_spread_price, total, over_price, under_price
                          FROM line_snapshots WHERE source IN ('pinnacle','wagerhouse') AND ts_utc < start_utc ORDER BY ts_utc""").fetchall()
    pin, wh = defaultdict(list), {}
    for r in rows:
        if r[1] == "pinnacle":
            pin[(r[2], r[3])].append(r)
        else:
            wh[(r[2], r[3], r[0])] = r
    print("| sport | market | Pinnacle move ≥ | bets | gain vs Pinnacle's new line (before price) |CLV after price at close |")
    print("|---|---|---|---|---|---|")
    for thr in (0.5, 1.0, 1.5):
        out = defaultdict(list)
        for (sport, eid), ps in pin.items():
            close = ps[-1]
            done = set()
            for a, b in zip(ps, ps[1:]):
                if b[0] - a[0] > timedelta(hours=3) or b[0] == close[0]:
                    continue
                w = wh.get((sport, eid, b[0]))
                if w is None:
                    continue
                for market, idx, pidx in (("spread", 5, (6, 7)), ("total", 8, (9, 10))):
                    if market in done or a[idx] is None or b[idx] is None or w[idx] is None or close[idx] is None:
                        continue
                    d = b[idx] - a[idx]
                    if abs(d) < thr:
                        continue
                    if market == "spread":
                        side = "home" if d < 0 else "away"      # home spread fell: home got stronger
                        better = (w[idx] - b[idx]) if side == "home" else (b[idx] - w[idx])
                        price = w[pidx[0]] if side == "home" else w[pidx[1]]
                    else:
                        side = "over" if d > 0 else "under"
                        better = (b[idx] - w[idx]) if side == "over" else (w[idx] - b[idx])
                        price = w[pidx[0]] if side == "over" else w[pidx[1]]
                    if better < 0.5 or price is None:
                        continue
                    done.add(market)
                    at_issue = clv.chance(cfg, sport, market, side, w[idx], b[idx])
                    at_close = clv.chance(cfg, sport, market, side, w[idx], close[idx])
                    if at_issue is None or at_close is None:
                        continue
                    out[(sport, market)].append((at_issue, at_close + 0.5 - chance_needed(price)))
        big = [x for v in out.values() for x in v if x[0] >= 0.03]
        if big:
            m = sum(x[1] for x in big) / len(big)
            sd = math.sqrt(sum((x[1] - m) ** 2 for x in big) / (len(big) - 1))
            print(f"| all | gap worth 3%+ when seen | {thr} | {len(big)} | {100*sum(x[0] for x in big)/len(big):+.1f}% | {100*m:+.1f}% (±{200*sd/math.sqrt(len(big)):.1f}) |")
        allx = [x for v in out.values() for x in v]
        m = sum(x[1] for x in allx) / len(allx)
        sd = math.sqrt(sum((x[1] - m) ** 2 for x in allx) / (len(allx) - 1))
        print(f"| all | pooled | {thr} | {len(allx)} | {100*sum(x[0] for x in allx)/len(allx):+.1f}% | {100*m:+.1f}% (±{200*sd/math.sqrt(len(allx)):.1f}) |")
        for k in sorted(out):
            xs = out[k]
            n = len(xs)
            def ms(v):
                m = sum(v) / n
                sd = math.sqrt(sum((x - m) ** 2 for x in v) / (n - 1)) if n > 1 else 0
                return m, 2 * sd / math.sqrt(n) if n > 1 else float("nan")
            g, gr = ms([x[0] for x in xs]); c, cr = ms([x[1] for x in xs])
            print(f"| {k[0]} | {k[1]} | {thr} | {n} | {100*g:+.1f}% | {100*c:+.1f}% (±{100*cr:.1f}) |")


if __name__ == "__main__":
    main(sys.argv[1])
