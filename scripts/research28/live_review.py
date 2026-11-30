"""Research 28: independent review of live staked picks (read-only, run on a COPY of engine.duckdb).

Usage: uv run python scripts/research28/live_review.py /path/to/copy/engine.duckdb
Prints roll-ups with a luck range (+/- 2 standard deviations of profit at a coin flip) for every slice,
and the candidate-level bias check (our number minus market, and which one the result landed closer to)."""
import math
import sys
from collections import defaultdict

import duckdb

DB = sys.argv[1]
c = duckdb.connect(DB, read_only=True)

PICKS = """
select p.pick_key, p.sport, p.market, p.game, p.pick, p.side, p.line, p.price, p.grade, p.edge, p.price_edge, p.units,
       p.blend_weight, p.rule_version, p.first_seen_utc, p.kickoff_utc,
       date_diff('minute', p.first_seen_utc, p.kickoff_utc)/60.0 as hrs,
       p.our_line, p.market_line, p.own_line,
       g.result, g.profit_units, g.pinnacle_close, g.clv_points, g.clv_chance
from playbook_picks p left join playbook_grades g using (pick_key)
where p.units > 0
"""
rows = [dict(zip([d[0] for d in c.execute(PICKS).description], r)) for r in c.execute(PICKS).fetchall()]
graded = [r for r in rows if r["result"] in ("W", "L", "P")]


def dec(price):
    return 1 + (price / 100 if price > 0 else 100 / -price)


def luck(rs):
    """2 standard deviations of total profit if every bet were a fair coin at its own price (in units)."""
    var = 0.0
    for r in rs:
        win = r["units"] * (dec(r["price"]) - 1) if r["market"] != "prop" else r["profit_units"] if r["result"] == "W" else r["units"] * (dec(r["price"]) - 1)
        lose = r["units"]
        p = 1 / dec(r["price"])  # chance the price needs, close enough to a fair coin for a luck band
        var += p * (1 - p) * (win + lose) ** 2
    return 2 * math.sqrt(var)


def line(label, rs):
    if not rs:
        return
    w = sum(r["result"] == "W" for r in rs)
    l = sum(r["result"] == "L" for r in rs)
    pu = sum(r["profit_units"] or 0 for r in rs)
    st = sum(r["units"] for r in rs)
    clv = [r["clv_chance"] for r in rs if r["clv_chance"] is not None]
    clvp = [r["clv_points"] for r in rs if r["clv_points"] is not None and r["market"] != "prop"]
    edge = sum(r["edge"] for r in rs) / len(rs)
    pe = [r["price_edge"] for r in rs if r["price_edge"] is not None]
    print(f"{label:38s} n={len(rs):3d} {w:2d}-{l:2d} {pu:+6.2f}u on {st:5.1f} ({100*pu/st:+6.1f}%) luck ±{luck(rs):4.2f}u"
          f" | CLV chance {100*sum(clv)/len(clv) if clv else float('nan'):+5.1f}% (n={len(clv)}, +{sum(x>0 for x in clv)}/0 {sum(x==0 for x in clv)}/-{sum(x<0 for x in clv)})"
          f" pts {sum(clvp)/len(clvp) if clvp else float('nan'):+.2f} | edge {100*edge:.1f}% price part {100*sum(pe)/len(pe) if pe else float('nan'):+.1f}% (n={len(pe)})")


slices = 0
print(f"staked picks {len(rows)}, graded {len(graded)}")
line("ALL", graded); slices += 1
for key, fn in [("sport", lambda r: r["sport"]), ("market", lambda r: r["market"]),
                ("sport x market", lambda r: f"{r['sport']} {r['market']}"),
                ("side of number", lambda r: f"{r['market']} {'over' if 'over' in r['pick'].lower() else 'under' if 'under' in r['pick'].lower() else 'side'}"),
                ("hours before start", lambda r: "<6h" if r["hrs"] < 6 else "6-24h" if r["hrs"] < 24 else "1-3 days" if r["hrs"] < 72 else "3+ days"),
                ("edge size", lambda r: "edge <4%" if r["edge"] < 0.04 else "edge 4-5%" if r["edge"] < 0.05 else "edge 5%+"),
                ("price part", lambda r: "no price split" if r["price_edge"] is None else "price part <= -2%" if r["price_edge"] <= -0.02 else "price part -2..0%" if r["price_edge"] < 0 else "price part >= 0"),
                ("settings hash", lambda r: r["rule_version"].split("/")[1]),
                ("blend weight", lambda r: f"weight {r['blend_weight']}")]:
    print(f"\n-- by {key}")
    groups = defaultdict(list)
    for r in graded:
        groups[fn(r)].append(r)
    for k in sorted(groups):
        line(k, groups[k]); slices += 1
print(f"\nslices looked at: {slices}")

# Teasers
print("\n-- teasers")
for t in c.execute("""select t.ticket_key, t.units, t.price, la.team, la.teased_line, ga.result, lb.team, lb.teased_line, gb.result
                      from teaser_tickets t join teaser_legs la on la.leg_key=t.leg_a join teaser_legs lb on lb.leg_key=t.leg_b
                      left join teaser_grades ga on ga.leg_key=t.leg_a left join teaser_grades gb on gb.leg_key=t.leg_b order by t.sent_utc""").fetchall():
    print(t)

