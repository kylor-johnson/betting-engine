"""What each NFL quarterback is worth to the spread (research 34, decision 0050).

The market moves a spread 1.9 + 0.445 x (starter's EPA per dropback - his replacement's) x the team's dropbacks a game when an established
starter does not start. Fitted on 2016-2022 closing spreads, judged on 2023-2026 (off by 2.47 points against 2.74 for one flat size).
EPA per dropback is this season and last season so far, shrunk toward a backup level (250 dropbacks at -0.10), from earlier games only.

Three uses:
  * `game_values`: the points for every past starter-out team-game, the script model's `qb_pts` input (replaces the yes/no flag);
  * `table`: this season's starter and backup per team and what the starter is worth (`engine qb-value`; the agent's size for an entry);
  * `auto_entries`: quarterback news priced by the engine itself. ESPN's status or a reporter's post on a team's current starter becomes a
    spread entry of value x the chance he sits; it goes through the same unpriced-part rule as a typed `adjustments.yaml` entry (decision
    0029), so only what Pinnacle has not moved for since the news counts.
"""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from statistics import mean

from engine import config

RAW = config.DATA / "raw" / "nflverse"
GAMES_CSV = config.DATA / "raw" / "nflverse_games.csv"
CACHE = config.DATA / "models" / "nfl_qb_value.json"
A, B = 1.9, 0.445                 # research 34, fitted 2016-2022
K, PRIOR = 250.0, -0.10           # shrink toward a backup level (declared before looking, not searched)
FLAT = 3.2                        # 2016-2022 average, for a backup start the per-quarterback rule cannot size
TOTAL_A, TOTAL_B = 1.35, 0.329    # research 34b: the closing total drops 2.4 points on average when a starter sits, more for a bigger gap
SHARE, MIN_PRIOR = 0.6, 2         # established starter: 60%+ of the team's earlier starts this season, over 2+ games
# Chance the starter sits, by status (research 34: starters listed on the final report, 2018-2026). Questionable started 56%.
SITS = {"Out": 1.0, "Injured Reserve": 1.0, "Suspension": 1.0, "Doubtful": 0.91, "Questionable": 0.44}
MAX_AGE_DAYS = 8                  # news older than this before kickoff is not news for that game
# The edge in quarterback news is being first (research 34: the room is the move after the news, which Pinnacle makes within hours).
# Engine news older than this is treated as priced, whatever the line did since: lines move for other reasons too, and two-day-old
# news every outlet has carried is in the market (Tyler Shough, Dec 2: Saints +6.5 -> +7.5 on the report, back to +6.5 on other money).
FRESH_HOURS = 6
MODEL_FLOOR = 2.5                 # a starter entry this size or larger turns the script model's backup flag on (playbook.qb_out)


def points(q_starter: float, q_replacement: float, dropbacks: float) -> float:
    """What the market moves the spread when the starter sits, in the team's points (never below 0)."""
    return max(0.0, A + B * (q_starter - q_replacement) * dropbacks)


def total_points(q_starter: float, q_replacement: float, dropbacks: float) -> float:
    """What the market takes off the game total when the starter sits (research 34b; never below 0)."""
    return max(0.0, TOTAL_A + TOTAL_B * (q_starter - q_replacement) * dropbacks)


def _dropbacks(first: int, last: int) -> list[tuple]:
    import duckdb
    files = [f"'{RAW}/pbp_{y}.parquet'" for y in range(first, last + 1) if (RAW / f"pbp_{y}.parquet").exists()]
    if not files:
        return []
    return duckdb.connect().sql(f"""SELECT game_id, posteam, coalesce(passer_player_id, rusher_player_id), count(*)::DOUBLE, sum(epa)
                                     FROM read_parquet([{','.join(files)}], union_by_name=true)
                                     WHERE qb_dropback = 1 AND epa IS NOT NULL AND posteam IS NOT NULL GROUP BY ALL""").fetchall()


