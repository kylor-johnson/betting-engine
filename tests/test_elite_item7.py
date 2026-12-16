"""Elite plan item 7 (decision 0074): one calendar of fixed review dates, read by the scorecard and the self-review; the charter says so."""
from __future__ import annotations

from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_calendar():
    from engine.reports import gates
    assert gates.next_review(date(2026, 12, 16)) == date(2027, 1, 5)
    assert gates.next_review(date(2027, 1, 5)) == date(2027, 2, 15)
    assert gates.next_review(date(2027, 9, 1)) == date(2028, 1, 5)
    assert all(gates.is_review_day(d) for d in gates.FIRST_LOOK.values())


def test_every_lane_has_a_fixed_first_look_and_the_self_review_uses_it():
    from engine.reports import gates, scorecard, self_review
    for label, *_ in scorecard.LANES:
        assert label in gates.FIRST_LOOK and self_review.PLAN[label]["date"] == gates.FIRST_LOOK[label].isoformat()
        assert "count" not in self_review.PLAN[label]
    assert not hasattr(self_review, "RELOOK_DAYS")
    assert date.fromisoformat(self_review.NEWS_DESK["date"]) == gates.FIRST_LOOK["NFL news desk (timing)"]


def test_charter_names_the_dates_and_points_money_at_the_bars():
    text = (ROOT / "CHARTER.md").read_text()
    guard = text[text.index("7. **A lane's state"):text.index("## Locked decisions")]
    for d in ("Jan 5", "Feb 15", "Apr 20", "Sep 1"):
        assert d in guard
    money = text[text.index("## Money"):text.index("## What \"working\" looks like")]
    assert "0069" in money and "+2.4 points of win chance on 100" not in money
    assert "pre-registration committed" in text


def test_every_scorecard_lane_line_names_its_fixed_date():
    import duckdb
    from engine import config
    from engine.picks import playbook
    from engine.reports import scorecard
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    lines = [l for l in scorecard.lane_lines(con, config.load_config()) if l.startswith("• ")]
    assert len(lines) == len(scorecard.LANES) and all("then each fixed review date" in l for l in lines)