# Candidate-level: is our number closer to the result than the market's?  (one row per market, all grades)
print("\n-- candidates (A/B/C, deduped per market): our number vs market vs result")
cand = c.execute("""select sport, market, event_id, side, own_value, market_value, outcome, grade from playbook_candidates
                    where outcome is not null and own_value is not null and market_value is not null and market <> 'prop'""").fetchall()
seen = {}
for s, m, e, side, own, mkt, out, g in cand:
    k = (s, m, e, side.split("_")[0] if m == "team_total" else "")
    seen.setdefault(k, (s, m, own, mkt, out))
agg = defaultdict(list)
for (s, m, own, mkt, out) in seen.values():
    agg[(s, m)].append((own, mkt, out))
for (s, m), v in sorted(agg.items()):
    n = len(v)
    bias = sum(o - k for o, k, _ in v) / n
    realised = sum(out - k for _, k, out in v) / n
    hit = sum((o - k) * (out - k) > 0 for o, k, out in v if o != k and out != k)
    tot = sum(1 for o, k, out in v if o != k and out != k)
    mae_own = sum(abs(out - o) for o, _, out in v) / n
    mae_mkt = sum(abs(out - k) for _, k, out in v) / n
    # best weight w in out-mkt = w (own-mkt), least squares
    sxx = sum((o - k) ** 2 for o, k, _ in v); sxy = sum((o - k) * (out - k) for o, k, out in v)
    print(f"{s:8s} {m:10s} n={n:3d} ours-market {bias:+5.2f} result-market {realised:+5.2f} | direction right {hit}/{tot}"
          f" | miss ours {mae_own:5.2f} market {mae_mkt:5.2f} | fitted weight {sxy/sxx if sxx else float('nan'):+.2f}")

# One scale for closing-line value. The engine stores sides/totals as win chance on the NUMBER (price left out, clv.py) but team totals and
# props as Pinnacle's no-vig closing chance minus the chance OUR PRICE needed (price included). Put sides/totals on the second scale:
# after_price = (0.5 + clv_chance) - chance the Wagerhouse price needs.
print("\n-- closing-line value after the price (one scale for every market): + means the bet was worth money at Pinnacle's close")


def need(price):
    return 1 / dec(price)


groups = defaultdict(list)
for r in graded:
    if r["clv_chance"] is None:
        continue
    v = r["clv_chance"] if r["market"] in ("team_total", "prop") else 0.5 + r["clv_chance"] - need(r["price"])
    for k in ("ALL", r["sport"], r["market"], f"{r['sport']} {r['market']}"):
        groups[k].append(v)
for k in sorted(groups, key=lambda x: (x != "ALL", x)):
    v = groups[k]
    m = sum(v) / len(v)
    sd = math.sqrt(sum((x - m) ** 2 for x in v) / max(1, len(v) - 1))
    print(f"{k:22s} n={len(v):3d} after price {100*m:+5.1f}% (±{200*sd/math.sqrt(len(v)):.1f}) positive {sum(x>0 for x in v)}")

# Method compliance, pick by pick: blend arithmetic, minimum edge, CHECK distance, one full-game position per game, don't-bet-past present.
print("\n-- method compliance")
CHECK = {"NFL": {"side": 3, "total": 4, "team_total": 4}, "NBA": {"side": 4, "total": 6, "team_total": 5}, "College": {"side": 6, "total": 7, "team_total": 6}}
MIN = {"side": 0.03, "total": 0.03, "team_total": 0.03, "prop": 0.04}
per_game = defaultdict(list)
issues = []
for r in rows:
    m = r["market"]
    if r["edge"] < MIN[m] - 1e-9:
        issues.append(("edge below minimum", r["pick"], r["edge"]))
    if not r.get("our_line") is None and m != "prop" and r["blend_weight"]:
        exp = r["market_line"] + r["blend_weight"] * (r["own_line"] - r["market_line"])
        if abs(exp - r["our_line"]) > 0.05:
            issues.append(("our number is not market + weight x (own - market): news or other term", r["pick"], round(r["our_line"] - exp, 2)))
    if m != "prop" and r["own_line"] is not None and abs(r["own_line"] - r["market_line"]) > CHECK[r["sport"]][m]:
        issues.append(("CHECK distance exceeded (needed an agent clear)", r["pick"], round(abs(r["own_line"] - r["market_line"]), 2)))
    if m != "prop":
        per_game[r["game"] + r["sport"]].append(r["pick"])
for k, v in per_game.items():
    if len(v) > 1:
        issues.append(("more than one full-game position on a game", k, v))
for i in issues:
    print(i)
hrs = sorted(r["hrs"] for r in rows)
print(f"hours from pick to start: median {hrs[len(hrs)//2]:.1f}; under 6h {sum(h < 6 for h in hrs)} of {len(hrs)}; 24h+ {sum(h >= 24 for h in hrs)}")