def _walk(first: int = 2015, last: int = 2026):
    """Walk every game in order with quality from earlier games only. Yields (row, {side: info}) and keeps the running state."""
    by_game = defaultdict(list)
    for g, t, q, n, e in _dropbacks(first, last):
        if q:
            by_game[g].append((t, q, n, e))
    games = [r for r in csv.DictReader(open(GAMES_CSV)) if first <= int(r["season"]) <= last]
    games.sort(key=lambda r: (r["gameday"], r["gametime"] or "", r["game_id"]))
    st = {"qs": defaultdict(lambda: [0.0, 0.0]), "starts": defaultdict(lambda: defaultdict(int)), "tdb": defaultdict(list),
          "last": {}, "names": {}, "team_qbs": defaultdict(lambda: defaultdict(float)), "last_game": {}}

    def quality(q, s):
        n = st["qs"][(q, s)][0] + st["qs"][(q, s - 1)][0]
        e = st["qs"][(q, s)][1] + st["qs"][(q, s - 1)][1]
        return (e + K * PRIOR) / (n + K)

    st["quality"] = quality
    out = []
    for r in games:
        s = int(r["season"])
        played = r["result"] not in ("", None)
        info = {}
        for side in ("home", "away"):
            team, q = r[f"{side}_team"], r[f"{side}_qb_id"]
            st["names"][q] = r[f"{side}_qb_name"]
            starts = st["starts"][(s, team)]
            est = max(starts, key=starts.get) if starts else None
            clear = est is not None and sum(starts.values()) >= MIN_PRIOR and starts[est] >= SHARE * sum(starts.values())
            out_ = bool(played and clear and q and q != est)
            tdb = st["tdb"][(s, team)] or st["tdb"][(s - 1, team)]
            db = mean(tdb[-8:]) if tdb else 37.0
            info[side] = {"team": team, "out": out_, "pts": points(quality(est, s), quality(q, s), db) if out_ else 0.0}
        out.append((r, info))
        if not played:
            continue
        for side in ("home", "away"):
            st["starts"][(s, r[f"{side}_team"])][r[f"{side}_qb_id"]] += 1
            st["last"][(s, r[f"{side}_team"])] = r[f"{side}_qb_id"]
        for side in ("home", "away"):
            team, starter = r[f"{side}_team"], r[f"{side}_qb_id"]
            relief = sum(n for t, q, n, e in by_game.get(r["game_id"], []) if t == team and q != starter)
            st["last_game"][(s, team)] = {"game_id": r["game_id"], "day": r["gameday"], "time": r["gametime"] or "13:00",
                                          "relief_dropbacks": int(relief)}
        tot = defaultdict(float)
        for t, q, n, e in by_game.get(r["game_id"], []):
            st["qs"][(q, s)][0] += n
            st["qs"][(q, s)][1] += e
            st["team_qbs"][(s, t)][q] += n
            tot[t] += n
        for t, n in tot.items():
            st["tdb"][(s, t)].append(n)
    return out, st


TABLE_VERSION = "2"     # bumped when the table gains a field (2: `established_out`, elite plan item 2), so the cache is rebuilt once


def _stamp() -> str:
    paths = [GAMES_CSV] + sorted(RAW.glob("pbp_*.parquet"))
    return f"v{TABLE_VERSION}|" + "|".join(f"{p.name}:{int(p.stat().st_mtime)}" for p in paths if p.exists())


def _cached() -> dict | None:
    try:
        d = json.loads(CACHE.read_text())
        return d if d.get("stamp") == _stamp() else None
    except Exception:
        return None


