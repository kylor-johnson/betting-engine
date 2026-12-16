"""The lanes (five from the charter, plus NFL Wong teasers since 2026-11-24) and the generated status table (CHARTER.md, drift guard).

Everything here is built from `config.yaml` (the `lanes:` section and the switches it points to) and the
database. Nothing about a lane is typed by hand in a card, a message or the status table.
"""
from __future__ import annotations

import hashlib
from datetime import timezone
from pathlib import Path

from engine import config

STATUS_WORDS = {
    "passed": "passed a test",
    "passed_weak": "passed a test, weaker lately",
    "testing": "still being tested",
    "failed": "tested, failed, switched off",
    "overridden": "staked by Kylor's choice (decisions 0019, 0026, 0035); judged on its graded record",
    "shown": "picks shown on the card, not staked; its walk-forward test lost",
    "paper": "tracked, not sent: issued and graded at $0 until its test in research 29 section 4 says otherwise (decisions 0025, 0044)",
}


def cap_text(n, per: str) -> str:
    """'at most 2 a game', or 'no cap a game' for 0: 0 turns a cap off (decision 0041, `playbook.py`); STATUS used to say 'at most 0'."""
    return f"at most {n} {per}" if n else f"no cap {per}"


def _get(cfg: dict, dotted: str):
    cur = cfg
    for part in dotted.split("."):
        cur = (cur or {}).get(part) if isinstance(cur, dict) else None
    return cur


def lanes(cfg: dict) -> dict:
    return cfg.get("lanes") or {}


def model_on(cfg: dict, m: dict) -> bool:
    """A model is on only if it has a switch and the switch is on. Failed models have no switch: they are off."""
    if m.get("status") == "failed":
        return False
    return bool(_get(cfg, m["switch"])) if m.get("switch") else False


def inputs_on(lane: dict) -> list[str]:
    return [k for k, v in (lane.get("inputs") or {}).items() if v.get("enabled")]


