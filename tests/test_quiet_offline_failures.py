"""Kylor, Dec 2 ("like what the fuck is this?"): read failures while the Mac is asleep or offline are not sent; stale failures are not
sent late once a later read worked; a dropped connection is retried once."""
from datetime import datetime, timedelta, timezone

import duckdb

from engine import poll
from engine.odds.espn import SourceError

NOW = datetime(2026, 12, 3, 4, 0, tzinfo=timezone.utc)


def test_network_errors_are_recognised():
    assert poll._network_error(ConnectionResetError(54, "Connection reset by peer"))
    assert poll._network_error(SourceError("Wagerhouse System/authenticateCustomer failed: URLError"))
    assert not poll._network_error(SourceError("Wagerhouse returned no lines"))


def test_stale_failure_not_sent_late_after_a_good_read(monkeypatch):
    con = duckdb.connect()
    con.execute("CREATE TABLE alerts_sent (key VARCHAR, ts_utc TIMESTAMP, kind VARCHAR, text VARCHAR, delivered BOOLEAN)")
    con.execute("CREATE TABLE polls (ts_utc TIMESTAMP, ok BOOLEAN, wagerhouse_games INT, market_games INT, error VARCHAR)")
    t = (NOW - timedelta(hours=3)).replace(tzinfo=None)
    con.execute("INSERT INTO alerts_sent VALUES ('fail|1', ?, 'failure', 'Line read FAILED: URLError', false)", [t])
    con.execute("INSERT INTO alerts_sent VALUES ('lane|1', ?, 'lane', 'LANE CHANGED', false)", [t])
    con.execute("INSERT INTO polls VALUES (?, true, 1, 1, '')", [t + timedelta(hours=1)])
    sent = []
    monkeypatch.setattr(poll.telegram, "send", lambda env, text, kind: sent.append(text) or True)
    out = []
    poll.resend_system(con, {}, NOW, out)
    assert sent == ["LANE CHANGED"]
    assert con.execute("SELECT count(*) FROM alerts_sent WHERE NOT delivered").fetchall()[0][0] == 0