def build() -> dict:
    """Historical game values and this season's table, cached until the nflverse files change."""
    hit = _cached()
    if hit:
        return hit
    walked, st = _walk()
    gv = {f"{r['game_id']}|{i[side]['team']}": round(i[side]["pts"], 2) for r, i in walked for side in ("home", "away") if i[side]["out"]}
    season = max(int(r["season"]) for r, _ in walked if r["result"] not in ("", None))
    tab = {}
    for (s, team), starts in st["starts"].items():
        if s != season:
            continue
        cur = st["last"].get((s, team))
        if not cur:
            continue
        qb_ids = _qb_ids() | {q for (ss, _), d in st["starts"].items() if ss >= s - 1 for q in d}
        elsewhere = {q for (ss, tt), qq in st["team_qbs"].items() if ss == s and tt != team for q in qq}
        others = defaultdict(float)
        for (ss, tt) in ((s, team), (s - 1, team)):
            for q, n in st["team_qbs"][(ss, tt)].items():
                if q != cur and q in qb_ids and (ss == s or q not in elsewhere):      # last season's QB counts unless he played for another team this season
                    others[q] += n
        tdb = st["tdb"][(s, team)]
        db = mean(tdb[-8:]) if tdb else 37.0
        qs = st["quality"](cur, s)
        alts = sorted(({"name": st["names"].get(q) or _player_name(q) or q, "epa": round(st["quality"](q, s), 3), "dropbacks": int(n)}
                       for q, n in others.items()), key=lambda x: -x["dropbacks"])
        tab[team] = {"starter": st["names"].get(cur, cur), "starter_id": cur, "starter_epa": round(qs, 3), "dropbacks": round(db, 1),
                     "others": alts[:4], "last_game": st["last_game"].get((s, team)), **_with_backup(qs, db, alts, set())}
        usual = max(starts, key=starts.get)
        tot = sum(starts.values())
        if usual != cur and tot >= MIN_PRIOR and starts[usual] >= SHARE * tot:
            # the training rule for `qb_pts` (`_walk`): the established starter is not the one playing. Live, the script read this only
            # from fresh news, so a backup's second and later starts carried no flag (Dec 2 review proposal 2; elite plan item 2)
            qu = st["quality"](usual, s)
            tab[team]["established_out"] = {"name": st["names"].get(usual, usual), "starts": starts[usual], "of": tot,
                                            "points": round(points(qu, qs, db), 2)}
        if usual != cur and starts[usual] >= 3:     # the season's usual starter is not the current one: he may come back
            qu = st["quality"](usual, s)
            tab[team]["usual"] = {"name": st["names"].get(usual, usual), "epa": round(qu, 3), "starts": starts[usual],
                                  "points": round(points(qu, qs, db), 1), "total": round(total_points(qu, qs, db), 1)}
    out = {"stamp": _stamp(), "built_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "season": season,
           "rule": f"{A} + {B} x EPA-per-dropback gap x dropbacks a game (research 34)", "games": gv, "table": tab}
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(out, indent=1))
    return out


def _qb_ids() -> set[str]:
    """Player ids listed as quarterbacks in the weekly stats (so a running back's trick-play pass is not a backup)."""
    import duckdb
    files = [f"'{p}'" for p in sorted(RAW.glob("stats_player_week_*.parquet"))[-2:]]
    if not files:
        return set()
    return {r[0] for r in duckdb.connect().sql(f"SELECT DISTINCT player_id FROM read_parquet([{','.join(files)}], union_by_name=true) "
                                               "WHERE position = 'QB'").fetchall()}


def unavailable(con) -> set[str]:
    """Normalized names of quarterbacks ESPN lists with any status that matters: none of them is counted as the replacement."""
    from engine.models.props import norm_name
    try:
        return {norm_name(n) for n, s in con.execute("SELECT name, status FROM injury_status WHERE pos = 'QB'").fetchall() if s in SITS}
    except Exception:
        return set()


def _with_backup(qs: float, db: float, alts: list[dict], unavailable: set[str]) -> dict:
    """The replacement is the team's other quarterback with the most dropbacks who is not listed out; none known = the backup-level prior."""
    from engine.models.props import norm_name
    bk = next((a for a in alts if norm_name(a["name"]) not in unavailable), None)
    qb = bk["epa"] if bk else PRIOR
    return {"backup": bk["name"] if bk else "unknown backup", "backup_epa": round(qb, 3), "points": round(points(qs, qb, db), 1),
            "total": round(total_points(qs, qb, db), 1)}


_NAMES: dict | None = None


