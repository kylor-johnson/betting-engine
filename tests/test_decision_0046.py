"""Decision 0046 (research 31, Kylor Dec 1: "yes, build 0046"): plain fixes to decision 0045.
R1 a tracked row never takes the |staked key; R2 the tracker credits a bet to the sent pick first; R3 the slot is a stored column, so a
wording change cannot bring 0045's bug 1 back; R4 a paper lane T1 failure cannot stop the College pass; the recap names tracked picks in
issue order with a reason, and a teaser by its legs."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import duckdb

from test_decision_0045 import TUE, _cand, driven  # noqa: F401  (driven is a fixture)
from test_tuning_check import _cfg, _tracked_nfl_cfg


def test_tracked_row_after_a_staked_news_pick_gets_the_tracked_key(driven):   # R1
    pb, con, queue = driven
    cfg = _tracked_nfl_cfg()
    queue.append([_cand(edge=0.05, news_edge=0.03)])                 # Tuesday: the news is what clears the bar: staked
    pb.run(cfg, {}, con, TUE, send=False, sport="NFL")
    queue.append([_cand(edge=0.05)])                                  # Thursday: the script alone likes the same side: tracked
    pb.run(cfg, {}, con, TUE + timedelta(days=2), send=False, sport="NFL")
    rows = con.execute("SELECT pick_key, dollars, slot FROM playbook_picks ORDER BY first_seen_utc").fetchall()
    assert rows == [("g1|side|home", 25.0, "staked"), ("g1|side|home|tracked", 0.0, "tracked")]


def test_slot_is_stored_so_a_wording_change_does_not_block_a_news_pick(driven):   # R3
    pb, con, queue = driven
    cfg = _tracked_nfl_cfg()
    queue.append([_cand(edge=0.05)])
    pb.run(cfg, {}, con, TUE, send=False, sport="NFL")
    con.execute("UPDATE playbook_picks SET paper_reason = 'some future wording'")   # a wording edit in _paper_or_staked
    queue.append([_cand(edge=0.05, news_edge=0.03)])
    pb.run(cfg, {}, con, TUE + timedelta(days=3), send=False, sport="NFL")
    rows = con.execute("SELECT pick_key, dollars, slot FROM playbook_picks ORDER BY first_seen_utc").fetchall()
    assert rows == [("g1|side|home", 0.0, "tracked"), ("g1|side|home|staked", 25.0, "staked")]


def test_backfill_fills_the_slot_once_from_the_old_words():
    from engine.picks import playbook as pb
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    for key, market, dollars, reason in (("a|side|home", "side", 25.0, None),
                                         ("b|side|home", "side", 0.0, "paper: NFL sides are tracked, not sent (decision 0044)"),
                                         ("c|total|over", "total", 0.0, "paper: this lane is not staked (decisions 0025, 0044)"),
                                         ("d|side|away", "side", 0.0, "paper: playbook picks are down 11.0 units (stop at 10)"),
                                         ("NBA|p|1|pts|over|4.5", "prop", 0.0, "paper: this lane is not staked")):
        con.execute("INSERT INTO playbook_picks (pick_key, market, dollars, paper_reason) VALUES (?,?,?,?)", [key, market, dollars, reason])
    pb._backfill(con)
    got = dict(con.execute("SELECT pick_key, slot FROM playbook_picks").fetchall())
    assert got == {"a|side|home": "staked", "b|side|home": "tracked", "c|total|over": "tracked", "d|side|away": "staked",
                   "NBA|p|1|pts|over|4.5": None}


def test_stopped_stakeable_pick_holds_the_staked_slot(driven, monkeypatch):
    pb, con, queue = driven
    cfg = _cfg()
    monkeypatch.setattr(pb, "down_units", lambda *a, **k: -50.0)       # the college stop has tripped
    queue.append([_cand(eid="c1", edge=0.05)])
    pb.run(cfg, {}, con, TUE, send=False, sport="College")
    queue.append([_cand(eid="c1", market="total", side="over", edge=0.06)])
    pb.run(cfg, {}, con, TUE + timedelta(hours=1), send=False, sport="College")
    rows = con.execute("SELECT pick_key, dollars, slot FROM playbook_picks").fetchall()
    assert rows == [("c1|side|home", 0.0, "staked")]                   # $0 by the stop, still the staked slot; the total is blocked


def test_tracker_credits_a_bet_to_the_sent_pick_before_a_tracked_one():   # R2
    from engine.bets import tracker as tr
    from engine.bets.history import Leg, Wager
    kick = datetime(2026, 12, 7, 18, tzinfo=timezone.utc)
    tracked = tr.Rec("g1|side|home", "pick", "NFL", TUE, "Away Team at Home Team", "side", "home", "Home Team -3", -3.0, -110, 25.0,
                     "Home Team -3", kick, None, None, 50.0, paper=True)
    sent = tr.Rec("g1|side|home|staked", "pick", "NFL", TUE + timedelta(days=3), "Away Team at Home Team", "side", "home", "Home Team -2.5",
                  -2.5, -110, 25.0, "Home Team -2.5", kick, None, None, 50.0, paper=False)
    leg = Leg(1, "spread", "", "Away Team", "Home Team", "Home Team", -2.5, -2.5, 0.0, 0.0, "", -110, None, "", "Game")
    w = Wager(1, 1, "S", "pregame", TUE + timedelta(days=3, minutes=10), 25.0, 22.73, 0.0, 0.0, "O", False, "", "Home Team -2.5", "", [leg])
    w.ignore, w.note = False, ""
    recs = [tracked, sent]                                              # issue order, as recommendations() returns them
    assert tr.match(recs, [w]) == []
    assert sent.matched == [w] and tracked.matched == []
    assert recs == [tracked, sent]                                      # the caller's order is unchanged


def test_t1_failure_does_not_stop_the_college_pass(monkeypatch):     # R4
    from engine.models import college_script
    from engine.picks import playbook as pb

    def boom(*a, **k):
        raise ValueError("CFBD cache incomplete")
    monkeypatch.setattr(college_script, "build", lambda state=None: [{"season": 2026}])
    monkeypatch.setattr(college_script, "fit_live", lambda rows: None)
    monkeypatch.setattr(college_script, "event_teams", lambda: {})
    monkeypatch.setattr(pb, "_latest", lambda *a, **k: {})
    monkeypatch.setattr(pb, "_team_totals", lambda *a, **k: {})
    monkeypatch.setattr(pb, "_t1_prior", boom)
    games, problems = pb._live_college(duckdb.connect(), datetime.now(timezone.utc))
    assert games == [] and len(problems) == 1 and "paper lane T1 skipped" in problems[0] and "unaffected" in problems[0]


def test_t1_logging_failure_is_a_problem_line_not_a_failed_pass(driven, monkeypatch):
    from engine.picks import paper_lanes
    pb, con, queue = driven
    cfg = _cfg()

    def boom(*a, **k):
        raise RuntimeError("no rows")
    monkeypatch.setattr(paper_lanes, "log_t1_games", boom)
    queue.append([_cand(eid="c1", edge=0.05)])
    out, _ = pb.run(cfg, {}, con, TUE, send=False, sport="College")
    assert not any("playbook College failed" in m for m in out)
    assert any("paper lane T1 skipped" in m for m in out)
    assert con.execute("SELECT dollars FROM playbook_picks").fetchone()[0] == 12.5     # the college B pick is still issued


def test_recap_names_tracked_picks_in_order_with_a_reason_and_teasers_by_legs():
    from engine.bets import tracker as tr
    con = duckdb.connect()
    con.execute("CREATE TABLE alerts_sent (key VARCHAR, kind VARCHAR, text VARCHAR, ts_utc TIMESTAMP)")
    now = datetime(2026, 12, 2, 16, tzinfo=timezone.utc)
    t = now.replace(tzinfo=None)
    rows = [("playbook|b", t - timedelta(hours=2), "NBA · PLAYBOOK PAPER PICK (B), DO NOT BET\nTeam B over 210.5 (-110)\nx\n"
             "Stake: 0 units ($0) (paper: this lane is not staked (decisions 0025, 0044; config playbook.sports.NBA))"),
            ("playbook|a", t - timedelta(hours=10), "NFL · PLAYBOOK PAPER PICK (A), DO NOT BET\nTeam A -3 (-110)\nx\n"
             "Stake: 0 units ($0) (paper: NFL sides are tracked, not sent (decision 0044; config x))"),
            ("teaser|x", t - timedelta(hours=5), "NFL · PAPER TEASER (A), DO NOT BET\n2-team 6-point teaser at -110:\n"
             "Rams +7.5 (from +1.5), Chiefs at Rams, Thu\nBengals -1.5 (from -7.5), Bengals at Browns, Sun\n"
             "Stake: 0 units ($0) (paper: playbook picks are down 11.0 units (stop at 10); Kylor restarts)")]
    for k, ts, text in rows:
        con.execute("INSERT INTO alerts_sent VALUES (?, 'paper', ?, ?)", [k, text, ts])
    lines = tr.not_sent_line(con, now).splitlines()
    named = [l for l in lines if l.startswith("Tracked:")]
    assert named == ["Tracked: NFL Team A -3 (-110) (tracked market)",
                     "Tracked: NFL teaser Rams +7.5 + Bengals -1.5 (stop tripped)",
                     "Tracked: NBA Team B over 210.5 (-110) (tracked lane)"]