def can_produce(cfg: dict, lane: dict) -> str:
    """What can produce a pick in this lane today, from its switches and test results."""
    pc = cfg.get("picks") or {}
    if lane["kind"] == "teaser":
        from engine.picks import teasers
        st = teasers.settings(cfg)
        if not st["enabled"]:
            return "Nothing (switched off)."
        if st.get("real_money") and teasers.underdog_only(st):
            dog = st["underdog"]
            return (f"A 2-team {st['points']:g}-point teaser (A pick, real money) whenever two underdog legs ({dog[0]:+g} to {dog[1]:+g}) are open; "
                    f"favorite legs are tracked, not sent (decision 0048). Review line at {st['underdog_review_legs']} graded underdog legs since "
                    f"{st['underdog_since']} below {teasers.breakeven(st['price']):.1%}; judged at {st['kill_after_legs']} graded legs (decisions 0014, 0019, 0048).")
        if st.get("real_money"):
            return (f"A 2-team {st['points']:g}-point teaser (A pick, real money) whenever two qualifying legs are open; judged at "
                    f"{st['kill_after_legs']} graded legs against {teasers.breakeven(st['price']):.1%} (decisions 0014, 0019).")
        return (f"Nothing staked. Paper teasers only, until {st['kill_after_legs']} legs are graded and at least "
                f"{teasers.breakeven(st['price']):.1%} win (decision 0014).")
    if lane["kind"] == "props":
        from engine.picks import playbook
        st = playbook.settings(cfg, lane["sport"])
        if st.get("enabled") and st.get("props") and not st.get("props_issue", True):
            return ("No picks: props are priced and logged every read for the move test, not issued (decision 0068). The props model's "
                    "paper suggestions and the scorecard's props line carry on.")
        if st.get("enabled") and st.get("props"):
            money = "B, half a unit, real money" if st.get("props_stake", True) else "B, PAPER at $0, not staked (decision 0025)"
            return (f"Playbook prop picks ({money}): the props model fed by the game script and blended with Pinnacle at weight "
                    f"{st['weights']['prop']}; {cap_text(st['props_per_game'], 'a game')} and {cap_text(st['props_per_period'], 'a ' + st['period'])} "
                    "(decisions 0021, 0022, 0041).")
        need = ((cfg.get("models") or {}).get("props") or {}).get("min_graded", 300)
        return f"Nothing. Testing only until {need} props are graded and the test is passed."
    parts = []
    # decision 0027: the old research-agent path no longer sends picks; its news decisions are a $0 record on the card.
    # decision 0029: sourced news in adjustments.yaml moves the playbook number by the part Pinnacle has not priced.
    from engine.picks import playbook as _pb
    _st = _pb.settings(cfg, lane["sport"])
    if _st.get("news_picks") and (_st.get("full_game") != "stake" or _st.get("paper_markets")):
        where = "" if _st.get("full_game") != "stake" else " in " + ", ".join(m.replace("_", " ") + "s" for m in _st["paper_markets"])
        parts.append(f"news picks{where} (B, half a unit; real money): sourced news Pinnacle has not priced is what clears the bar (decision 0044)")
    if _st.get("full_game") == "stake" and _st.get("paper_markets"):
        parts.append(", ".join(m.replace("_", " ") + "s" for m in _st["paper_markets"]) + " tracked, not sent ($0, graded; decision 0044)")
    for name, m in (lane.get("models") or {}).items():
        if model_on(cfg, m) and m["status"] in ("passed", "passed_weak"):
            parts.append(f"{name.replace('_', ' ')} (an input to the playbook number; its own Conditionals are a $0 record, decision 0027)")
        elif model_on(cfg, m) and m["status"] == "overridden":
            parts.append(f"{name.replace('_', ' ')} (B picks, half a unit; real money)")
        elif model_on(cfg, m) and m["status"] == "paper":
            parts.append(f"{name.replace('_', ' ')} (B picks on paper at $0, graded; not staked, decision 0025)")
        elif m.get("status") == "shown" and _get(cfg, m.get("switch", "")) :
            parts.append(f"{name.replace('_', ' ')} (shown on the card, not staked)")
    if not parts:
        return "Nothing."
    return "; ".join(parts) + ". A, 1 unit; B, half a unit. A price gap alone cannot."


