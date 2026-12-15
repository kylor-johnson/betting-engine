"""Decision 0063: the move test in the Monday scorecard, and the Sharp red-team log."""
from __future__ import annotations

from datetime import datetime, timedelta

import duckdb

from engine.reports import move_test


def test_fit_and_verdict_words():
    b, se = move_test.fit([1, -1, 2, -2, 1, -1], [0.5, -0.5, 1, -1, 0.5, -0.5])
    assert abs(b - 0.5) < 1e-9 and se == 0
    assert move_test.verdict(None, None, 0) == "too few to tell"
    assert move_test.verdict(0.5, 0.01, 20) == "too few to tell"
    assert move_test.verdict(0.25, 0.02, 150) == "passes the move test"
    assert move_test.verdict(0.25, 0.02, 60).startswith("sees something first; judged at 100")
    assert move_test.verdict(0.05, 0.01, 500).startswith("sees something first, too little")
    assert move_test.verdict(0.02, 0.05, 500) == "no sign it knows anything before the market"
    assert move_test.verdict(-0.2, 0.05, 500) == "points the wrong way, beyond luck"


def test_sides_scored_against_pinnacle_close():
    """Our number 2 points off the market each game; Pinnacle's close moves half of it: share +0.50."""
    con = duckdb.connect()
    con.execute("""CREATE TABLE playbook_candidates (sport VARCHAR, market VARCHAR, event_id VARCHAR, side VARCHAR, own_value DOUBLE,
                   market_value DOUBLE, kickoff_utc TIMESTAMP, game VARCHAR, first_seen_utc TIMESTAMP, cand_key VARCHAR, line DOUBLE)""")
    con.execute("CREATE TABLE line_snapshots (source VARCHAR, event_id VARCHAR, ts_utc TIMESTAMP, home_spread DOUBLE, total DOUBLE)")
    t = datetime(2026, 12, 6, 18)
    for i in range(40):
        sign = 1 if i % 2 else -1
        mkt = -3.0                                    # market: home -3 (our scale: home margin 3)
        own = mkt + 2 * sign
        con.execute("INSERT INTO playbook_candidates VALUES ('NFL','side',?, 'home', ?, ?, ?, 'A at B', ?, '', 0)",
                    [f"e{i}", own, mkt, t, t - timedelta(days=2)])
        # the close in home_spread terms: our scale is -home_spread, so a margin of mkt + sign is home_spread -(mkt + sign)
        con.execute("INSERT INTO line_snapshots VALUES ('pinnacle', ?, ?, ?, 44)", [f"e{i}", t - timedelta(minutes=5), -(mkt + sign)])
    assert move_test.results(con) == [("NFL", "side", 40, 0.5, 0.0, "sees something first; judged at 100 games")]
    out = move_test.lines(con)
    assert out[0].startswith("MOVE TEST") and "bar back to money is 0.2 on 100+ games" in out[0]
    assert out[1] == "• NFL spreads: +0.50 (luck ±0.00) on 40. Sees something first; judged at 100 games."


def _lines_con():
    con = duckdb.connect()
    con.execute("""CREATE TABLE line_snapshots (source VARCHAR, sport VARCHAR, event_id VARCHAR, away VARCHAR, home VARCHAR, start_utc TIMESTAMP,
                   ts_utc TIMESTAMP, home_spread DOUBLE, total DOUBLE)""")
    kick = datetime(2026, 12, 13, 18)
    rows = [("wagerhouse", datetime(2026, 12, 9, 15), -2.5, 54.5), ("wagerhouse", datetime(2026, 12, 9, 18), -3.0, 55.5),
            ("pinnacle", datetime(2026, 12, 13, 17, 55), -3.5, 55.0), ("pinnacle", datetime(2026, 12, 13, 19), -9.0, 70.0)]  # last is after kickoff
    for src, ts, hs, tot in rows:
        con.execute("INSERT INTO line_snapshots VALUES (?, 'NFL', 'g1', 'Chicago Bears', 'Buffalo Bills', ?, ?, ?, ?)", [src, kick, ts, hs, tot])
    return con


def test_redteam_grades_their_number_and_yours_against_pinnacle_close():
    from engine.reports import redteam
    con = _lines_con()
    # the over at 53.5, received before our first read (so "yours" is the first read after: 54.5); Pinnacle closes 55
    redteam.add(con, source="Sharp", received_utc=datetime(2026, 12, 9, 14), sport="NFL", team="Chicago Bears", market="total",
                side="over", line=53.5, price=-110, units=0.75, text="Bears Over 53.5")
    # Bears +3.5, received after the 18:00 read (Wagerhouse home -3 = Bears +3); Pinnacle closes Bills -3.5 = Bears +3.5
    redteam.add(con, source="Sharp", received_utc=datetime(2026, 12, 9, 19), sport="NFL", team="Chicago Bears", market="side",
                side="Chicago Bears", line=4.0, price=-110, units=1, text="Bears +4")
    redteam.add(con, source="Sharp", received_utc=datetime(2026, 12, 9, 19), sport="NFL", team="Jacksonville Jaguars", market="prop",
                side="over", line=15.5, price=-110, units=0.5, text="J.K. Dobbins rushing yards over 15.5")
    rs = {r["market"]: redteam.grade(con, r) for r in redteam.rows(con)}
    assert rs["total"]["yours"] == 54.5 and rs["total"]["close"] == 55.0 and rs["total"]["his"] == 1.5 and rs["total"]["yours_pts"] == 0.5
    assert rs["side"]["yours"] == 3.0 and rs["side"]["close"] == 3.5 and rs["side"]["his"] == 0.5 and rs["side"]["yours_pts"] == -0.5
    assert rs["prop"]["his"] is None                  # props are logged, not graded
    line = redteam.summary(con)
    assert line.startswith("RED TEAM (outside picks you forwarded; a check on them, never an input): 3 logged.")
    assert "Their number: +1.0 points against Pinnacle's close on 2" in line and "+0.0 points against Pinnacle's close on 2" in line


def test_redteam_unknown_game_is_refused():
    import pytest
    from engine.reports import redteam
    con = _lines_con()
    with pytest.raises(ValueError):
        redteam.add(con, source="Sharp", received_utc=datetime(2026, 12, 9, 14), sport="NFL", team="Denver Broncos", market="total",
                    side="over", line=40, price=-110, units=1)
