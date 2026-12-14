"""Research 40: luck or edge? Read-only. Reads a COPY of data.nosync/engine.duckdb (R40_DB) so the engine's writer is never blocked.

Run: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research40/luck.py

Sections
  1. Playbook picks (staked Nov 23 - Dec 2, tracked after): record, units, CLV after the price, and the luck test:
     wins the closing line EXPECTED (Pinnacle's no-vig close at our number) against wins we GOT.
  2. Line versus price: how much of each side/total pick's value is the number and how much the price eats; the same picks at
     DraftKings, FanDuel, the best US book and Pinnacle's own number at the minute we issued.
  3. How many picks before a true +1% or +2% shows above luck, from the measured spread of CLV per pick.
"""
from __future__ import annotations

import math
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta

import duckdb

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))
from engine import clv as clv_mod, config  # noqa: E402
from engine.picks.playbook import chance_needed  # noqa: E402

DB = os.environ.get("R40_DB", "/private/tmp/claude-501/s/100019774370/scratchpad/engine.duckdb")
TRACKED_FROM = datetime(2026, 12, 2, 7, 0)       # decision 0054 (Dec 2 MT): everything tracked from here; teasers sent again (0055)


def payout(price: float) -> float:
    return 100 / -price if price < 0 else price / 100


def mean_se(xs):
    n = len(xs)
    if n == 0:
        return None, None
    m = sum(xs) / n
    if n < 2:
        return m, None
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return m, sd / math.sqrt(n)


def pct(x, d=1):
    return "n/a" if x is None else f"{100 * x:+.{d}f}%"


def playbook_rows(con):
    q = """SELECT p.pick_key, p.sport, p.market, p.side, p.line, p.price, coalesce(p.nominal_units, p.units) size, p.units, p.first_seen_utc,
                  p.kickoff_utc, p.event_id, g.result, g.clv_chance, g.pinnacle_close, p.slot
           FROM playbook_picks p JOIN playbook_grades g USING (pick_key) WHERE g.result IN ('W','L','P')"""
    out = []
    for r in con.execute(q).fetchall():
        key, sport, market, side, line, price, size, units, seen, kick, eid, res, cc, close, slot = r
        price = price or -110
        era = "staked (Nov 23-Dec 2)" if (units or 0) > 0 else "tracked (Dec 2 on)" if seen >= TRACKED_FROM else "tracked before Dec 2"
        after = None
        if cc is not None:
            after = (0.5 + cc - chance_needed(price)) if market in ("side", "total") else cc
        out.append(dict(key=key, sport=sport, market=market, side=side, line=line, price=price, size=size or 0.5, era=era, seen=seen,
                        kick=kick, eid=eid, res=res, after=after, close=close, hours=(kick - seen).total_seconds() / 3600))
    return out


def luck_block(rows, label):
    """Record, units at the pick's size and flat, CLV after the price, and actual minus CLV-expected wins with its luck range."""
    w = sum(r["res"] == "W" for r in rows)
    l = sum(r["res"] == "L" for r in rows)
    p = sum(r["res"] == "P" for r in rows)
    units = sum((r["size"] * payout(r["price"])) if r["res"] == "W" else (-r["size"] if r["res"] == "L" else 0) for r in rows)
    flat = sum(payout(r["price"]) if r["res"] == "W" else (-1 if r["res"] == "L" else 0) for r in rows)
    withc = [r for r in rows if r["after"] is not None]
    m, se = mean_se([r["after"] for r in withc])
    # expected wins at the close: p = after + needed(price) (win chance, pushes half)
    exp_w = sum(r["after"] + chance_needed(r["price"]) for r in withc)
    got_w = sum(1.0 if r["res"] == "W" else 0.5 if r["res"] == "P" else 0.0 for r in withc)
    var_w = sum((r["after"] + chance_needed(r["price"])) * (1 - r["after"] - chance_needed(r["price"])) for r in withc)
    exp_u = sum((r["after"] + chance_needed(r["price"])) * payout(r["price"]) - (1 - r["after"] - chance_needed(r["price"])) for r in withc)
    got_u = sum(payout(r["price"]) if r["res"] == "W" else (-1 if r["res"] == "L" else 0) for r in withc)
    var_u = sum((r["after"] + chance_needed(r["price"])) * (1 - r["after"] - chance_needed(r["price"])) * (payout(r["price"]) + 1) ** 2 for r in withc)
    return dict(label=label, n=len(rows), rec=f"{w}-{l}-{p}", units=units, flat=flat, clv=m, clv_luck=None if se is None else 2 * se,
                nclv=len(withc), exp_w=exp_w, got_w=got_w, luck_w=2 * math.sqrt(var_w) if var_w else None,
                exp_u=exp_u, got_u=got_u, luck_u=2 * math.sqrt(var_u) if var_u else None)