def record(con, cfg: dict, lane: dict) -> dict:
    """Graded record and the date of the last pick, from the database."""
    out = {"graded": 0, "line": "", "last_pick": None}
    sport = lane["sport"]
    if lane["kind"] == "teaser":
        from engine.picks import teasers
        try:
            rec = teasers.record(con, cfg)
            last = con.execute("SELECT max(first_seen_utc) FROM teaser_legs").fetchone()[0]
        except Exception as e:
            return {**out, "line": f"Teaser record unavailable: {type(e).__name__}"}
        out.update(graded=rec["graded"], last_pick=last, line=teasers.record_text(rec, cfg))
        return out
    if lane["kind"] == "props":
        from engine.models import props
        pc = (cfg.get("models") or {}).get("props") or {}
        try:
            from engine import version
            pv = version.props_version(cfg)
            sc = props.scorecard(con, pc.get("edge", 0.05), sport=sport, version=pv)
            n = sc.get("graded", 0)
            paper = props.paper_text(props.paper_record(con, sport))
        except Exception as e:
            return {**out, "line": f"Props record unavailable: {type(e).__name__}"}
        need = pc.get("min_graded", 300)
        from engine.picks import playbook
        out.update(graded=n, line=f"{playbook.lane_record(con, sport, props=True)} Props model test: {n} of {need} graded for the current model "
                                  f"version. {paper}")
        try:
            out["last_pick"] = con.execute("SELECT max(first_seen_utc) FROM playbook_picks WHERE sport=? AND market='prop'", [sport]).fetchone()[0]
        except Exception:
            pass
        return out
    try:
        w, l, p, units, clv = con.execute(
            "SELECT count(*) FILTER (result='W'), count(*) FILTER (result='L'), count(*) FILTER (result='P'), "
            "coalesce(sum(profit_units),0), avg(clv_points) FROM engine_pick_grades "
            "WHERE sport=? AND status IN ('Bet','Conditional')", [sport]).fetchone()
        passes = con.execute("SELECT count(*) FROM engine_pick_grades WHERE sport=? AND status='Pass'", [sport]).fetchone()[0]
        last = con.execute(
            "SELECT max(e.ts_utc) FROM engine_pick_events e JOIN (SELECT DISTINCT event_id, sport FROM line_snapshots) s "
            "ON split_part(e.pick_key,'|',1)=s.event_id WHERE s.sport=? AND e.status<>'Pass'", [sport]).fetchone()[0]
    except Exception:
        return {**out, "line": "Record unavailable (database not readable right now)."}
    n = w + l + p
    clv_txt = "closing-line value n/a" if clv is None else f"average {clv:+.2f} points vs Pinnacle close"
    from engine.picks import playbook
    try:
        pb_last = con.execute("SELECT max(first_seen_utc) FROM playbook_candidates WHERE sport=? AND market <> 'prop'", [sport]).fetchone()[0]
    except Exception:
        pb_last = None
    out.update(graded=n, last_pick=max([x for x in (last, pb_last) if x is not None], default=None))
    old = (f"{w}-{l}-{p} on {n} graded, {units:+.2f} units, {clv_txt}" if n else "none graded")
    out["line"] = f"{playbook.lane_record(con, sport, props=False)} Old news path ($0 record since decision 0027): {old}."
    return out


def rows(cfg: dict, con) -> list[dict]:
    out = []
    for key, lane in lanes(cfg).items():
        models = [{"name": n, "on": model_on(cfg, m), "status": m["status"],
                   # elite plan item 2: a model's latest check is printed beside its old test result, so STATUS cannot lag a newer check
                   "words": STATUS_WORDS[m["status"]] + (f"; latest check: {m['latest_check']}" if m.get("latest_check") else ""),
                   "note": m.get("note", ""), "doc": m.get("doc", "")} for n, m in (lane.get("models") or {}).items()]
        rec = record(con, cfg, lane) if con is not None else {"line": "n/a", "last_pick": None, "graded": 0}
        out.append({"key": key, "title": lane["title"], "short": lane["short"], "sport": lane["sport"], "kind": lane["kind"],
                    "inputs_on": [(k, v["text"]) for k, v in (lane.get("inputs") or {}).items() if v.get("enabled")],
                    "inputs_off": [(k, v["text"]) for k, v in (lane.get("inputs") or {}).items() if not v.get("enabled")],
                    "models": models, "can_produce": can_produce(cfg, lane),
                    "not_evaluating": lane.get("not_evaluating", []), "record": rec})
    return out


def table_markdown(cfg: dict, con) -> str:
    """The charter's status table, generated. One row per lane."""
    head = ["| Lane | Inputs switched on | Models (test result) | What can produce a pick today | Record | Last pick |", "|---|---|---|---|---|---|"]
    body = []
    for r in rows(cfg, con):
        ins = "; ".join(k.replace("_", " ") for k, _ in r["inputs_on"]) or "none"
        off = ("; off: " + ", ".join(k.replace("_", " ") for k, _ in r["inputs_off"])) if r["inputs_off"] else ""
        models = "<br>".join(f"{m['name'].replace('_', ' ')}: {'ON' if m['on'] else 'off'}, {m['words']}" for m in r["models"]) or "none"
        last = r["record"]["last_pick"]
        last_txt = "never" if last is None else last.replace(tzinfo=timezone.utc).astimezone(config.display_tz(cfg)).strftime("%a %b %-d")
        body.append(f"| {r['title']} | {ins}{off} | {models} | {r['can_produce']} | {r['record']['line']} | {last_txt} |")
    return "\n".join(head + body)