def _player_name(pid: str | None) -> str | None:
    """Full name for a player id from the weekly stats files (backups who never started have no name in the games file)."""
    global _NAMES
    if not pid:
        return None
    if _NAMES is None:
        import duckdb
        files = [f"'{p}'" for p in sorted(RAW.glob("stats_player_week_*.parquet"))]
        _NAMES = dict(duckdb.connect().sql(f"SELECT player_id, any_value(player_display_name) FROM read_parquet([{','.join(files)}], union_by_name=true) "
                                           "GROUP BY 1").fetchall()) if files else {}
        pbp = [f"'{p}'" for p in sorted(RAW.glob("pbp_*.parquet"))[-2:]]
        if pbp:
            for pid, n in duckdb.connect().sql(f"SELECT passer_player_id, any_value(passer_player_name) FROM read_parquet([{','.join(pbp)}], union_by_name=true) "
                                               "WHERE passer_player_id IS NOT NULL GROUP BY 1").fetchall():
                _NAMES.setdefault(pid, n)
    return _NAMES.get(pid)


def game_values() -> dict[tuple[str, str], float]:
    """(game_id, team) -> points the starter's absence is worth, for every past starter-out team-game (the script model's `qb_pts`)."""
    return {tuple(k.split("|")): v for k, v in build()["games"].items()}


def table() -> dict:
    return build()["table"]




# ---------- quarterback news, priced by the engine (decisions 0050, 0051) ----------
#
# Each quarterback who matters this week (a team's current starter, and its usual starter if he is out and may come back) gets a timeline:
# ESPN status changes, reporter posts (playing / not playing / uncertain) and practice reports, oldest first. After every event the chance he
# sits (starter) or plays (returning starter) is worked out again. The news in an event is the CHANGE in that chance, so a Wednesday
# "did not practice" on a Questionable starter adds only what it changes, and an upgrade from Questionable to Out adds only the rest.
# Only changes in the last FRESH_HOURS count as unpriced news; everything older is one "priced" entry, and the model counts him out.

PRACTICE = (("dnp", re.compile(r"did not practice|didn'?t practice|\bdnp\b|sat out (?:of )?practice|missed practice|absent from practice|"
                               r"not (?:seen )?at (?:\w+ )?practice|did not participate")),
            ("full", re.compile(r"full practice|practiced fully|full participa|fully participat|practiced in full|full go")),
            ("limited", re.compile(r"\blimited\b")))
# Decision 0056, re-measured on nflverse 2016-2025 final reports (scripts/direction/base_rates.py; established starter = 60%+ of offensive
# snaps over his last 3 games). Starter who played the last game, Questionable: played 91% after a full last practice (32), 57% limited (108),
# 43% did not practice (21). Returning from a missed game, Questionable: 53% full (15), 38% limited (56), 0% did not practice (2); off the
# report after a full practice 77% (98). Research 34b (2018-2026) had 89/55/40 and 50/31/70: same picture, fewer seasons.
STARTER_SITS = {"full": 0.09, "limited": 0.43, "dnp": 0.57, None: 0.44}
RETURN_PLAYS = {"full": 0.53, "limited": 0.38, "dnp": 0.0, None: 0.35}
RETURN_ACTIVE = 0.77
# A starting quarterback with a concussion played that week 37% of the time (81, 2016-2025); a regular at any position with a new
# concussion 36% (777). Used until the week's practice report says more.
CONCUSSION_SITS = 0.63
# What the words around a tag say (decision 0056). The tag alone is not news: Caleb Williams went to Questionable for an X-ray he said was
# "fine" (Nov 26) and the engine counted 2 points. A precaution with no practice report yet changes nothing until practice does.
MINOR = re.compile(r"\bfine\b|x-?rays? (?:came back|were|was) negative|negative x-?rays?|precaution|not concerned|isn'?t concerned|no concern|"
                   r"won'?t miss|not expected to miss|expected to play|good to go|no limitations|will practice|cleared")
CONCUSSION = re.compile(r"concussion")


def context(text: str) -> str | None:
    """'concussion', 'minor' or None (nothing that changes the chance on its own), from a blurb or a reporter's headline."""
    t = str(text or "").lower()
    if CONCUSSION.search(t) and not re.search(r"clear(?:ed|s)? (?:the )?(?:concussion )?protocol", t):
        return "concussion"
    if MINOR.search(t):
        return "minor"
    return None


SERIOUS = ("Out", "Injured Reserve", "Suspension")


