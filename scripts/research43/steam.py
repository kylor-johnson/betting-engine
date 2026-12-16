"""Research 43 (pre-registered in docs/research/43-multibook-steam-prereg.md): when the US books move and Wagerhouse has not, is
Wagerhouse's stale number worth money after its price, against Pinnacle's priced close?

Two modes, and only two:
  --count-only [--since ISO] [--until ISO]   trigger counts per sport, week, market and subtype. No closes, no prices, no results.
  --final                                    the one look at outcomes. Refused until the stop rule in the pre-registration is met.

Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research43/steam.py <copy of engine.duckdb> --count-only
(Use a copy: the scheduled jobs hold the live file.)"""
from __future__ import annotations

import argparse
import collections
import math
import statistics
import sys
from datetime import datetime, timedelta

import duckdb

BOOKS = ("book:fanduel", "book:betmgm", "book:bet365", "book:betrivers")
WH, PIN = "wagerhouse", "pinnacle"
TEST_FROM = datetime(2026, 12, 17, 7, 0)       # midnight Dec 17 MT: the first read after the pre-registration commit (naive UTC)
FIRST_STOP = datetime(2027, 2, 16, 7, 0)       # end of Feb 15, 2027 MT
LAST_STOP = datetime(2027, 4, 21, 6, 0)        # end of Apr 20, 2027 MT (extension only; see the pre-registration)
N_TARGET, N_MIN = 150, 60
MOVE, EDGE, LEAD = 0.5, 0.5, timedelta(minutes=30)
COLS = {"spread": "home_spread", "total": "total"}


def _rows(con, since, until):
    return con.execute("""SELECT ts_utc, sport, event_id, source, home_spread, total, start_utc FROM line_snapshots
                          WHERE source IN (SELECT unnest(?)) AND ts_utc >= ? AND ts_utc < ? ORDER BY ts_utc""",
                       [list(BOOKS) + [WH, PIN], since, until]).fetchall()


def _last_at(series: list[tuple], t) -> float | None:
    """The last non-null value at or before t in [(ts, value)] sorted by ts."""
    v = None
    for ts, x in series:
        if ts > t:
            break
        if x is not None:
            v = x
    return v


def bet_side(market: str, move: float) -> str:
    """The side the US books moved toward: a lower home spread backs the home side, a higher total backs the over."""
    if market == "spread":
        return "home" if move < 0 else "away"
    return "over" if move > 0 else "under"


def better_by(market: str, side: str, wh: float, m: float) -> float:
    """How many points Wagerhouse's number is better than the US median for a bet on `side` (home spreads and totals as stored)."""
    if market == "spread":
        return (wh - m) if side == "home" else (m - wh)
    return (m - wh) if side == "over" else (wh - m)


def triggers(rows) -> list[dict]:
    """Every first trigger per game and market, exactly as pre-registered."""
    by = collections.defaultdict(lambda: collections.defaultdict(list))     # (sport, eid) -> source -> [(ts, spread, total)]
    start, sport_of = {}, {}
    for ts, sport, eid, src, sp, tot, st in rows:
        by[(sport, eid)][src].append((ts, sp, tot))
        if st is not None:
            start[(sport, eid)] = st
        sport_of[(sport, eid)] = sport
    out = []
    for key, srcs in by.items():
        st = start.get(key)
        for market, idx in (("spread", 1), ("total", 2)):
            reads = collections.defaultdict(dict)                          # ts -> book -> value
            for b in BOOKS:
                for r in srcs.get(b, []):
                    if r[idx] is not None:
                        reads[r[0]][b] = r[idx]
            med = [(t, statistics.median(v.values())) for t, v in sorted(reads.items()) if len(v) >= 3]
            wh = [(r[0], r[idx]) for r in srcs.get(WH, [])]
            pin = [(r[0], r[idx]) for r in srcs.get(PIN, [])]
            for (t0, m0), (t1, m1) in zip(med, med[1:]):
                mv = m1 - m0
                if abs(mv) < MOVE or st is None or st - t1 < LEAD:
                    continue
                w0, w1 = _last_at(wh, t0), _last_at(wh, t1)
                if w0 is None or w1 is None or w0 != w1:
                    continue
                side = bet_side(market, mv)
                if better_by(market, side, w1, m1) < EDGE:
                    continue
                p0, p1 = _last_at(pin, t0), _last_at(pin, t1)
                pin_moved = p0 is not None and p1 is not None and (p1 - p0) * mv > 0
                out.append({"sport": key[0], "event_id": key[1], "market": market, "side": side, "t": t1, "t_prev": t0,
                            "m": m1, "m_prev": m0, "wh": w1, "subtype": "S2" if pin_moved else "S1", "start": st})
                break                                                       # first trigger per game and market only
    return sorted(out, key=lambda x: x["t"])


