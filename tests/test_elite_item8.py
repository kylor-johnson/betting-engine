"""Decision 0068 (elite plan item 8): the cuts are switches, each one reversible, and what keeps running still runs."""
from __future__ import annotations

import json

from engine import config


def test_cut_switches():
    cfg = config.load_config()
    pl = cfg["models"]["paper_lanes"]
    assert pl["l1"] is False and pl["d1b"] is False and pl["f1"] is True and pl["t1"] is True
    pb = cfg["playbook"]
    assert pb["news_props"]["enabled"] is False and pb["freeze_weights"] is True and pb["learned_weights"] is True
    assert pb["sports"]["NFL"]["props"] is True and pb["sports"]["NFL"]["props_issue"] is False
    assert pb["sports"]["NBA"]["props"] is True and pb["sports"]["NBA"]["props_issue"] is False
    assert pb["sports"]["College"]["off_markets"] == ["team_total"]


def test_college_team_totals_graded_c_and_never_take_the_slot():
    from engine.picks import playbook as pb
    st = pb.settings(config.load_config(), "College")
    base = {"event_id": "g", "news_edge": 0.0, "check": False}
    tt = {**base, "market": "team_total", "side": "home_over", "edge": 0.09}
    side = {**base, "market": "side", "side": "home", "edge": 0.04}
    out = pb.grade_all([tt, side], st)
    assert [(c["market"], c["grade"]) for c in out] == [("side", "B")]


def test_frozen_weights_report_but_never_move(tmp_path, monkeypatch):
    from engine.reports import self_review
    from test_decision_0057 import _cfg, _con_with_candidates
    monkeypatch.setattr(self_review, "LEARNED", tmp_path / "learned.json")
    (tmp_path / "learned.json").write_text(json.dumps({"NBA": {"team_total": {"weight": 0.0}}}))
    cfg = _cfg()
    cfg["playbook"]["freeze_weights"] = True
    con = _con_with_candidates(n=400, true_w=0.9)           # the fit says move, far beyond luck
    out = self_review.learn_weights(con, cfg, __import__("datetime").datetime(2026, 12, 21))
    r = next(x for x in out if x["market"] == "total")
    assert r["new"] is not None and r["applied"] is False
    assert json.loads((tmp_path / "learned.json").read_text()) == {"NBA": {"team_total": {"weight": 0.0}}}
    assert self_review.learned_for("NBA") == {"team_total": 0.0}       # the weight in force is kept, not reset


def test_props_priced_and_logged_but_not_issued(monkeypatch):
    """A full playbook pass with one A prop: with props_issue off it is logged as a candidate (the move test reads it) and never issued."""
    from datetime import datetime, timezone
    import duckdb
    from engine import version
    from engine.picks import playbook as pb
    for name, fn in (("live_games", lambda con, now, sport="NFL": ([], [])), ("moved_against", lambda *a, **k: None),
                     ("down_units", lambda *a, **k: 0.0), ("card", lambda *a, **k: ""), ("apply_news", lambda *a, **k: []),
                     ("load_checks", lambda *a, **k: {}), ("candidates", lambda *a, **k: []), ("prop_candidates", lambda *a, **k: ["p"]),
                     ("grade_props", lambda cands, st, checks: [{"grade": "A", "market": "prop", "event_id": "e"}])):
        monkeypatch.setattr(pb, name, fn)
    monkeypatch.setattr(version, "stamp", lambda *a, **k: "test")
    seen = {"logged": [], "issued": 0}
    monkeypatch.setattr(pb, "log_candidates", lambda con, sport, cands, now: seen["logged"].extend(c["market"] for c in cands) or 0)
    monkeypatch.setattr(pb, "_issue_props", lambda *a, **k: seen.__setitem__("issued", seen["issued"] + 1) or [])
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    cfg = config.load_config()
    now = datetime(2026, 12, 20, 15, tzinfo=timezone.utc)
    pb.run(cfg, {}, con, now, send=False, props_ctx=("model", []), sport="NFL")
    assert seen == {"logged": ["prop"], "issued": 0}
    cfg["playbook"]["sports"]["NFL"]["props_issue"] = True                 # the switch back on: issued again
    pb.run(cfg, {}, con, now, send=False, props_ctx=("model", []), sport="NFL")
    assert seen["issued"] == 1
