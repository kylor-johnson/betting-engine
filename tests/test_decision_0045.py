"""Decision 0045 (research 30, Kylor Nov 30: "yes, build 0045"): a $0 tracked pick never takes a game's slot from a pick that can be staked,
across reads too; paper lane T1 prices every college team total with research 29's level; tracked picks are named in the 9am recap."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import duckdb
import pytest

from test_tuning_check import _cfg, _tracked_nfl_cfg


class _Land:
    def limit(self, *a, **k):
        return None, None


def _cand(eid="g1", market="side", side="home", edge=0.05, news_edge=0.0):
    return {"event_id": eid, "market": market, "side": side, "pick": f"Home {market}", "game": "Away at Home", "line": -3.0, "price": -110,
            "edge": edge, "news_edge": news_edge, "check": False, "our_line": -4.5, "market_line": -3.0, "own_line": -5.0, "land": _Land(),
            "kick": datetime(2026, 12, 7, 18, tzinfo=timezone.utc), "price_edge": 0.0, "tt_side": "over"}


@pytest.fixture
def driven(monkeypatch):
    """playbook.run() with the pricing inputs replaced: each call grades the next list in `queue`."""
    from engine import version
    from engine.picks import playbook as pb
    queue: list[list[dict]] = []
    real = pb.grade_all
    monkeypatch.setattr(pb, "live_games", lambda con, now, sport="NFL": ([], []))
    monkeypatch.setattr(pb, "log_candidates", lambda *a, **k: 0)
    monkeypatch.setattr(pb, "moved_against", lambda *a, **k: None)
    monkeypatch.setattr(pb, "down_units", lambda *a, **k: 0.0)
    monkeypatch.setattr(pb, "card", lambda *a, **k: "")
    monkeypatch.setattr(pb, "why", lambda c: "test")
    monkeypatch.setattr(pb, "edge_split", lambda c: "")
    monkeypatch.setattr(pb, "apply_news", lambda *a, **k: [])
    monkeypatch.setattr(pb, "load_checks", lambda *a, **k: {})
    monkeypatch.setattr(version, "stamp", lambda *a, **k: "test")
    monkeypatch.setattr(pb, "grade_all", lambda cands, st, **k: real(queue.pop(0), st))
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    return pb, con, queue


TUE = datetime(2026, 12, 1, 15, tzinfo=timezone.utc)


def test_tracked_script_pick_does_not_block_a_later_news_pick(driven):
    pb, con, queue = driven
    cfg = _tracked_nfl_cfg()
    queue.append([_cand(edge=0.05)])                                        # Tuesday: script only, NFL side tracked at $0
    pb.run(cfg, {}, con, TUE, send=False, sport="NFL")
    queue.append([_cand(edge=0.05, news_edge=0.03)])                         # Friday: QB out on the same side clears only with the news
    pb.run(cfg, {}, con, TUE + timedelta(days=3), send=False, sport="NFL")
    rows = con.execute("SELECT pick_key, dollars, paper_reason FROM playbook_picks ORDER BY first_seen_utc").fetchall()
    assert len(rows) == 2
    assert rows[0][1] == 0 and pb.is_tracked_row(rows[0][2])
    assert rows[1][0] == "g1|side|home|staked" and rows[1][1] == 25.0       # a B news pick: half an NFL unit
    queue.append([_cand(edge=0.06, news_edge=0.04)])                         # the staked slot is now frozen
    pb.run(cfg, {}, con, TUE + timedelta(days=4), send=False, sport="NFL")
    assert con.execute("SELECT count(*) FROM playbook_picks").fetchone()[0] == 2


def test_staked_pick_still_blocks_a_second_staked_pick(driven):
    pb, con, queue = driven
    cfg = _cfg()
    queue.append([_cand(eid="c1", edge=0.05)])
    pb.run(cfg, {}, con, TUE, send=False, sport="College")                   # college side: staked
    queue.append([_cand(eid="c1", market="total", side="over", edge=0.06)])
    pb.run(cfg, {}, con, TUE + timedelta(days=1), send=False, sport="College")
    assert con.execute("SELECT market, dollars FROM playbook_picks").fetchall() == [("side", 12.5)]


def test_college_team_total_does_not_take_the_slot_from_a_staked_side(driven):
    pb, con, queue = driven
    queue.append([_cand(eid="c2", market="team_total", side="home_over", edge=0.06), _cand(eid="c2", edge=0.045)])
    pb.run(_cfg(), {}, con, TUE, send=False, sport="College")
    rows = dict(con.execute("SELECT market, dollars FROM playbook_picks").fetchall())
    assert rows == {"side": 12.5, "team_total": 0.0}                         # side staked, team total tracked beside it


def test_tracked_pick_after_a_staked_one_is_still_tracked(driven):
    pb, con, queue = driven
    queue.append([_cand(eid="c3", edge=0.045)])
    pb.run(_cfg(), {}, con, TUE, send=False, sport="College")
    queue.append([_cand(eid="c3", market="team_total", side="home_over", edge=0.06)])
    pb.run(_cfg(), {}, con, TUE + timedelta(days=1), send=False, sport="College")
    queue.append([_cand(eid="c3", market="team_total", side="away_under", edge=0.07)])
    pb.run(_cfg(), {}, con, TUE + timedelta(days=2), send=False, sport="College")
    assert sorted(con.execute("SELECT market, side, dollars FROM playbook_picks").fetchall()) == \
        [("side", "home", 12.5), ("team_total", "home_over", 0.0)]


def test_t1_prices_every_college_team_total_after_the_warm_up():
    from engine.picks import paper_lanes as pl
    kick = datetime(2026, 12, 5, 20, tzinfo=timezone.utc)
    g = {"event_id": "e1", "home": "B", "away": "A", "kick": kick, "wh_tt_home": {"line": 26.0, "over": -115, "under": -105},
         "mkt_tt_home": 26.0, "wh_tt_away": None, "t1": {"level": 0.0, "n": 400, "own_home": 31.5, "own_away": 20.0}}
    assert [c[2] for c in pl.t1_cands([g])] == ["home_over", "home_under"]
    con = duckdb.connect()
    assert pl.log_t1_games(con, _cfg(), datetime(2026, 12, 4, tzinfo=timezone.utc), [g]) == []
    rows = con.execute("SELECT key, lane, edge > 0.03 FROM paper_lane_picks").fetchall()
    assert rows == [("T1|College|e1|team_total|Game|home|over", "T1", True)]
    con2 = duckdb.connect()                                                   # before 400 team-games played: nothing
    pl.log_t1_games(con2, _cfg(), datetime(2026, 12, 4, tzinfo=timezone.utc), [{**g, "t1": {**g["t1"], "n": 399}}])
    assert con2.execute("SELECT count(*) FROM paper_lane_picks").fetchone()[0] == 0


def test_t1_prior_uses_earlier_seasons_for_the_model_and_this_season_for_the_level(monkeypatch):
    from engine.models import college_script
    from engine.picks import playbook as pb
    monkeypatch.setattr(college_script, "_usable", lambda rows, fbs_only=False: rows)
    monkeypatch.setattr(college_script, "vector", lambda r: [1.0, r["x"]])
    old = [{"season": 2025, "x": float(i % 7), "points": 20.0 + (i % 7), "implied": 20.0 + (i % 7)} for i in range(600)]
    cur = [{"season": 2026, "x": 3.0, "points": 99.0, "implied": 21.0} for _ in range(10)]   # 99 must not reach the model
    prior, level, n = pb._t1_prior(old + cur, 2026)
    from engine.models.script import predict
    assert n == 10 and abs(predict(prior, [1.0, 3.0]) - 23.0) < 0.2 and abs(level - (21.0 - predict(prior, [1.0, 3.0]))) < 1e-9


def test_recap_names_tracked_picks_and_their_results():
    from engine.bets import tracker
    from engine.picks import playbook as pb
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    con.execute(pb.ALERTS_SCHEMA)
    now = datetime(2026, 12, 2, 16, tzinfo=timezone.utc)
    msg = ("NBA · PLAYBOOK PAPER PICK (B), DO NOT BET\nDetroit Pistons team total over 110.5 (-115)\nDenver at Detroit, Mon 5:00 PM MT\n"
           "Stake: 0 units ($0) (paper: this lane is not staked (decisions 0025, 0044; config playbook.sports.NBA))\nDon't bet past x.")
    con.execute("INSERT INTO alerts_sent VALUES ('k', ?, 'paper', ?, false)", [now.replace(tzinfo=None) - timedelta(hours=2), msg])
    con.execute("INSERT INTO playbook_picks (pick_key, sport, market, price, units) VALUES ('p', 'NBA', 'team_total', -115, 0)")
    con.execute("INSERT INTO playbook_grades (pick_key, result, nominal_profit, clv_chance, graded_utc) VALUES ('p', 'L', -0.5, -0.03, ?)",
                [now.replace(tzinfo=None) - timedelta(hours=3)])
    text = tracker.not_sent_line(con, now)
    assert "1 tracked pick(s), not bets: 1 this lane is not staked" in text
    assert "Tracked: NBA Detroit Pistons team total over 110.5 (-115)" in text
    assert "Tracked picks graded yesterday: 0-1, -0.50 units at their grade's size, closing-line value after the price -3.0% on 1" in text


def test_lane_change_line_says_tracked_not_sent():
    from engine import lanes
    assert lanes.say_state("staked (team totals paper; news picks staked)") == "sent (team totals tracked, not sent; news picks sent)"
    assert lanes.say_state("paper (news picks staked)") == "tracked, not sent (news picks sent)"
