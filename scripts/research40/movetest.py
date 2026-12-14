"""Research 40 addendum: the move test. Does our own number (before it is blended toward the market) predict where Pinnacle's line goes
between the minute we first priced a game and the close? Read-only, on a copy of the database.

For every candidate the engine logged (one row per game and market; props one per player, stat and game):
    disagreement d = our number - the market's number when first seen
    move         m = Pinnacle's close - the market's number when first seen
Fitted m = b * d (least squares through 0). b = the share of our disagreement the market later agreed with. 0 = the model knows nothing the
market doesn't learn anyway; above 0 beyond luck = the model sees something first. The same fit on the final score (the self-review's weight)
is shown beside it, to compare how much noise each yardstick carries.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/movetest.py
"""
from __future__ import annotations

import math
import os
from collections import defaultdict

import duckdb

DB = os.environ.get("R40_DB", "/private/tmp/claude-501/s/100019774370/scratchpad/engine.duckdb")


def fit(ds, ys):
    """Slope through 0 and its standard error."""
    sxx = sum(d * d for d in ds)
    if len(ds) < 3 or sxx == 0:
        return None, None
    b = sum(d * y for d, y in zip(ds, ys)) / sxx
    res = sum((y - b * d) ** 2 for d, y in zip(ds, ys)) / (len(ds) - 1)
    return b, math.sqrt(res / sxx)


def nv_over(po, pu):
    if po is None or pu is None:
        return None
    a = 1 / (1 + (100 / -po if po < 0 else po / 100))
    b = 1 / (1 + (100 / -pu if pu < 0 else pu / 100))
    return a / (a + b)


def full_game(con):
    rows = con.execute("""SELECT sport, market, event_id, side, own_value, market_value, outcome, kickoff_utc, game, first_seen_utc
                          FROM playbook_candidates WHERE market IN ('side','total','team_total') AND own_value IS NOT NULL
                          AND market_value IS NOT NULL ORDER BY first_seen_utc""").fetchall()
    seen, out = set(), defaultdict(list)
    for sport, market, eid, side, own, mkt, outcome, kick, game, seen_at in rows:
        ent = side.split("_")[0] if market == "team_total" else ""
        if (eid, market, ent) in seen:
            continue
        seen.add((eid, market, ent))
        if market == "team_total":
            away, home = game.split(" at ", 1)
            r = con.execute("""SELECT line, price_a, price_b FROM derivative_snapshots WHERE source='Pinnacle' AND sport=? AND home=? AND away=?
                               AND market='team_total' AND period='Game' AND description=? AND ts_utc < ? AND ts_utc > ?
                               ORDER BY ts_utc DESC LIMIT 1""", [sport, home, away, ent, kick, kick - __import__("datetime").timedelta(hours=8)]).fetchone()
            close = None if r is None else r[0]
        else:
            col = "home_spread" if market == "side" else "total"
            r = con.execute(f"""SELECT {col} FROM line_snapshots WHERE source='pinnacle' AND event_id=? AND ts_utc <= ? AND {col} IS NOT NULL
                                ORDER BY ts_utc DESC LIMIT 1""", [eid, kick]).fetchone()
            close = None if r is None else (-r[0] if market == "side" else r[0])
        if close is None:
            continue
        out[(sport, market)].append((own - mkt, close - mkt, None if outcome is None else outcome - mkt))
    return out


def props(con):
    rows = con.execute("""SELECT sport, cand_key, event_id, own_value, market_value, kickoff_utc, line FROM playbook_candidates
                          WHERE market='prop' AND own_value IS NOT NULL AND market_value IS NOT NULL""").fetchall()
    out = defaultdict(list)
    seen = set()
    for sport, key, eid, own, mkt, kick, line in rows:
        parts = key.split("|")
        ent = "|".join(parts[2:5])
        if (eid, ent) in seen:
            continue
        seen.add((eid, ent))
        pid, stat = parts[2], parts[3]
        r = con.execute("""SELECT line, market_p_over, outcome FROM prop_evals WHERE coalesce(sport,'NFL')=? AND player_id=? AND stat=?
                           AND market_p_over IS NOT NULL AND ts_utc < ? AND ts_utc > ? ORDER BY ts_utc DESC LIMIT 1""",
                        [sport, pid, stat, kick, kick - __import__("datetime").timedelta(hours=12)]).fetchone()
        if r is None or r[0] != line:
            continue
        won = None if r[2] is None or r[2] == line else (1.0 if r[2] > line else 0.0)
        out[(sport, "prop")].append((own - mkt, r[1] - mkt, None if won is None else won - mkt))
    return out


def main():
    con = duckdb.connect(DB, read_only=True)
    groups = full_game(con)
    groups.update(props(con))
    print("| Sport | Market | Games | Share of our disagreement the close agreed with (luck) | Same fit on the final result (luck) | "
          "How many times noisier the result is | Verdict on the move |")
    print("|---|---|---|---|---|---|---|")
    for key in sorted(groups):
        rs = groups[key]
        b, se = fit([r[0] for r in rs], [r[1] for r in rs])
        rr = [r for r in rs if r[2] is not None]
        b2, se2 = fit([r[0] for r in rr], [r[2] for r in rr])
        if b is None:
            continue
        verdict = ("knows something first" if b - 2 * se > 0 else "points the wrong way" if b + 2 * se < 0 else "inside luck")
        ratio = "n/a" if not se2 or not se else f"{(se2 / se) ** 2:.0f}x"
        r2 = "n/a" if b2 is None else f"{b2:+.2f} (±{2 * se2:.2f})"
        print(f"| {key[0]} | {key[1]} | {len(rs)} | {b:+.3f} (±{2 * se:.3f}) | {r2} | {ratio} | {verdict} |")


if __name__ == "__main__":
    main()