def table_text(cfg: dict, con) -> str:
    """Phone-sized version for Telegram: one short block per lane."""
    out = []
    for r in rows(cfg, con):
        on = [m for m in r["models"] if m["on"]]
        out.append(f"{r['short']}\n  looks at: {', '.join(k.replace('_', ' ') for k, _ in r['inputs_on'])}"
                   f"\n  models on: {', '.join(m['name'].replace('_', ' ') + ' (' + m['words'] + ')' for m in on) or 'none'}"
                   f"\n  can pick: {r['can_produce']}\n  record: {r['record']['line']}")
    return "\n\n".join(out)


def lane_state(cfg: dict, lane: dict) -> str:
    """staked / paper / shown / off for one lane, read from the switches that decide money (CHARTER, The lanes)."""
    if lane["kind"] == "teaser":
        from engine.picks import teasers
        st = teasers.settings(cfg)
        return "off" if not st["enabled"] else "staked" if st.get("real_money") else "paper"
    from engine.picks import playbook
    st = playbook.settings(cfg, lane["sport"])
    if not st.get("enabled"):
        return "off"
    if lane["kind"] == "props":
        if not st.get("props"):
            return "off"
        return "staked" if st.get("props_stake", True) else "paper"
    state = {"stake": "staked", "paper": "paper", "show": "shown"}.get(st.get("full_game"), "shown")
    if state == "staked" and st.get("paper_markets"):
        state += " (" + ", ".join(m.replace("_", " ") + "s" for m in st["paper_markets"]) + " paper" + \
            ("; news picks staked" if st.get("news_picks") else "") + ")"
    return state + (" (news picks staked)" if state in ("shown", "paper") and st.get("news_picks") else "")


def structure(cfg: dict) -> dict:
    """What decides a lane's behaviour, apart from records and wording: its money state, its inputs, each model's switch and test result.
    Wording changes in the table never count as a lane change (decision 0027 follow-up: the first lane message was mostly rewording)."""
    out = {"_v": 2}
    for key, lane in lanes(cfg).items():
        out[key] = {"title": lane["title"], "state": lane_state(cfg, lane),
                    "inputs_on": sorted(k for k, v in (lane.get("inputs") or {}).items() if v.get("enabled")),
                    "models": {n: [model_on(cfg, m), m["status"]] for n, m in (lane.get("models") or {}).items()}}
    return out


def structure_hash(cfg: dict) -> str:
    """Changes when a lane's money state, inputs, or a model's switch or test result changes. Records and wording are left out."""
    import json
    return hashlib.sha256(json.dumps(structure(cfg), sort_keys=True).encode()).hexdigest()[:16]


SHORT_STATUS = {"passed": "passed its test", "passed_weak": "passed, weaker lately", "testing": "being tested", "failed": "failed its test",
                "overridden": "staked by choice", "shown": "shown only", "paper": "tracked, not sent"}


def say_state(state: str) -> str:
    """A lane state in Kylor's words for Telegram (decision 0045; research 30): "sent" for staked, "tracked, not sent" for paper. The
    stored structure keeps the config words, so wording never counts as a lane change."""
    import re
    s = re.sub(r"\bpaper\b", "tracked, not sent", state)
    s = re.sub(r"\bstaked\b", "sent", s)
    return re.sub(r"\bshown\b", "shown only, not sent", s)


