"""Doc drift (elite plan item 2): the generated STATUS table cannot say something the code no longer does."""
from __future__ import annotations

import duckdb

from engine import config, lanes
from engine.picks import playbook


def _status() -> str:
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    return lanes.table_markdown(config.load_config(), con)


def test_no_cap_of_zero():
    """0 turns a cap off (decision 0041); STATUS said 'at most 0 a game and 0 a week'."""
    out = _status()
    assert "at most 0 " not in out
    assert lanes.cap_text(0, "a game") == "no cap a game" and lanes.cap_text(2, "a game") == "at most 2 a game"


def test_every_model_that_passed_cites_its_latest_check():
    """A model marked passed and switched on prints its latest check beside the old result (wind: decision 0058)."""
    cfg = config.load_config()
    missing = [n for lane in lanes.lanes(cfg).values() for n, m in (lane.get("models") or {}).items()
               if m["status"] in ("passed", "passed_weak") and lanes.model_on(cfg, m) and not m.get("latest_check")]
    assert not missing, f"models marked passed with no latest_check in config.yaml: {missing}"
    assert "latest check:" in _status()


def test_status_closing_line_value_is_after_the_price():
    """STATUS's lane record reads the one-scale number (decision 0069), never the mixed average it used to print."""
    con = duckdb.connect()
    con.execute(playbook.SCHEMA)
    con.execute("INSERT INTO playbook_picks (pick_key, sport, market, price, units) VALUES ('k', 'NFL', 'side', -110, 1)")
    con.execute("INSERT INTO playbook_grades (pick_key, result, profit_units, clv_chance) VALUES ('k', 'W', 0.909, 0.05)")
    line = playbook.lane_record(con, "NFL", False)
    assert "closing-line value after the price" in line and "+2.6%" in line     # 0.55 - 0.524, not the stored +5.0
