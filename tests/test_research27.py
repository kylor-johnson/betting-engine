"""Research 27 follow-ups: Pinnacle's cached-copy time is stored and used for lag timing; L1 paper picks are labelled fresh or standing."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import duckdb

from engine.odds import snapshots as snap
from engine.picks import paper_lanes as pl
from engine.reports import wagerhouse_edge as we

T0 = datetime(2030, 1, 6, 18, 0)


def _db():
    con = duckdb.connect()
    con.execute(snap.SCHEMA)
    con.execute(pl.SCHEMA)
    return con


def _pin(con, ts, spread, eid="e1", total=44.0):
    con.execute("INSERT INTO line_snapshots VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                [ts, snap.SHARP, "NFL", eid, "Away", "Home", T0 + timedelta(days=1), spread, -110, -110, None, None, total, -110, -110])


def test_save_stores_the_pinnacle_copy_time_once_per_read():
    con = _db()
    now = datetime(2030, 1, 6, 18, 0, tzinfo=timezone.utc)
    made = now - timedelta(minutes=12)
    args = ("NFL", "e1", "A", "H", now + timedelta(days=1), -3.0, -110, -110, None, None, 44.0, -110, -110)
    snap.save(con, [snap.Snap(now, snap.SHARP, *args, copy_utc=made), snap.Snap(now, snap.SHARP, *args, copy_utc=made),
                    snap.Snap(now, snap.WH, *args)])
    assert con.execute("SELECT count(*) FROM line_snapshots").fetchone()[0] == 3
    rows = con.execute("SELECT ts_utc, sport, copy_utc FROM pinnacle_copies").fetchall()
    assert rows == [(now.replace(tzinfo=None), "NFL", made.replace(tzinfo=None))]
    assert we.copy_ages(con) == {("NFL", now.replace(tzinfo=None)): 12.0}


def test_lag_adds_the_copy_age_to_the_time_wagerhouse_stayed_behind():
    t = [T0 + timedelta(minutes=10 * i) for i in range(4)]
    series = [(t[0], -3.0, -3.0), (t[1], -3.0, -4.0), (t[2], -3.0, -4.0), (t[3], -4.0, -4.0)]   # Pinnacle moves at read 1, Wagerhouse at read 3
    kick = T0 + timedelta(days=1)
    plain = we.lag_minutes(series, kick, T0 + timedelta(hours=1), min_move=0.5)
    aged = we.lag_minutes(series, kick, T0 + timedelta(hours=1), min_move=0.5, copy_age={t[1]: 12.0})
    assert plain[0]["stale_min"] == 20.0 and aged[0]["stale_min"] == 32.0


def test_gap_kind_fresh_only_after_an_observed_recent_move():
    con = _db()
    _pin(con, T0, -3.0)
    _pin(con, T0 + timedelta(hours=1), -3.0)
    _pin(con, T0 + timedelta(hours=2), -4.0)                      # Pinnacle moved between the 1h and 2h reads
    assert pl.gap_kind(con, "e1", "spread", T0 + timedelta(hours=2)) == "fresh"
    assert pl.gap_kind(con, "e1", "spread", T0 + timedelta(hours=4)) == "standing"   # last different read 3h before
    assert pl.gap_kind(con, "e1", "total", T0 + timedelta(hours=2)) == "standing"    # total never moved
    assert pl.gap_kind(con, "e9", "spread", T0) == "standing"                        # no reads at all
    # no look-ahead: a move after the pick time is not seen
    assert pl.gap_kind(con, "e1", "spread", T0 + timedelta(hours=1)) == "standing"


def test_backfill_labels_old_l1_picks_and_the_report_splits_them():
    con = _db()
    _pin(con, T0, -3.0)
    _pin(con, T0 + timedelta(hours=1), -4.0)
    con.execute("""INSERT INTO paper_lane_picks (key, lane, sport, event_id, game, market, period, side, line, price, issued_utc, kick_utc, note)
                   VALUES ('L1|NFL|e1|spread|home', 'L1', 'NFL', 'e1', 'Away at Home', 'spread', 'Game', 'home', -3.0, -110, ?, ?, '')""",
                [T0 + timedelta(hours=1), T0 + timedelta(days=1)])
    assert pl.backfill_gap_kind(con) == 1
    assert con.execute("SELECT gap_kind FROM paper_lane_picks").fetchone()[0] == "fresh"
    text = pl.report(con, {"models": {"paper_lanes": {"enabled": True}}, "timezone_display": "America/Denver"}, T0.replace(tzinfo=timezone.utc))
    assert "of which fresh gap" in text and "of which standing gap" in text