def diff_text(old: dict, new: dict) -> list[str]:
    """One short plain sentence per real change, named by lane title."""
    out = []
    for key in sorted(k for k in set(old) | set(new) if not k.startswith("_")):
        a, b = old.get(key), new.get(key)
        if a is None or b is None:
            out.append(f"{(b or a)['title']}: lane {'added' if a is None else 'removed'}.")
            continue
        t = b["title"]
        if a["state"] != b["state"]:
            why = ""
            if "paper" in b["state"]:
                why = " Tracked picks are still made and graded at $0 and named in the 9am recap."
            out.append(f"{t}: now {say_state(b['state']).upper()} (was {say_state(a['state'])}).{why}")
        for k in sorted(set(a["inputs_on"]) ^ set(b["inputs_on"])):
            out.append(f"{t}: input {k.replace('_', ' ')} switched {'on' if k in b['inputs_on'] else 'off'}.")
        for m in sorted(set(a["models"]) | set(b["models"])):
            x, y = a["models"].get(m), b["models"].get(m)
            if x == y:
                continue
            name = m.replace("_", " ")
            if x is None or y is None:
                out.append(f"{t}: model {name} {'added' if x is None else 'removed'}.")
            elif x[0] != y[0]:
                out.append(f"{t}: model {name} switched {'on' if y[0] else 'off'}.")
            if x and y and x[1] != y[1]:
                out.append(f"{t}: model {name} is now {SHORT_STATUS.get(y[1], y[1])} (was {SHORT_STATUS.get(x[1], x[1])}).")
    return out


SCHEMA = "CREATE TABLE IF NOT EXISTS status_snapshots (ts_utc TIMESTAMP, hash VARCHAR, structure VARCHAR)"


def check_changed(con, cfg: dict, now) -> str | None:
    """Compare the structure with the last one stored. Returns the message to send if it changed (and stores the new one).
    The first ever call stores a baseline and returns None."""
    import json
    con.execute(SCHEMA)
    h, st = structure_hash(cfg), structure(cfg)
    last = con.execute("SELECT hash, structure FROM status_snapshots ORDER BY ts_utc DESC LIMIT 1").fetchone()
    if last is not None and last[0] == h:
        return None
    con.execute("INSERT INTO status_snapshots VALUES (?,?,?)", [now.replace(tzinfo=None), h, json.dumps(st, sort_keys=True)])
    if last is None:
        return None
    old = json.loads(last[1])
    if old.get("_v") != st["_v"]:
        return None          # the stored snapshot is in an older format: store a new baseline quietly
    changes = diff_text(old, st)
    if not changes:
        return None
    return "LANE CHANGED (not a bet)\n" + "\n".join(f"- {c}" for c in changes) + \
        "\nWhy and how each lane comes back: the newest note in docs/decisions/. Table: docs/lanes/STATUS.md and the board."


def lane_for(cfg: dict, sport: str, kind: str = "game") -> dict | None:
    for lane in lanes(cfg).values():
        if lane["sport"] == sport and lane["kind"] == kind:
            return lane
    return None


def card_block(cfg: dict, con, sport: str) -> list[str]:
    """The lane header printed at the top of a card: what this lane looks at and does not, and its record. Generated."""
    lane = lane_for(cfg, sport)
    if lane is None:
        return []
    r = next(x for x in rows(cfg, con) if x["title"] == lane["title"])
    on = [m for m in r["models"] if m["on"]]
    out = [f"**Lane: {r['title']}.**",
           f"- Looking at: {' '.join(t for _, t in r['inputs_on'])}",
           f"- Own models switched on: {', '.join(m['name'].replace('_', ' ') + ' (' + m['words'] + ')' for m in on) or 'none'}",
           f"- Not looking at: {', '.join(r['not_evaluating'])}.",
           f"- Can produce a pick: {r['can_produce']}",
           f"- Record: {r['record']['line']}", ""]
    return out


def props_footer(cfg: dict, con, sport: str) -> str:
    """One line on the props lane for this sport, added to the game lane's messages."""
    lane = lane_for(cfg, sport, "props")
    if lane is None:
        return ""
    return f"{lane['short']} lane: {record(con, cfg, lane)['line']}"


def thread_key(cfg: dict, sport: str, kind: str = "game") -> str | None:
    for k, lane in lanes(cfg).items():
        if lane["sport"] == sport and lane["kind"] == kind:
            return k
    return None