def practice_level(headline: str) -> str | None:
    h = str(headline).lower()
    if "practic" not in h and "dnp" not in h:
        return None
    if "will practice" in h or "expected to practice" in h or "practice window" in h or "practice squad" in h:
        return None
    for level, rx in PRACTICE:
        if rx.search(h):
            return level
    return None


def sit_chance(status: str | None, level: str | None, reporter: str | None, ctx: str | None = None) -> float:
    """Chance a starter who played last week sits. `ctx` is what this week's blurbs and posts say (`context`)."""
    if reporter == "not playing":
        return 1.0
    if reporter == "playing":
        return 0.0
    if status in SERIOUS:
        return 1.0
    if status == "Doubtful":
        return SITS["Doubtful"]
    if ctx == "concussion":
        return CONCUSSION_SITS if level is None else STARTER_SITS[level]
    if status == "Questionable":
        if level is None and ctx == "minor":
            return 0.0              # a precaution with no practice yet: nothing measured says he is at risk
        return STARTER_SITS.get(level, STARTER_SITS[None])
    return 0.0


def play_chance(status: str | None, level: str | None, reporter: str | None, was_listed: bool) -> float:
    """Chance a usual starter who missed time plays this week."""
    if reporter == "playing":
        return 1.0
    if reporter == "not playing" or status in SERIOUS:
        return 0.0
    if status == "Doubtful":
        return 0.10
    if status == "Questionable":
        return RETURN_PLAYS.get(level, RETURN_PLAYS[None])
    return RETURN_ACTIVE if was_listed else 0.0


def _mt(ts: datetime) -> str:
    from zoneinfo import ZoneInfo
    return ts.replace(tzinfo=timezone.utc).astimezone(ZoneInfo("America/Denver")).strftime("%Y-%m-%d %H:%M MT")


RELIEF_DROPBACKS = 5     # another quarterback with this many dropbacks in the starter's last game = he left it (hurt or benched)


def _injury_game_end(v: dict):
    """If the starter left his last game, about when that game ended (kickoff + 3.5 hours, UTC, naive): the TV audience saw it then."""
    lg = v.get("last_game") or {}
    if lg.get("relief_dropbacks", 0) < RELIEF_DROPBACKS:
        return None
    from zoneinfo import ZoneInfo
    try:
        end = datetime.fromisoformat(f"{lg['day']} {lg['time']}").replace(tzinfo=ZoneInfo("America/New_York")) + timedelta(hours=3.5)
    except (KeyError, ValueError):
        return None
    return end.astimezone(timezone.utc).replace(tzinfo=None)


def _nflverse_practice() -> dict[str, str]:
    """Normalized QB name -> last practice level on this season's latest nflverse injury report (no time on it: baseline only)."""
    import duckdb
    from engine.models.props import norm_name
    files = sorted(RAW.glob("injuries_*.parquet"))
    if not files:
        return {}
    try:
        rows = duckdb.connect().sql(f"""SELECT full_name, practice_status FROM read_parquet('{files[-1]}')
                                        WHERE position = 'QB' AND week = (SELECT max(week) FROM read_parquet('{files[-1]}'))""").fetchall()
    except Exception:
        return {}
    m = {"Did Not Participate In Practice": "dnp", "Limited Participation in Practice": "limited", "Full Participation in Practice": "full"}
    return {norm_name(n): m[p] for n, p in rows if p in m}


