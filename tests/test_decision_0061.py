"""Decision 0061 (research 40, Kylor Dec 14: "yes" to questions 2 and 3): the recap's model lines lead with closing-line value after the
price and its luck range, record second; the props paper-suggestion line counts every model version and leads with closing-line value
after Pinnacle's price."""
from __future__ import annotations

from datetime import datetime, timedelta

import duckdb

from engine.bets import tracker as tr
from engine.models import props
from engine.picks import playbook as pb


def _con_with_picks(rows):
    con = duckdb.connect()
    con.execute(pb.SCHEMA)
    for i, (units, market, price, cc) in enumerate(rows):
        con.execute("INSERT INTO playbook_picks (pick_key, sport, market, price, units) VALUES (?, 'NFL', ?, ?, ?)", [f"k{i}", market, price, units])
        con.execute("INSERT INTO playbook_grades (pick_key, result, clv_chance) VALUES (?, 'W', ?)", [f"k{i}", cc])
    return con


def test_tracked_line_leads_with_clv_after_the_price_and_says_inside_luck():
    # sides store win chance on the number: 0.5 + stored - 52.4% needed at -110; team totals are stored after the price already
    con = _con_with_picks([(0, "side", -110, 0.03), (0, "side", -110, -0.01), (0, "team_total", -115, -0.02), (0.5, "side", -110, 0.0)])
    lead = tr.clv_lead(con, "Model, tracked, not sent")
    assert lead.startswith("-1.") and "against the close after the price on 3" in lead and "inside luck" in lead and lead.endswith("record ")
    assert "on 1" in tr.clv_lead(con, "Model")             # the staked line counts only staked picks
    assert tr.clv_lead(con, "You, everything") == ""         # Kylor's own lines are unchanged


def test_a_lane_clearly_below_the_close_is_called_beyond_luck():
    con = _con_with_picks([(0, "team_total", -110, -0.03 + 0.001 * i) for i in range(30)])
    assert "below zero beyond luck" in tr.clv_lead(con, "Model, tracked, not sent")


def test_paper_line_counts_every_version_and_leads_with_clv():
    con = duckdb.connect()
    con.execute(props.SCHEMA)
    now = datetime(2026, 11, 22, 12, 0)
    start = (now + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    cols = ("ts_utc, start_utc, away, home, player, player_id, team, stat, line, over_price, under_price, market_p_over, model_p_over, "
            "model_median, projection, season, through_week, sport")
    con.execute(f"INSERT INTO prop_evals ({cols}) VALUES (?,?,'A','H','P','p1','T','receptions',4.5,-110,-110,0.5,0.62,4,4,2026,11,'NFL')", [now, start])
    props.log_paper(con, "NFL", 0.05, "pA", now)
    # Pinnacle closes the Over at 55% no-vig on the same line, the player catches 7: a win, +2.6% after Pinnacle's -110
    con.execute(f"INSERT INTO prop_evals ({cols}) VALUES (?,?,'A','H','P','p1','T','receptions',4.5,-120,100,0.55,0.6,4,4,2026,11,'NFL')",
                [now + timedelta(hours=20), start])
    con.execute("UPDATE prop_evals SET outcome = 7")
    rec = props.paper_record(con, "NFL")
    assert rec["n_clv"] == 1 and abs(rec["clv"] - (0.55 - 110 / 210)) < 1e-9 and rec["luck"] > 0
    text = props.paper_text(rec)
    assert "every model version" in text and "which Wagerhouse does not offer" in text
    assert text.index("against the close") < text.index("issued")


def test_teaser_ticket_carries_ticket_units_decision_0062():
    from datetime import timezone
    from engine.picks import teasers
    from test_audit24 import _con
    for size, want in ((None, (1.0, 50.0)), (1.5, (1.5, 75.0))):
        con = _con()
        kick = datetime(2030, 1, 5, 18)
        for i, (eid, team) in enumerate((("g1", "A"), ("g2", "B"))):
            con.execute("INSERT INTO teaser_legs VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                        [f"leg{i}", datetime(2030, 1, 1, i), eid, f"X at {team}", "home", team, 1.5, 7.5, 44.0, kick, "2029-12-31", "v"])
        st = {"enabled": True, "real_money": True}
        if size is not None:
            st["ticket_units"] = size
        cfg = {"teasers": st, "unit": 25, "units_by_sport": {"NFL": 50}, "timezone_display": "America/Denver",
               "playbook": {"game_cap_units": 0}}          # the live config: no per-game cap (decision 0041)
        out = teasers.tickets_to_send(cfg, con, datetime(2030, 1, 2, tzinfo=timezone.utc), send=False)
        assert con.execute("SELECT units, dollars FROM teaser_tickets").fetchone() == want
        assert f"(${want[1]:g})" in out[0]
