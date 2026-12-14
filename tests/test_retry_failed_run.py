"""Dec 14: Pinnacle went down for maintenance (503) right after Wagerhouse posted 13 new NFL games; the run failed and nothing retried it."""
import urllib.error
from datetime import datetime, timezone

import duckdb
import pytest

from engine.odds.espn import SourceError
from engine.picks import agent, sources

NOW = datetime(2026, 12, 14, 16, 5, tzinfo=timezone.utc)
FAIL = "Pinnacle is unreachable (HTTP 503, down for maintenance)"


def db(*rows):
    con = duckdb.connect()
    con.execute(agent.SCHEMA)
    for r in rows:
        con.execute("INSERT INTO agent_runs VALUES (?,?,?,?)", list(r))
    return con


def failed(ts, reason="NFL: Wagerhouse posted 13 new NFL game(s)", note=FAIL):
    return [(ts, reason, None, "started"), (ts, reason, False, note)]


def run(con, answers=True, skip=frozenset(), cfg=None):
    started = []
    out = agent.retry_failed(cfg or {}, con, NOW, skip=skip, probe=lambda note, sport: answers,
                             start=lambda reason, sport: started.append((sport, reason)))
    return started, out


def test_failed_on_pinnacle_is_started_again_once_it_answers():
    con = db(*failed("2026-12-14 15:04"))
    started, out = run(con)
    assert started == [("NFL", "retry after a failed run: Wagerhouse posted 13 new NFL game(s)")]
    assert "NFL" in out[0]


def test_not_while_the_source_is_still_down_or_too_soon():
    assert run(db(*failed("2026-12-14 15:04")), answers=False)[0] == []
    assert run(db(*failed("2026-12-14 15:50")))[0] == []          # 15 minutes after the failure


def test_not_after_success_in_progress_or_other_failures():
    ok = [("2026-12-14 15:04", "NFL: scheduled", None, "started"), ("2026-12-14 15:04", "NFL: scheduled", True, "2 messages")]
    assert run(db(*ok))[0] == []
    assert run(db(("2026-12-14 15:04", "NFL: scheduled", None, "started")))[0] == []
    assert run(db(*failed("2026-12-14 15:04", note="claude timed out after 25 minutes")))[0] == []
    assert run(db(*failed("2026-12-13 01:00")))[0] == []          # older than the window: the scheduled run covers it


def test_skips_sports_this_read_starts_and_caps_tries_and_keeps_original_reason():
    con = db(*failed("2026-12-14 15:04"), *failed("2026-12-14 15:15", reason="NBA: scheduled"))
    started, _ = run(con, skip={"NFL"})
    assert started == [("NBA", "retry after a failed run: scheduled")]
    many = [r for i in range(agent.RETRY_MAX) for r in failed(f"2026-12-14 1{i}:00", reason="NFL: retry after a failed run: scheduled")]
    assert run(db(*many))[0] == []
    con = db(*failed("2026-12-14 15:04", reason="NFL: retry after a failed run: scheduled"))
    assert run(con)[0] == [("NFL", "retry after a failed run: scheduled")]
    assert run(db(*failed("2026-12-14 15:04")), cfg={"agent": {"run_on_news": False}})[0] == []


def test_http_error_message_names_the_code(monkeypatch):
    def boom(*a, **k):
        raise urllib.error.HTTPError("https://x", 503, "Service Unavailable", {}, None)
    monkeypatch.setattr(sources.urllib.request, "urlopen", boom)
    with pytest.raises(SourceError, match=r"Pinnacle is unreachable \(HTTP 503, down for maintenance\)"):
        sources._fetch("https://x", "Pinnacle")
