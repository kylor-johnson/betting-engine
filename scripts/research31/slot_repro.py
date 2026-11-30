"""Research 31: reproductions for decision 0045's two-slot code. In memory only; sends nothing; touches no live file.
Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research31/slot_repro.py [copy.duckdb]

  R1  a staked NFL news pick first, then a tracked script pick on the same market and side: the $0 tracked row gets the "|staked" key.
  R2  the tracker attaches Kylor's wager on the Friday staked news pick to Tuesday's $0 tracked row on the same market and side.
  R3  is_tracked_row reads words: if the tracked wording ever changes, a $0 tracked row holds the staked slot again (research 30's bug 1).
  R4  (needs the copy) an exception in playbook._t1_prior escapes live_games, so playbook.run("College") fails: staked college picks too.
"""
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, "tests")
import duckdb  # noqa: E402

from test_tuning_check import _cfg  # noqa: E402
from engine import version  # noqa: E402
from engine.picks import playbook as pb  # noqa: E402

TUE = datetime(2026, 12, 1, 15, tzinfo=timezone.utc)


class _Land:
    def limit(self, *a, **k):
        return None, None


def cand(eid="g1", market="side", side="home", edge=0.05, news_edge=0.0, line=-3.0):
    return {"event_id": eid, "market": market, "side": side, "pick": f"Home {line:+g}", "game": "Away Team at Home Team", "line": line,
            "price": -110, "edge": edge, "news_edge": news_edge, "check": False, "our_line": -4.5, "market_line": -3.0, "own_line": -5.0,
            "land": _Land(), "kick": datetime(2026, 12, 7, 18, tzinfo=timezone.utc), "price_edge": 0.0, "tt_side": "over"}


def driven():
    queue = []
    real = pb.grade_all
    pb.live_games = lambda con, now, sport="NFL": ([], [])
    pb.log_candidates = lambda *a, **k: 0
    pb.moved_against = lambda *a, **k: None
    pb.down_units = lambda *a, **k: 0.0
    pb.card = lambda *a, **k: ""
    pb.why = lambda c: "test"
    pb.edge_split = lambda c: ""
    pb.apply_news = lambda *a, **k: []
    pb.load_checks = lambda *a, **k: {}
    version.stamp = lambda *a, **k: "test"
    pb.grade_all = lambda cands, st, **k: real(queue.pop(0), st)
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    return con, queue, real


def r1():
    con, queue, real = driven()
    cfg = _cfg()
    queue.append([cand(edge=0.05, news_edge=0.03)])          # Tuesday: QB out, the news is what clears the bar: staked news pick
    pb.run(cfg, {}, con, TUE, send=False, sport="NFL")
    queue.append([cand(edge=0.05, news_edge=0.0, line=-2.5)])  # Thursday: Pinnacle has priced the news; the script alone still likes it
    pb.run(cfg, {}, con, TUE + timedelta(days=2), send=False, sport="NFL")
    rows = con.execute("SELECT pick_key, dollars, paper_reason FROM playbook_picks ORDER BY first_seen_utc").fetchall()
    print("R1 rows:")
    for k, d, r in rows:
        print(f"   {k:28} ${d:<5g} tracked={pb.is_tracked_row(r)}")
    bad = [k for k, d, r in rows if k.endswith("|staked") and not d]
    print("R1 result:", "REPRODUCED: a $0 tracked row carries the |staked key" if bad else "not reproduced")
    pb.grade_all = real
    return con


def r2():
    from engine.bets import tracker as tr
    from engine.bets.history import Leg, Wager
    kick = datetime(2026, 12, 7, 18, tzinfo=timezone.utc)
    tracked = tr.Rec("g1|side|home", "pick", "NFL", TUE, "Away Team at Home Team", "side", "home", "Home Team -3", -3.0, -110, 25.0, "Home Team -3",
                     kick, None, None, 50.0, paper=True)
    staked = tr.Rec("g1|side|home|staked", "pick", "NFL", TUE + timedelta(days=3), "Away Team at Home Team", "side", "home", "Home Team -2.5",
                    -2.5, -110, 25.0, "Home Team -2.5", kick, None, None, 50.0, paper=False)
    leg = Leg(1, "spread", "", "Away Team", "Home Team", "Home Team", -2.5, -2.5, 0.0, 0.0, "", -110, None, "", "Game")
    w = Wager(1, 1, "S", "pregame", TUE + timedelta(days=3, minutes=10), 25.0, 22.73, 0.0, 0.0, "O", False, "", "Home Team -2.5", "", [leg])
    w.ignore, w.note = False, ""
    recs = sorted([tracked, staked], key=lambda r: r.sent)    # recommendations() returns picks in issue order
    tr.match(recs, [w])
    print("R2 wager matched to:", [r.key for r in recs if r.matched], "(the staked pick has", len(staked.matched), "wager)")
    print("R2 result:", "REPRODUCED: Kylor's bet is credited to the $0 tracked row" if tracked.matched and not staked.matched else "not reproduced")


def r3():
    con, queue, real = driven()
    cfg = _cfg()
    old = pb.TRACKED_REASONS
    queue.append([cand(edge=0.05)])                           # Tuesday: tracked script pick
    pb.run(cfg, {}, con, TUE, send=False, sport="NFL")
    con.execute("UPDATE playbook_picks SET paper_reason = replace(replace(paper_reason, 'tracked, not sent', 'tracked (not sent)'), "
                "'this lane is not staked', 'this lane is tracked')")   # a future wording edit in _paper_or_staked
    queue.append([cand(edge=0.05, news_edge=0.03)])           # Friday: news pick
    pb.run(cfg, {}, con, TUE + timedelta(days=3), send=False, sport="NFL")
    n = con.execute("SELECT count(*) FROM playbook_picks WHERE dollars > 0").fetchone()[0]
    print("R3 result:", "REPRODUCED: after a wording change the Friday news pick is blocked again" if n == 0 else "not reproduced", f"(staked rows: {n})")
    pb.TRACKED_REASONS = old
    pb.grade_all = real


def r4(path):
    import importlib
    importlib.reload(pb)
    con = duckdb.connect(path, read_only=True)

    def boom(*a, **k):
        raise ValueError("simulated: CFBD cache incomplete")
    pb._t1_prior = boom
    try:
        pb.live_games(con, datetime.now(timezone.utc), "College")
        print("R4 result: not reproduced (the exception was caught)")
    except ValueError as e:
        print(f"R4 result: REPRODUCED: live_games('College') raised {e!r}; run() catches it only at the top, so the whole College pass "
              "returns 'playbook College failed' and issues no college pick")


if __name__ == "__main__":
    r1()
    r2()
    r3()
    if len(sys.argv) > 1:
        r4(sys.argv[1])