def count_only(con, since, until) -> None:
    tr = triggers(_rows(con, since, until))
    print(f"Research 43 count-only: {len(tr)} triggers, reads {since:%Y-%m-%d %H:%M} to {until:%Y-%m-%d %H:%M} UTC. No outcomes computed.")
    tab = collections.Counter((x["sport"], x["t"].isocalendar()[1], x["market"], x["subtype"]) for x in tr)
    for k in sorted(tab):
        print(f"  {k[0]:8} week {k[1]:2}  {k[2]:6} {k[3]}  {tab[k]}")
    days = max((until - since).total_seconds() / 86400, 1e-9)
    print(f"  rate: {7 * len(tr) / days:.1f} a week across sports; by sport: "
          + ", ".join(f"{s} {n}" for s, n in sorted(collections.Counter(x['sport'] for x in tr).items())))


def stop_rule(n: int, now: datetime) -> str | None:
    """None while collecting; otherwise why the one look may run."""
    if n >= N_TARGET:
        return f"{n} triggers (target {N_TARGET})"
    if now >= LAST_STOP:
        return "Apr 20, 2027 reached (extension end)"
    if now >= FIRST_STOP and n < N_MIN:
        return f"Feb 15, 2027 reached with {n} triggers, fewer than {N_MIN}: too rare"
    return None


def _wh_next(con, eid, t, start, market, side):
    """Wagerhouse's number and price for the bet on its first read after t, before the start."""
    col = COLS[market]
    pc = {"home": "home_spread_price", "away": "away_spread_price", "over": "over_price", "under": "under_price"}[side]
    return con.execute(f"SELECT ts_utc, {col}, {pc} FROM line_snapshots WHERE event_id=? AND source=? AND ts_utc > ? AND ts_utc < ? "
                       "ORDER BY ts_utc LIMIT 1", [eid, WH, t, start]).fetchone()


def final(con, now: datetime) -> None:
    tr = triggers(_rows(con, TEST_FROM, min(now, LAST_STOP)))
    why = stop_rule(len(tr), now)
    if why is None:
        sys.exit(f"Refused: {len(tr)} triggers so far and the stop rule is not met (pre-registration: 150, or Feb 15 / Apr 20). "
                 "Use --count-only.")
    if len(tr) > N_TARGET:
        tr = tr[:N_TARGET]                                                  # the first 150, in time order
    from engine import config
    from engine.picks import grade as g, playbook
    cfg = config.load_config()
    clv, conf, won, exp_w, missing = [], [], 0, 0.0, collections.Counter()
    sub = collections.defaultdict(list)
    for x in tr:
        nxt = _wh_next(con, x["event_id"], x["t"], x["start"], x["market"], x["side"])
        if nxt is None or nxt[1] is None or nxt[2] is None:
            missing["no Wagerhouse number on the next read before the start"] += 1
            continue
        _, line, price = nxt
        close, _, _, priced = playbook.side_total_close(con, cfg, x["sport"], x["event_id"], x["market"], x["side"], line, price, x["start"])
        if priced is None:
            missing["no priced Pinnacle close"] += 1
            continue
        clv.append(priced)
        sub[(x["subtype"], x["sport"], x["market"])].append(priced)
        if x["m"] != x["wh"]:
            conf.append((close - x["wh"]) / (x["m"] - x["wh"]))
        need = (-price / (-price + 100)) if price < 0 else (100 / (price + 100))
        score = g.final_score(x["sport"], x["event_id"])
        if score is not None:
            res = g.result(x["market"], x["side"], line, *score)
            if res in ("W", "L"):
                won += res == "W"
                exp_w += priced + need
    n = len(clv)
    mean = sum(clv) / n if n else float("nan")
    se = (statistics.stdev(clv) / math.sqrt(n)) if n > 1 else float("nan")
    print(f"Research 43 FINAL ({why}): {len(tr)} triggers, {n} graded on Pinnacle's priced close; not graded: {dict(missing)}")
    print(f"  PRIMARY: CLV after Wagerhouse's price {100 * mean:+.2f}% (luck ±{200 * se:.2f}), low end {100 * (mean - 2 * se):+.2f}%")
    verdict = "PASS" if n >= N_TARGET and mean > 0 and mean - 2 * se > 0 else \
        "TOO RARE" if len(tr) < N_MIN else "FAIL"
    print(f"  VERDICT: {verdict}")
    if conf:
        cs = statistics.stdev(conf) / math.sqrt(len(conf)) if len(conf) > 1 else float("nan")
        print(f"  secondary: share of (US median - Wagerhouse) the close confirmed {statistics.mean(conf):+.2f} (luck ±{2 * cs:.2f}) on {len(conf)}")
    print(f"  secondary: results check won {won}, the close expected {exp_w:.1f}")
    for k in sorted(sub):
        v = sub[k]
        print(f"  reported, not tested: {k[0]} {k[1]} {k[2]}: {100 * sum(v) / len(v):+.2f}% on {len(v)}")