def timeline(con, name: str, now: datetime, have: set[str], baseline_level: str | None = None) -> tuple[dict, list]:
    """(state at the window start, events) for one quarterback. Events: (ts naive UTC, kind, value, source, why), oldest first."""
    from engine.models.props import norm_name
    n = norm_name(name)
    since = (now - timedelta(days=MAX_AGE_DAYS)).replace(tzinfo=None)
    base = {"status": None, "level": baseline_level, "reporter": None, "listed": False, "ctx": None}
    ev = []
    if "injury_status" in have:
        cur = [s for nm, s in con.execute("SELECT name, status FROM injury_status WHERE pos = 'QB'").fetchall() if norm_name(nm) == n]
        changes = []
        if "injury_changes" in have:
            changes = [r for r in con.execute("SELECT ts_utc, name, old_status, new_status, comment FROM injury_changes WHERE pos = 'QB' "
                                              "ORDER BY ts_utc").fetchall() if norm_name(r[1]) == n]
        before = [c for c in changes if c[0] < since]
        inside = [c for c in changes if c[0] >= since]
        if before:
            base["status"] = before[-1][3]
        elif inside:
            base["status"] = inside[0][2]
        elif cur:
            base["status"] = cur[0]
        if not inside and cur:
            base["status"] = cur[0]           # no change this window: ESPN's current status is the truth
        for ts, _, old, new, comment in inside:
            ev.append((ts, "status", new, "https://www.espn.com/nfl/injuries", f"ESPN: {old or 'not listed'} to {new}"))
            ev += _said(ts, comment, "https://www.espn.com/nfl/injuries", f"ESPN: \"{' '.join(str(comment or '').split())}\"")
        if "injury_comments" in have:     # blurbs that changed while the tag did not (decision 0056)
            seen = {(c[0], str(c[4] or "")) for c in inside}
            for ts, nm, comment in con.execute("SELECT ts_utc, name, comment FROM injury_comments WHERE pos = 'QB' AND ts_utc >= ? "
                                               "ORDER BY ts_utc", [since]).fetchall():
                if norm_name(nm) == n and (ts, str(comment or "")) not in seen:
                    ev += _said(ts, comment, "https://www.espn.com/nfl/injuries", f"ESPN: \"{' '.join(str(comment or '').split())}\"")
    if "player_news" in have:
        rows = con.execute("SELECT coalesce(source_utc, posted_utc), signal, headline, coalesce(source_url, url), source, player FROM player_news "
                           "WHERE sport = 'NFL' AND posted_utc >= ? ORDER BY 1", [since]).fetchall()
        for ts, sig, head, url, src, player in rows:
            if norm_name(str(player)) != n:
                continue
            who = f"{src or 'a reporter'}: \"{' '.join(str(head).split())}\""
            lvl = practice_level(head)
            if lvl:
                ev.append((ts, "practice", lvl, url, who))
            elif sig in ("playing", "not playing", "uncertain"):
                from engine.picks.player_news import names_player
                if names_player(str(player), str(head)):      # a post filed under a teammate is not about him (elite plan item 4)
                    ev.append((ts, "reporter", sig, url, who))
            if context(head):
                ev.append((ts, "context", context(head), url, who))
    ev.sort(key=lambda e: e[0])
    return base, ev


def _said(ts, text, src, who) -> list:
    """Practice level and context in a blurb, as timeline events (the status itself is its own event)."""
    out = []
    lvl = practice_level(text)
    if lvl:
        out.append((ts, "practice", lvl, src, who))
    if context(text):
        out.append((ts, "context", context(text), src, who))
    return out


def _walk_chances(base: dict, ev: list, chance, week_start=None) -> list[tuple]:
    """[(ts, chance, source, why)] starting with (None, chance at the window start, ...). Practice levels and reporter calls belong to one
    game week: they reset when the team's last game ended (`week_start`); ESPN's status carries over."""
    st = dict(base)
    if st["status"] in SITS:
        st["listed"] = True
    out = [(None, chance(st), None, None)]
    reset = week_start is None
    for i, (ts, kind, val, src, why) in enumerate(ev):
        if not reset and ts > week_start:
            st["level"], st["reporter"], st["ctx"], reset = None, None, None, True
            out.append((week_start, chance(st), None, "a new game week (last week's practice and reports no longer apply)"))
        if kind == "status":
            st["status"], st["reporter"] = val, None
            if val in SITS:
                st["listed"] = True
        elif kind == "practice":
            st["level"] = val
        elif kind == "context":
            st["ctx"] = val
        elif val == "uncertain":
            st["reporter"] = None
            if st["status"] not in SITS:
                st["status"] = "Questionable"
                st["listed"] = True
        else:
            st["reporter"] = val
        if i + 1 < len(ev) and ev[i + 1][0] == ts:
            continue            # a tag and its blurb arrive together: one change, judged on both (decision 0056)
        out.append((ts, chance(st), src, why))
    if not reset:
        st["level"], st["reporter"], st["ctx"] = None, None, None
        out.append((week_start, chance(st), None, "a new game week (last week's practice and reports no longer apply)"))
    return out


