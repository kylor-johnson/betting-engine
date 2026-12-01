"""Research 33, part 4: props forward test to Dec 1 (prop_evals, every hourly read since Nov 22).

Usage: uv run python scripts/research33/props_forward.py /path/to/copy/engine.duckdb

For each player/stat/line, the FIRST graded read only (one row per prop, ordered by time: research 24 found the old dedupe unordered).
Compares Pinnacle's no-vig chance with the live blend (NFL 0.15, NBA 0.25 on the model) by log loss, with a paired 2-SE range.
Also: of props where the blend disagrees with Pinnacle by 4%+ (the minimum edge), the side's win rate against Pinnacle's own chance.
Wagerhouse prop prices are not readable (Bet Builder), so no result here is after Wagerhouse's price.
"""
import math
import sys

import duckdb

W = {"NFL": 0.15, "NBA": 0.25}


def main(path):
    con = duckdb.connect(path, read_only=True)
    rows = con.execute("""SELECT sport, market_p_over, model_p_over, outcome, line FROM (
                            SELECT *, row_number() OVER (PARTITION BY sport, player_id, stat, line, start_utc ORDER BY ts_utc) rn
                            FROM prop_evals WHERE outcome IS NOT NULL AND market_p_over IS NOT NULL AND model_p_over IS NOT NULL) WHERE rn = 1""").fetchall()
    for sport in ("NFL", "NBA"):
        sub = [r for r in rows if r[0] == sport]
        if not sub:
            continue
        d, picks = [], []
        for _, m, mo, out, line in sub:
            if out == line:
                continue
            y = 1 if out > line else 0
            b = W[sport] * mo + (1 - W[sport]) * m
            ll = lambda p: -(y * math.log(min(max(p, 1e-6), 1 - 1e-6)) + (1 - y) * math.log(min(max(1 - p, 1e-6), 1 - 1e-6)))
            d.append(ll(m) - ll(b))           # + = blend better
            if abs(b - m) >= 0.04:
                over = b > m
                picks.append(((y == 1) == over, m if over else 1 - m))
        n = len(d)
        mu = sum(d) / n
        sd = math.sqrt(sum((x - mu) ** 2 for x in d) / (n - 1))
        w = sum(p[0] for p in picks)
        exp = sum(p[1] for p in picks)
        k = len(picks)
        print(f"{sport}: {n} props graded (first read). Blend log-loss gain vs Pinnacle {mu:+.4f} (±{2*sd/math.sqrt(n):.4f}). "
              f"Disagree 4%+: {k}, won {w} ({w/k:.1%}) vs Pinnacle expected {exp/k:.1%} (luck ±{200*math.sqrt(exp/k*(1-exp/k)/k):.1f} pts)" if k else "")


if __name__ == "__main__":
    main(sys.argv[1])