def selftest() -> None:
    """The trigger rule on made-up reads: a 0.5 US move with Wagerhouse still and better fires once; the rest do not."""
    t0, t1, st = datetime(2030, 1, 1, 12), datetime(2030, 1, 1, 13), datetime(2030, 1, 1, 20)
    rows = []
    for b, a, c in zip(BOOKS, (-3, -3, -3, -3), (-3.5, -3.5, -3.5, -3)):
        rows += [(t0, "NFL", "e", b, a, 44.0, st), (t1, "NFL", "e", b, c, 44.0, st)]
    rows += [(t0, "NFL", "e", WH, -3.0, 44.0, st), (t1, "NFL", "e", WH, -3.0, 44.0, st), (t0, "NFL", "e", PIN, -3.0, 44.0, st),
             (t1, "NFL", "e", PIN, -3.0, 44.0, st)]
    got = triggers(rows)
    assert len(got) == 1 and got[0]["side"] == "home" and got[0]["subtype"] == "S1" and got[0]["market"] == "spread", got
    late = [r[:6] + (t1 + timedelta(minutes=20),) for r in rows]
    assert triggers(late) == []                                          # under 30 minutes to the start
    moved = [r if not (r[0] == t1 and r[3] == WH) else r[:4] + (-3.5,) + r[5:] for r in rows]
    assert triggers(moved) == []                                         # Wagerhouse moved with them
    s2 = [r if not (r[0] == t1 and r[3] == PIN) else r[:4] + (-3.5,) + r[5:] for r in rows]
    assert triggers(s2)[0]["subtype"] == "S2"
    two = [r for r in rows if r[3] not in BOOKS[:2]]
    assert triggers(two) == []                                           # fewer than 3 books quoting
    assert stop_rule(149, datetime(2027, 1, 1)) is None and stop_rule(150, datetime(2027, 1, 1))
    assert stop_rule(59, FIRST_STOP) and stop_rule(80, FIRST_STOP) is None and stop_rule(80, LAST_STOP)
    print("selftest: ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("db", nargs="?")
    ap.add_argument("--count-only", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--since")
    ap.add_argument("--until")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    elif a.count_only:
        con = duckdb.connect(a.db, read_only=True)
        since = datetime.fromisoformat(a.since) if a.since else TEST_FROM
        until = datetime.fromisoformat(a.until) if a.until else datetime.utcnow()
        count_only(con, since, until)
    elif a.final:
        final(duckdb.connect(a.db, read_only=True), datetime.utcnow())
    else:
        ap.error("choose --count-only, --final or --selftest")
