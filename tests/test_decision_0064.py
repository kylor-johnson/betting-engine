"""Decision 0064: props lanes the pick rule cannot issue are judged on their paper suggestions and the move test."""
from __future__ import annotations

from engine.reports import scorecard


def _st(w):
    return {"weights": {"prop": w}, "min_edge": {"prop": 0.04}, "check_points": {"prop": 0.15}}


def test_gap_needed_at_minus_110():
    # edge = weight x gap - (0.5238 - 0.5); 4% needs gap = 0.0638 / weight
    assert abs(scorecard.prop_gap_needed(_st(0.25)) - 0.2552) < 0.001
    assert abs(scorecard.prop_gap_needed(_st(0.15)) - 0.4254) < 0.001
    assert abs(scorecard.prop_gap_needed(_st(0.5)) - 0.1276) < 0.001       # the Nov 23-24 weight: under the 15-point CHECK, so it issued
    assert scorecard.prop_gap_needed(_st(0.0)) == float("inf")


def test_props_line_says_it_cannot_issue_and_uses_the_paper_record(monkeypatch):
    from engine.models import props
    monkeypatch.setattr(props, "paper_record", lambda con, sport: {"graded": 10, "won": 4, "lost": 6, "units": -2.4, "luck": 6.3,
                                                                  "clv": -0.027, "n_clv": 40, "clv_luck": 0.004})
    cfg = {"playbook": {"sports": {"NBA": {"props": True, "props_stake": False, "weights": {"prop": 0.25}}}}}
    moves = [("NBA", "prop", 5223, 0.049, 0.009, "sees something first, too little to beat the price (bar 0.2)")]
    line = scorecard.props_line(None, cfg, "NBA props", "NBA", "p.market = 'prop'", moves)
    assert line.startswith("• NBA props (tracked, not sent): The pick rule cannot issue at today's settings: the model counts 25%")
    assert "needs a 26-point disagreement to clear the 4% bar, and 15+ points is held for research" in line
    assert "4-6, -2.4 units (luck ±6.3); -2.7% against the close on 40 (luck ±0.4%). Losing to the close, beyond luck." in line
    assert "Move test: +0.05 (luck ±0.01) on 5,223, sees something first, too little to beat the price (bar 0.2). Gates since" in line