def tag(cfg: dict, sport: str, kind: str = "game") -> str:
    lane = lane_for(cfg, sport, kind)
    return lane["short"] if lane else sport


def table_html(cfg: dict, con) -> str:
    """The same table as a section of board.html."""
    import html
    e = html.escape
    trs = []
    for r in rows(cfg, con):
        last = r["record"]["last_pick"]
        last_txt = "never" if last is None else last.replace(tzinfo=timezone.utc).astimezone(config.display_tz(cfg)).strftime("%a %b %-d")
        models = "<br>".join(f"{e(m['name'].replace('_', ' '))}: <b>{'ON' if m['on'] else 'off'}</b>, {e(m['words'])}" for m in r["models"]) or "none"
        ins = "; ".join(e(k.replace("_", " ")) for k, _ in r["inputs_on"]) or "none"
        off = f"<br><span class=sub>off: {e(', '.join(k.replace('_', ' ') for k, _ in r['inputs_off']))}</span>" if r["inputs_off"] else ""
        trs.append(f"<tr><td class=g><b>{e(r['title'])}</b></td><td class=g>{ins}{off}</td><td class=g>{models}</td>"
                   f"<td class=g>{e(r['can_produce'])}</td><td class=g>{e(r['record']['line'])}<br><span class=sub>last pick: {last_txt}</span></td></tr>")
    return ("<div class=wrap><table><tr><th>Lane</th><th>Looks at</th><th>Models</th><th>Can produce a pick</th><th>Record</th></tr>"
            + "".join(trs) + "</table></div><p class=sub>Generated from config.yaml and the database, never typed by hand.</p>")


def write_status_file(cfg: dict, con) -> "Path":
    """docs/lanes/STATUS.md, regenerated; committed with any change to what a lane does."""
    from datetime import datetime
    path = config.ROOT / "docs" / "lanes" / "STATUS.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(config.display_tz(cfg)).strftime("%a %b %-d %Y, %-I:%M %p")
    path.write_text("# Lane status (generated by `engine status`; do not edit by hand)\n\n"
                    f"Generated {stamp} Mountain from `config.yaml` (`lanes:` and the switches it points to) and the database.\n\n"
                    + table_markdown(cfg, con) + "\n\n" + parity_markdown(cfg) + "\n\n## What each lane will not do\n\n"
                    + "\n".join(f"- **{r['title']}**: " + "; ".join(r["not_evaluating"]) for r in rows(cfg, con)) + "\n")
    return path


PARITY_STATUSES = ("live", "testing", "failed", "not_buildable", "not_applicable", "planned")
SPORTS = ("NFL", "College", "NBA")


def parity_rows(cfg: dict) -> list[tuple[str, dict[str, str]]]:
    """(component, {sport: cell text}) for the sport parity table. Money state, props, news picks and teasers come from switches."""
    from engine.picks import playbook, teasers
    out = []
    full, props, news = {}, {}, {}
    for sp in SPORTS:
        st = playbook.settings(cfg, sp)
        gl, pl = lane_for(cfg, sp, "game"), lane_for(cfg, sp, "props")
        full[sp] = lane_state(cfg, gl) if gl else "no lane"
        props[sp] = ("not issued: priced and logged (decision 0068)" if pl and st.get("props") and not st.get("props_issue", True)
                     else lane_state(cfg, pl) if pl else "no lane (see Props model)")
        news[sp] = ("staked lane: news moves staked picks" + ("; news picks staked in the tracked markets" if st.get("paper_markets") and st.get("news_picks") else "")
                    if st.get("full_game") == "stake" else
                    "on: news picks staked" if st.get("news_picks") else "OFF: news moves tracked picks only")
    out.append(("Full-game picks (money)", full))
    out.append(("Props picks (money)", props))
    out.append(("News into our number (decision 0029)", news))
    tz = teasers.settings(cfg)
    names = {"game_script": "Game script", "player_value": "Player value measured", "news_source": "News source",
             "weather": "Weather model", "props_model": "Props model", "teasers": "Teasers", "agent_guide": "Research-agent guide",
             "news_desk": "News desk (context, base rates, timing)", "other_books": "Other books' lines"}
    for comp, cells in (cfg.get("parity") or {}).items():
        row = {}
        for sp in SPORTS:
            c = (cells or {}).get(sp) or {}
            txt = f"{c.get('status', 'MISSING')}: {c.get('note', '')}".strip()
            if comp == "news_source" and read_schedule(cfg, sp):
                txt = txt.rstrip(".") + "; " + read_schedule(cfg, sp)
            if comp == "teasers" and sp == "NFL":
                txt = ("staked" if tz.get("real_money") else "paper") + f", judged at {tz['kill_after_legs']} legs. " + c.get("note", "")
            row[sp] = txt
        out.append((names.get(comp, comp), row))
    return out