def lu(b, k="luck_u", d=2):
    return "n/a" if b[k] is None else f"±{b[k]:.{d}f}"


def print_blocks(blocks):
    print("| Lane | Graded | Record | Units (pick size) | Flat 1u | CLV after price (luck) | Wins expected by the close | Wins got | "
          "Wins luck (±) | Flat units the close expected | Flat units got | Luck range on got-expected |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for b in blocks:
        lr = "" if b["clv_luck"] is None else f" (±{100 * b['clv_luck']:.1f})"
        print(f"| {b['label']} | {b['n']} | {b['rec']} | {b['units']:+.2f} | {b['flat']:+.2f} | {pct(b['clv'])} on {b['nclv']}{lr} | "
              f"{b['exp_w']:.1f} | {b['got_w']:.1f} | {lu(b, 'luck_w', 1)} | {b['exp_u']:+.2f} | {b['got_u']:+.2f} | {lu(b)} |")


def section1(con):
    rows = playbook_rows(con)
    print("\n## 1. Playbook picks: luck test\n")
    groups = defaultdict(list)
    for r in rows:
        groups[(r["era"], r["sport"], r["market"])].append(r)
    blocks = []
    for era in ("staked (Nov 23-Dec 2)", "tracked before Dec 2", "tracked (Dec 2 on)"):
        era_rows = [r for r in rows if r["era"] == era]
        if not era_rows:
            continue
        blocks.append(luck_block(era_rows, f"**{era}, all**"))
        for (e, s, m), rs in sorted(groups.items()):
            if e == era:
                blocks.append(luck_block(rs, f"{era.split(' ')[0]} {s} {m}"))
    blocks.append(luck_block(rows, "**every playbook pick**"))
    for s in ("NFL", "College", "NBA"):
        blocks.append(luck_block([r for r in rows if r["sport"] == s], f"all {s}"))
    for sp in ("NFL", "College", "NBA"):
        blocks.append(luck_block([r for r in rows if r["sport"] == sp and r["market"] != "prop"], f"all {sp} full-game"))
    for m in ("side", "total", "team_total", "prop"):
        blocks.append(luck_block([r for r in rows if r["market"] == m], f"all {m}"))
    # bright spots named in the handoff
    blocks.append(luck_block([r for r in rows if r["sport"] == "College" and r["market"] == "total"], "bright spot: college totals"))
    blocks.append(luck_block([r for r in rows if r["era"] == "staked (Nov 23-Dec 2)" and r["sport"] == "NFL" and r["market"] == "team_total"],
                             "bright spot: NFL team totals sent"))
    blocks.append(luck_block([r for r in rows if r["era"] != "staked (Nov 23-Dec 2)"], "bright spot: every tracked pick"))
    for lo, hi, lab in ((0, 6, "under 6 h"), (6, 24, "6-24 h"), (24, 72, "1-3 days"), (72, 1e9, "3+ days")):
        blocks.append(luck_block([r for r in rows if r["market"] in ("side", "total", "team_total") and lo <= r["hours"] < hi],
                                 f"issued {lab} before start (full-game)"))
    print_blocks(blocks)
    return rows


def snapshot_at(con, source, eid, t):
    return con.execute("""SELECT home_spread, home_spread_price, away_spread_price, total, over_price, under_price, ts_utc FROM line_snapshots
                          WHERE source = ? AND event_id = ? AND ts_utc <= ? AND ts_utc >= ? ORDER BY ts_utc DESC LIMIT 1""",
                       [source, eid, t + timedelta(minutes=2), t - timedelta(hours=3)]).fetchone()


def value_at(cfg, r, snap):
    """CLV after the price had this pick been taken at `snap`'s number and price, judged on the pick's own Pinnacle close."""
    if snap is None or r["close"] is None:
        return None
    hs, hp, ap, tot, op, up, _ = snap
    if r["market"] == "side":
        line, price = hs, (hp if r["side"] == "home" else ap)
        mk = "spread"
    else:
        line, price = tot, (op if r["side"] == "over" else up)
        mk = "total"
    if line is None or price is None:
        return None
    c = clv_mod.chance(cfg, r["sport"], mk, r["side"], line, r["close"])
    return None if c is None else 0.5 + c - chance_needed(price)


def section2(con, rows):
    cfg = config.load_config()
    print("\n## 2. The number against the price (sides and totals)\n")
    st = [r for r in rows if r["market"] in ("side", "total") and r["after"] is not None]
    num = [r["after"] + chance_needed(r["price"]) - 0.5 for r in st]
    m_after, se_after = mean_se([r["after"] for r in st])
    m_num, se_num = mean_se(num)
    m_price = sum(0.5 - chance_needed(r["price"]) for r in st) / len(st)
    print(f"Sides and totals with a close: {len(st)}. On the number: {pct(m_num, 2)} (±{200 * se_num:.2f}). "
          f"The price: {pct(m_price, 2)}. After the price: {pct(m_after, 2)} (±{200 * se_after:.2f}).")
    for era in ("staked (Nov 23-Dec 2)", "tracked (Dec 2 on)"):
        e = [r for r in st if r["era"] == era]
        mn, sn = mean_se([r["after"] + chance_needed(r["price"]) - 0.5 for r in e])
        print(f"  {era}: {len(e)} picks, on the number {pct(mn, 2)} (±{200 * (sn or 0):.2f})")
    # team totals and props: on the number = after + needed - 0.5 as well
    tt = [r for r in rows if r["market"] in ("team_total", "prop") and r["after"] is not None]
    if tt:
        mn, sn = mean_se([r["after"] + chance_needed(r["price"]) - 0.5 for r in tt])
        mp = sum(0.5 - chance_needed(r["price"]) for r in tt) / len(tt)
        ma, sa = mean_se([r["after"] for r in tt])
        print(f"Team totals and props with a close: {len(tt)}. On the number: {pct(mn, 2)} (±{200 * sn:.2f}); price {pct(mp, 2)}; "
              f"after {pct(ma, 2)} (±{200 * sa:.2f}).")

    print("\nSame picks, taken at another book's number and price at the minute we issued (judged on the same Pinnacle close):\n")
    print("| Taken at | Picks with a quote | CLV after that book's price | Luck | Wagerhouse on the same picks |")
    print("|---|---|---|---|---|")
    us = ["draftkings", "book:fanduel", "book:betmgm", "book:bet365", "book:betrivers"]
    for src, lab in (("wagerhouse", "Wagerhouse (our read)"), ("draftkings", "DraftKings"), ("book:fanduel", "FanDuel"),
                     ("book:betmgm", "BetMGM"), ("pinnacle", "Pinnacle at issue"), ("best", "best of the five US books")):
        xs, wh = [], []
        for r in st:
            if src == "best":
                vals = [value_at(cfg, r, snapshot_at(con, s, r["eid"], r["seen"])) for s in us]
                vals = [v for v in vals if v is not None]
                v = max(vals) if vals else None
            else:
                v = value_at(cfg, r, snapshot_at(con, src, r["eid"], r["seen"]))
            if v is not None:
                xs.append(v)
                wh.append(r["after"])
        m, se = mean_se(xs)
        mw, _ = mean_se(wh)
        print(f"| {lab} | {len(xs)} | {pct(m, 2)} | {'n/a' if se is None else f'±{200 * se:.2f}'} | {pct(mw, 2)} |")
    # pure handicap test: did Pinnacle's own number move toward us after we issued? (price left out)
    mv = []
    for r in st:
        s = snapshot_at(con, "pinnacle", r["eid"], r["seen"])
        if s is None or r["close"] is None:
            continue
        line = s[0] if r["market"] == "side" else s[3]
        if line is None:
            continue
        c = clv_mod.chance(cfg, r["sport"], "spread" if r["market"] == "side" else "total", r["side"], line, r["close"])
        if c is not None:
            mv.append(c)
    m, se = mean_se(mv)
    print(f"\nPinnacle's own number at issue against its close (the handicap alone, no price): {pct(m, 2)} (±{200 * se:.2f}) on {len(mv)}.")
    return st


def section3(rows):
    print("\n## 3. Picks needed before a true edge shows above luck (two standard errors)\n")
    xs = [r["after"] for r in rows if r["after"] is not None]
    m, se = mean_se(xs)
    sd = se * math.sqrt(len(xs))
    print(f"Spread of CLV per pick (after the price), all playbook picks: sd {100 * sd:.2f} points of win chance on {len(xs)}.")
    for e in (0.01, 0.02):
        n_clv = math.ceil((2 * sd / e) ** 2)
        n_res = math.ceil((2 * 0.5 * (1 + payout(-110)) / (e * (1 + payout(-110)))) ** 2)
        print(f"  true +{100 * e:.0f}%: judged on CLV about {n_clv} picks; judged on wins and losses alone about {n_res} picks")


def main():
    con = duckdb.connect(DB, read_only=True)
    rows = section1(con)
    section2(con, rows)
    section3(rows)


if __name__ == "__main__":
    main()
