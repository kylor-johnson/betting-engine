"""Research 42: one live look at CBB lines on Wagerhouse (read-only), Pinnacle (guest) and ESPN, and how well they match."""
from datetime import datetime, timedelta, timezone

from engine.odds import espn, wagerhouse
from engine.odds.wagerhouse import Wagerhouse
from engine.picks import sources
from engine import config

wagerhouse.SPORTS.setdefault("CBB", ("BASKETBALL", "NCAA"))
sources.PINNACLE_LEAGUES.setdefault("CBB", 493)
espn.LEAGUES.setdefault("CBB", ("basketball", "mens-college-basketball", "&groups=50&limit=400"))

now = datetime.now(timezone.utc)
env = config.load_env()
wh = Wagerhouse(env.get("WAGERHOUSE_USER", ""), env.get("WAGERHOUSE_PASSWORD", ""))
raw = wh.raw_lines("CBB")
print("Wagerhouse raw rows:", len(raw))
if raw:
    print({k: raw[0][k] for k in list(raw[0])[:60]})
wl = wh.lines("CBB")
print("Wagerhouse games:", len(wl))
for l in wl[:10]:
    print(" WH", l.away, "@", l.home, l.start, l.home_spread, l.home_spread_price, l.total)
pl = sources.pinnacle("CBB")
print("Pinnacle games:", len(pl))
for s in pl[:10]:
    print(" PIN", s.away, "@", s.home, s.start, s.home_spread, s.total)
today = now.date()
ev = espn.upcoming("CBB", today - timedelta(days=1), today + timedelta(days=2))
print("ESPN events:", len(ev), "neutral:", sum(e.neutral for e in ev))
for name, lines in (("WH", wl), ("PIN", pl)):
    ok = 0
    for l in lines:
        near = [e for e in ev if abs((e.start - l.start).total_seconds()) < 12 * 3600]
        e, how = espn.find_event(near, l.away, l.home)
        ok += how == "both teams"
        if how != "both teams":
            print(f"  {name} unmatched: {l.away} @ {l.home} ({how})")
    print(name, "matched", ok, "of", len(lines))