def _game_end(v: dict):
    """When the team's last game ended (kickoff + 3.5 hours, UTC, naive)."""
    lg = v.get("last_game") or {}
    from zoneinfo import ZoneInfo
    try:
        end = datetime.fromisoformat(f"{lg['day']} {lg['time']}").replace(tzinfo=ZoneInfo("America/New_York")) + timedelta(hours=3.5)
    except (KeyError, ValueError):
        return None
    return end.astimezone(timezone.utc).replace(tzinfo=None)


def _date_back_to_injury_game(ch: list, injury_end) -> list:
    """The starter left his last game: every later rise in his chance to sit is the same injury, which the TV audience saw, so it is dated
    to the end of that game (and is priced by now). A fall (he is reported playing) keeps its own time: that is news."""
    if injury_end is None:
        return ch
    out = [ch[0]]
    for i in range(1, len(ch)):
        ts, c, src, why = ch[i]
        if ts is not None and ts > injury_end and c > ch[i - 1][1]:
            ts = injury_end
        out.append((ts, c, src, why))
    return out


def unavailable(con) -> set[str]:
    """Normalized names of quarterbacks ESPN lists with any status that matters: none of them is counted as the replacement."""
    from engine.models.props import norm_name
    try:
        return {norm_name(n) for n, s in con.execute("SELECT name, status FROM injury_status WHERE pos = 'QB'").fetchall() if s in SITS}
    except Exception:
        return set()


def news(con, tab: dict, now: datetime) -> dict[str, list[dict]]:
    """team abbreviation -> list of {role, player, chance, value, total, events: [(ts, chance, source, why)]} for its current starter and,
    if he missed time, its usual starter."""
    from engine.models.props import norm_name
    have = {r[0] for r in con.execute("SELECT table_name FROM information_schema.tables").fetchall()}
    unav = unavailable(con)
    prac = _nflverse_practice()
    out: dict[str, list[dict]] = {}
    for team, v in tab.items():
        b = _with_backup(v["starter_epa"], v["dropbacks"], v.get("others") or [], unav)
        wk = _game_end(v)
        base, ev = timeline(con, v["starter"], now, have, prac.get(norm_name(v["starter"])))
        ch = _walk_chances(base, ev, lambda s: sit_chance(s["status"], s["level"], s["reporter"], s.get("ctx")), wk)
        ch = _date_back_to_injury_game(ch, _injury_game_end(v))
        rows = [{"role": "starter", "player": v["starter"], "value": b["points"], "total": b["total"], "events": ch,
                 "what": f"{v['starter']} is worth {b['points']:g} points over {b['backup']} (EPA a dropback {v['starter_epa']:+.3f} "
                         f"against {b['backup_epa']:+.3f}, research 34)", "kind": "sits"}]
        u = v.get("usual")
        if u:
            base, ev = timeline(con, u["name"], now, have, prac.get(norm_name(u["name"])))
            ch = _walk_chances(base, ev, lambda s: play_chance(s["status"], s["level"], s["reporter"], s["listed"]), wk)
            if base["status"] in SITS or any(e[1] == "status" and e[2] in SITS for e in ev):    # injured, not benched
                # Decision 0056: while the usual starter may come back, the stand-in's own status is not priced: if the stand-in sits,
                # the likelier starter is the returning one, not the backup his value is measured against (Mac Jones and Purdy, Dec 2).
                rows = []
                rows.append({"role": "returning", "player": u["name"], "value": u["points"], "total": u["total"], "events": ch,
                             "what": f"{u['name']} is worth {u['points']:g} points over {v['starter']} (EPA a dropback {u['epa']:+.3f} "
                                     f"against {v['starter_epa']:+.3f}, research 34)", "kind": "plays"})
        out[team] = rows
    return out


