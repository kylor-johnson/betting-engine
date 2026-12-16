"""The Monday scorecard (Kylor, Dec 1): one line per lane against the close, its record and its verdict count; Mondays from 9am, once."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import duckdb

from engine.picks import playbook, teasers
from engine.reports import scorecard

MT = ZoneInfo("America/Denver")


def test_due_only_monday_from_9am_once():
    mon9 = datetime(2026, 12, 7, 9, 5, tzinfo=MT)
    assert scorecard.due(mon9, None)
    assert not scorecard.due(mon9, "2026-12-07")                      # already sent today
    assert not scorecard.due(mon9.replace(hour=8), None)              # before 9am
    assert not scorecard.due(mon9 + timedelta(days=1), None)          # Tuesday


def test_verdict_words():
    assert scorecard.verdict(None, 0, None) == "too few to tell"
    assert scorecard.verdict(0.05, 9, 0.01) == "too few to tell"
    assert scorecard.verdict(0.03, 40, 0.02) == "beating the close, beyond luck"
    assert scorecard.verdict(-0.03, 40, 0.02) == "losing to the close, beyond luck"
    assert scorecard.verdict(0.01, 40, 0.02) == "inside luck, no answer yet"


def _con():
    con = duckdb.connect()
    con.execute("""CREATE TABLE playbook_picks (pick_key VARCHAR, sport VARCHAR, market VARCHAR, price DOUBLE, units DOUBLE, first_seen_utc TIMESTAMP)""")
    con.execute("""CREATE TABLE playbook_grades (pick_key VARCHAR, result VARCHAR, profit_units DOUBLE, nominal_profit DOUBLE, clv_chance DOUBLE)""")
    con.execute(teasers.SCHEMA)
    t = datetime(2026, 12, 2, 18)
    for i in range(12):           # 12 college sides, 7-5, each +2% after the price at -110
        con.execute("INSERT INTO playbook_picks VALUES (?, 'College', 'side', -110, 1, ?)", [f"c{i}", t])
        con.execute("INSERT INTO playbook_grades VALUES (?, ?, ?, ?, ?)",
                    [f"c{i}", "W" if i < 7 else "L", 0.909 if i < 7 else -1, None, 0.02 + playbook.chance_needed(-110) - 0.5 + (0.001 * (i % 3))])
    con.execute("INSERT INTO teaser_legs (leg_key, first_seen_utc, line) VALUES ('d1', ?, 2.5), ('d0', '2026-11-25', 1.5)", [t])
    con.execute("INSERT INTO teaser_grades (leg_key, result) VALUES ('d1', 'W'), ('d0', 'L')")
    return con


def test_text_has_a_line_per_lane_with_record_and_close():
    cfg = {"timezone_display": "America/Denver", "playbook": {"live_since": "2026-11-23"},
           "teasers": {"ticket_legs": "underdog", "underdog_since": "2026-12-01"}}
    out = scorecard.text(_con(), cfg, datetime(2026, 12, 7, 17, tzinfo=timezone.utc))
    lines = out.splitlines()
    assert lines[0].startswith("SCORECARD, Mon Dec 7 (not a bet). Nothing to do.")
    assert len(lines) == 2 + len(scorecard.LANES) + 1 + 2          # + the news-led line (item 4) and the shadow-stakes line (item 6)
    assert any(x.startswith("• News-led picks") for x in lines)
    assert lines[-1].startswith("MOVE TEST: not available")          # decision 0063; this test database has no candidates table
    teaser = next(x for x in lines if "NFL underdog teaser legs" in x)
    assert "NFL underdog teaser legs (sent): 1-0" in teaser and "(before then: 0-1)" in teaser and "0 of 100" not in teaser
    college = next(x for x in lines if "College spreads and totals" in x)
    assert "7-5, +1.4 units" in college and "+2.1% against the close after the price on 12" in college
    assert "Gates since Dec 17 (decision 0069): none judged yet" in college and "money: 0 of 100 picks" in college   # picks predate the bars
    assert "NBA props" in out and "no picks with a close yet" in out


def test_poll_sends_it_as_a_recap():
    from pathlib import Path
    src = (Path(__file__).resolve().parents[1] / "src/engine/poll.py").read_text()
    assert "_sc.due(" in src and '_sc.text(con, cfg, now), kind="recap"' in src
