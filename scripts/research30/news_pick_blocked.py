"""Research 30: does a tracked ($0) NFL script pick, issued early in the week, block a news pick on the same game in a later read?
Drives playbook.run() twice on an in-memory database with the live config; only the pricing inputs are replaced. Sends nothing."""
from datetime import datetime, timedelta, timezone
import duckdb
from engine import config, version
from engine.picks import playbook as pb


class Land:
    def limit(self, *a, **k):
        return None, None


def cand(edge, news_edge, market="side"):
    return {"event_id": "g1", "market": market, "side": "home", "pick": f"Home {market}", "game": "Away at Home", "line": -3.0,
            "price": -110, "grade": "B", "edge": edge, "news_edge": news_edge, "check": False, "our_line": -4.5, "market_line": -3.0,
            "own_line": -5.0, "land": Land(), "kick": datetime(2026, 12, 7, 18, tzinfo=timezone.utc), "price_edge": 0.0}


cfg = config.load_config()
st = pb.settings(cfg, "NFL")
con = duckdb.connect()
con.execute(pb.SCHEMA)
pb.live_games = lambda con, now, sport="NFL": ([], [])
pb.log_candidates = lambda *a, **k: 0
pb.moved_against = lambda *a, **k: None
pb.down_units = lambda *a, **k: 0.0
pb.card = lambda *a, **k: ""
pb.why = lambda c: "test"
pb.edge_split = lambda c: ""
version.stamp = lambda *a, **k: "test"
queue = []
real_grade_all = pb.grade_all
pb.grade_all = lambda cands, st, **k: real_grade_all(queue.pop(0), st)

tue = datetime(2026, 12, 1, 15, tzinfo=timezone.utc)
queue.append([cand(0.05, 0.0)])                           # Tuesday: script-only B pick on the side -> tracked at $0
pb.run(cfg, {}, con, tue, send=False, sport="NFL")
queue.append([cand(0.05, 0.03), cand(0.035, 0.02, "total")])   # Friday: QB out, news clears the bar on the total
out, _ = pb.run(cfg, {}, con, tue + timedelta(days=3), send=False, sport="NFL")
for r in con.execute("SELECT strftime(first_seen_utc, '%a %H:%M'), market, units, paper_reason FROM playbook_picks ORDER BY first_seen_utc").fetchall():
    print(r)
print("news pick issued on Friday:", any("News pick" in (x or "") for x in out))

# College: a tracked team total and a staked side on the same game, in the same read. Which one is issued?
st_c = pb.settings(cfg, "College")
con2 = duckdb.connect()
con2.execute(pb.SCHEMA)
tt = {**cand(0.06, 0.0, "team_total"), "event_id": "g2", "side": "home_over", "tt_side": "over"}
side = {**cand(0.045, 0.0), "event_id": "g2"}
queue.append([tt, side])
pb.run(cfg, {}, con2, tue, send=False, sport="College")
print("College same read, team total edge 6% vs side edge 4.5%:",
      con2.execute("SELECT market, units, paper_reason FROM playbook_picks").fetchall())