def _clock(hhmm: str) -> str:
    h, m = (int(x) for x in str(hhmm).split(":"))
    return f"{h % 12 or 12}{f':{m:02d}' if m else ''}{'am' if h < 12 else 'pm'}"


def read_schedule(cfg: dict, sport: str) -> str:
    """When this sport's news and lines are read before games, built from config (nba_watch, read_pregame_hours, burst), so the parity
    table cannot go stale when a time changes (handoff 2026-11-24, gap 1)."""
    parts = []
    nw = cfg.get("nba_watch") or {}
    if sport == "NBA" and nw.get("enabled") and nw.get("run_times"):
        t = [_clock(x) for x in nw["run_times"]]
        parts.append("watcher at " + (", ".join(t[:-1]) + " and " + t[-1] if len(t) > 1 else t[0]))
    h = (cfg.get("read_pregame_hours") or {}).get(sport)
    if h:
        parts.append(f"full reads every 30 minutes in the {h:g} hours before any tip" if sport == "NBA" else
                     f"full reads every 30 minutes in the {h:g} hours before any start")
    cr = cfg.get("closing_read") or {}
    if cr.get("enabled") and sport in (cr.get("sports") or []):
        a, b = cr.get("minutes_before", [25, 8])
        parts.append(f"a closing read {b}-{a} minutes before each kickoff, any hour (decision 0039)")
    bs = ((cfg.get("burst") or {}).get("sports") or {}).get(sport) or {}
    if (cfg.get("burst") or {}).get("enabled") and bs.get("before_first_start"):
        b, a = bs["before_first_start"]
        parts.append(f"10-minute fast reads from {b / 60:g} hours before the day's first start only (cap {bs.get('max_reads_per_day', 40)} a day)")
    return "; ".join(parts)


def parity_problems(cfg: dict) -> list[str]:
    """Every sport must have every component with a known status and a note (engine check)."""
    out = []
    for comp, cells in (cfg.get("parity") or {}).items():
        for sp in SPORTS:
            c = (cells or {}).get(sp)
            if not c:
                out.append(f"parity: {sp} has no entry for {comp}")
            elif c.get("status") not in PARITY_STATUSES:
                out.append(f"parity: {sp} {comp} has status {c.get('status')!r}")
            elif not str(c.get("note") or "").strip():
                out.append(f"parity: {sp} {comp} has no note")
    if not cfg.get("parity"):
        out.append("parity: no parity section in config.yaml")
    return out


def parity_markdown(cfg: dict) -> str:
    head = ["## Sport parity (the same components for every sport)", "",
            "Each sport gets the same pieces. A gap is written down with its reason, never left blank (decision 0030).", "",
            "| Component | NFL | College | NBA |", "|---|---|---|---|"]
    return "\n".join(head + [f"| {comp} | " + " | ".join(cells[sp] for sp in SPORTS) + " |" for comp, cells in parity_rows(cfg)])