def auto_entries(con, matchups: list[tuple[str, str, datetime]], now: datetime, typed: list[dict] | None = None) -> tuple[list[dict], list[str]]:
    """adjustments-style entries for quarterback news on each upcoming game's teams, sized by the engine (decisions 0050, 0051): a spread
    entry per team and a total entry per game for every change in a quarterback's chance to play. Changes older than FRESH_HOURS are one
    entry marked not fresh (priced). A typed `adjustments.yaml` spread entry for the same game and team, or total entry for the game, wins."""
    from engine.models.props import TEAM_NAMES
    from engine.odds import espn
    try:
        tab = table()
    except Exception as e:
        return [], [f"quarterback values unavailable ({type(e).__name__}: {e}); quarterback news not priced by the engine"]
    try:
        allnews = news(con, tab, now)
    except Exception as e:      # no database or no news tables: no engine entries, said in the notes
        return [], [f"quarterback news not read ({type(e).__name__}); quarterback news not priced by the engine"]
    typed = typed or []
    taken = {(espn.norm(str(a.get("game"))), espn.norm(str(a.get("team")))) for a in typed if a.get("market") == "spread"}
    taken_tot = {espn.norm(str(a.get("game"))) for a in typed if a.get("market") == "total"}
    nowx = now.replace(tzinfo=None)
    out, notes = [], []
    for home, away, kick in matchups:
        game = f"{away} at {home}"
        for team in (home, away):
            for q in allnews.get(TEAM_NAMES.get(team), []):
                ev = q["events"]
                sign = -1 if q["role"] == "starter" else 1
                stale = [e for e in ev if e[0] is None or nowx - e[0] > timedelta(hours=FRESH_HOURS)]
                fresh = [e for e in ev if e[0] is not None and nowx - e[0] <= timedelta(hours=FRESH_HOURS)]
                parts = []
                last = stale[-1][1] if stale else 0.0
                if last:
                    first = next((e[0] for e in ev[1:] if e[0] is not None and e[2] is not None), None)
                    told = [e for e in stale if e[2] is not None]          # the last real report, not a new-week marker
                    parts.append((last, False, first, told[-1][2] if told else None, told[-1][3] if told else "status before this week's log"))
                # Count once (decision 0056, review of Dec 2 section 0): a starter's stale chance under the model's backup floor was counted
                # by neither the model (qb_out needs MODEL_FLOOR points) nor the news (stale = priced). A later fall in that chance is then
                # a return to what was already counted, worth 0, not fresh news (Caleb Williams, Dec 2: +2 points for nothing).
                uncounted = q["role"] == "starter" and last and abs(q["value"] * last) < MODEL_FLOOR
                prev = last
                for ts, c, src, why in fresh:
                    d = c - prev
                    if uncounted and d < 0:
                        d = 0.0
                    if abs(d) > 0.005:
                        parts.append((d, True, ts, src, why))
                    prev = c
                for delta, is_fresh, ts, src, why in parts:
                    chance = f"{abs(delta):.0%} {'more' if delta > 0 else 'less'} chance he {q['kind'][:-1]}s" if is_fresh else \
                             f"{delta:.0%} chance he {q['kind'][:-1]}s"
                    reason = f"Engine quarterback value (decisions 0050, 0051): {why}. {q['what']}; {chance}."
                    common = {"game": game, "team": team, "auto": True, "role": q["role"], "fresh": is_fresh, "source": src or "https://www.espn.com/nfl/injuries",
                              "added": _mt(nowx), "news_at": _mt(ts) if is_fresh else None, "first_news": _mt(ts) if ts is not None else "before the log",
                              "reason": reason}
                    sp = round(sign * q["value"] * delta, 1)
                    if sp and (espn.norm(game), espn.norm(team)) not in taken:
                        out.append({**common, "market": "spread", "points": sp})
                    tot = round(sign * q["total"] * delta, 1)
                    if tot and espn.norm(game) not in taken_tot:
                        out.append({**common, "market": "total", "points": tot})
                if parts and (espn.norm(game), espn.norm(team)) in taken:
                    notes.append(f"{team}: quarterback news; the typed adjustments.yaml entry is used instead of the engine's")
    return out, notes
