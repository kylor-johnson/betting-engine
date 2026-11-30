"""Research 28: does the live script model hold up in the seasons that look like today's game? (read-only)

For each sport and test season S, fit the live script's ridge on earlier seasons only, predict team points in S, and compare with the
closing market (row["implied"]). Two training windows:
  all    = every earlier season (what the live model does)
  recent = only the 2 seasons before S (the "game changed" alternative)
Reported per season and per era: our bias against the market (ours - market), the market's own bias (result - market), the unclipped
least-squares weight on our number (result - market = w * (ours - market)) with its standard error, and the direction hit rate when we
disagree with the market by at least a sport-sized gap. Team totals only (sides and game totals are sums of these; reported pooled).
Variants tried: 2 windows x 3 sports = 6. No setting is tuned here; the weight is reported, not chosen.

Also prints NFL era context from nflverse play-by-play: points per team-game, 4th-down go rate, average drive start after a kickoff.
Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research28/history.py
"""
import math
from collections import defaultdict

import duckdb

from engine import config
from engine.models import college_script, nba_script, script
from engine.models.script import predict, ridge

GAP = {"NFL": 3.0, "NBA": 4.0, "College": 4.0}


def stats(rows):
    if not rows:
        return None
    d = [r["own"] - r["implied"] for r in rows]
    y = [r["points"] - r["implied"] for r in rows]
    sxx = sum(x * x for x in d)
    w = sum(a * b for a, b in zip(d, y)) / sxx if sxx else float("nan")
    resid = [b - w * a for a, b in zip(d, y)]
    se = math.sqrt(sum(e * e for e in resid) / max(1, len(d) - 1) / sxx) if sxx else float("nan")
    big = [(a, b) for a, b in zip(d, y) if abs(a) >= GAP[rows[0]["sport"]] and b != 0]
    hit = sum(a * b > 0 for a, b in big)
    mse_m = sum(b * b for b in y) / len(y)
    mse_o = sum((b - a) ** 2 for a, b in zip(d, y)) / len(y)
    return dict(n=len(rows), bias=sum(d) / len(d), mkt_bias=sum(y) / len(y), w=w, se=se, hit=hit, big=len(big), mse_m=mse_m, mse_o=mse_o)


def fmt(label, s):
    if s is None:
        return f"{label:22s} -"
    pct = 100 * s["hit"] / s["big"] if s["big"] else float("nan")
    return (f"{label:22s} n={s['n']:5d} ours-mkt {s['bias']:+5.2f} result-mkt {s['mkt_bias']:+5.2f} | weight {s['w']:+.2f} ± {s['se']:.2f}"
            f" | gap≥: {s['hit']}-{s['big'] - s['hit']} ({pct:4.1f}%) | sq err mkt {s['mse_m']:6.1f} ours {s['mse_o']:6.1f}")


def run(sport, rows, usable, vec, first_test, min_train):
    out = defaultdict(list)
    seasons = sorted({r["season"] for r in usable})
    for s in seasons:
        if s < first_test:
            continue
        te = [r for r in usable if r["season"] == s]
        for win in ("all", "recent"):
            tr = [r for r in usable if r["season"] < s and (win == "all" or r["season"] >= s - 2)]
            if len(tr) < min_train:
                continue
            m = ridge([vec(r) for r in tr], [r["points"] for r in tr], 50.0)
            for r in te:
                out[(win, s)].append({"sport": sport, "season": s, "own": predict(m, vec(r)), "implied": r["implied"], "points": r["points"]})
    return out


def report(sport, out, eras):
    print(f"\n==== {sport}")
    for win in ("all", "recent"):
        print(f"-- training window: {win}")
        for (w, s), rs in sorted(out.items()):
            if w == win:
                print(fmt(f"  {s}", stats(rs)))
        for name, lo, hi in eras:
            rs = [r for (w, s), v in out.items() if w == win and lo <= s <= hi for r in v]
            print(fmt(f"  era {name}", stats(rs)))


nfl = [r for r in script.build_features() if r["season"] >= 2016 and r["games"] >= 2 and script.vector(r) is not None]
report("NFL", run("NFL", None, nfl, script.vector, 2018, 500),
       [("2018-2022", 2018, 2022), ("2023-2026", 2023, 2026), ("2024-2026", 2024, 2026)])

nba = [r for r in nba_script.build() if r["games"] >= 2 and nba_script.vector(r) is not None and r.get("implied") is not None]
report("NBA", run("NBA", None, nba, nba_script.vector, 2025, 500), [("2025-2027", 2025, 2027)])

cfb = college_script._usable(college_script.build())
cfb = [r for r in cfb if r.get("implied") is not None]
report("College", run("College", None, cfb, college_script.vector, 2023, 500),
       [("2023-2026", 2023, 2026), ("2025-2026", 2025, 2026)])

# season scoring level vs market (does the market keep up with drift? does our intercept?)
print("\n==== scoring level by season (team points, actual vs closing implied)")
for sport, rows in (("NFL", nfl), ("NBA", nba), ("College", cfb)):
    by = defaultdict(list)
    for r in rows:
        by[r["season"]].append(r)
    print(sport, "  ".join(f"{s}: {sum(r['points'] for r in v)/len(v):.1f}/{sum(r['implied'] for r in v)/len(v):.1f}" for s, v in sorted(by.items())))

print("\n==== NFL era context (nflverse play-by-play)")
raw = config.DATA / "raw" / "nflverse"
for yr in range(2015, 2027):
    f = raw / f"pbp_{yr}.parquet"
    q = f"""select
      avg(case when down=4 and play_type in ('run','pass') then 1.0 when down=4 and play_type in ('punt','field_goal') then 0.0 end) go_rate,
      avg(case when down=4 and ydstogo<=2 and yardline_100 between 30 and 70 and play_type in ('run','pass') then 1.0
               when down=4 and ydstogo<=2 and yardline_100 between 30 and 70 and play_type in ('punt','field_goal') then 0.0 end) go_short_mid,
      avg(case when play_type='kickoff' and touchback=1 then 1.0 when play_type='kickoff' then 0.0 end) ko_touchback
      from '{f}' where season_type='REG'"""
    g, gs, tb = duckdb.sql(q).fetchall()[0]
    ds = duckdb.sql(f"""select avg(s) from (select game_id, fixed_drive, min(yardline_100) filter (where true) as y, max(yardline_100) s
                        from '{f}' where season_type='REG' and drive_start_transition ilike '%kickoff%' and yardline_100 is not null
                        group by 1,2)""").fetchall()[0][0]
    print(f"{yr}: 4th-down go rate {100*g:4.1f}%  (4th & 1-2 between the 30s {100*gs:4.1f}%)  kickoff touchbacks {100*tb:4.1f}%"
          f"  drive after kickoff starts at own {100-ds:4.1f}")
