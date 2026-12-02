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
SHARE, MIN_PRIOR = 0.6, 2         # established starter: 60%+ of the team's earlier starts this season, over 2+ games
# Chance the starter sits, by status (research 34: starters listed on the final report, 2018-2026). Questionable started 56%.
SITS = {"Out": 1.0, "Injured Reserve": 1.0, "Suspension": 1.0, "Doubtful": 0.91, "Questionable": 0.44}
MAX_AGE_DAYS = 8                  # news older than this before kickoff is not news for that game
# The edge in quarterback news is being first (research 34: the room is the move after the news, which Pinnacle makes within hours).
# Engine news older than this is treated as priced, whatever the line did since: lines move for other reasons too, and two-day-old
# news every outlet has carried is in the market (Tyler Shough, Dec 2: Saints +6.5 -> +7.5 on the report, back to +6.5 on other money).
FRESH_HOURS = 6


def points(q_starter: float, q_replacement: float, dropbacks: float) -> float:
    """What the market moves the spread when the starter sits, in the team's points (never below 0)."""
    return max(0.0, A + B * (q_starter - q_replacement) * dropbacks)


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


def _stamp() -> str:
    paths = [GAMES_CSV] + sorted(RAW.glob("pbp_*.parquet"))
    return "|".join(f"{p.name}:{int(p.stat().st_mtime)}" for p in paths if p.exists())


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
    return {"backup": bk["name"] if bk else "unknown backup", "backup_epa": round(qb, 3), "points": round(points(qs, qb, db), 1)}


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


# ---------- quarterback news, priced by the engine ----------

def _mt(ts: datetime) -> str:
    from zoneinfo import ZoneInfo
    return ts.replace(tzinfo=timezone.utc).astimezone(ZoneInfo("America/Denver")).strftime("%Y-%m-%d %H:%M MT")


RELIEF_DROPBACKS = 5     # another quarterback with this many dropbacks in the starter's last game = he left it (hurt or benched)


def _not_after_injury_game(v: dict, ts):
    """If the starter left his last game, the news broke then (the TV audience saw it), not when a report or post came later: the news time
    is moved back to about the end of that game (kickoff + 3.5 hours). Pinnacle then has no line from before it, so nothing is counted."""
    lg = v.get("last_game") or {}
    if lg.get("relief_dropbacks", 0) < RELIEF_DROPBACKS:
        return ts
    from zoneinfo import ZoneInfo
    try:
        end = (datetime.fromisoformat(f"{lg['day']} {lg['time']}").replace(tzinfo=ZoneInfo("America/New_York")) + timedelta(hours=3.5))
    except (KeyError, ValueError):
        return ts
    end = end.astimezone(timezone.utc).replace(tzinfo=None)
    return end if ts is None or end < ts else ts


def starter_status(con, tab: dict, now: datetime) -> dict[str, dict]:
    """team abbreviation -> {player, status, sits, news_utc, source, why} for each team whose CURRENT starter (the table's) has a status that
    matters. ESPN's status and when it changed to that (injury_changes); a reporter post newer than that overrides it ("not playing" = sits,
    "playing" = plays). A status first stored before the change log began has no time, so it cannot be shown unpriced and counts for nothing."""
    from engine.models.props import TEAM_NAMES, norm_name
    abbr = {v: k for k, v in TEAM_NAMES.items()}           # nflverse abbreviation -> Wagerhouse name
    by_name = {norm_name(v["starter"]): t for t, v in tab.items()}
    have = {r[0] for r in con.execute("SELECT table_name FROM information_schema.tables").fetchall()}
    out: dict[str, dict] = {}
    if "injury_status" in have:
        for pid, name, status in con.execute("SELECT player_id, name, status FROM injury_status WHERE pos = 'QB'").fetchall():
            t = by_name.get(norm_name(name))
            if not t or status not in SITS:
                continue
            ts = None
            if "injury_changes" in have:
                # when he FIRST went onto the report in this spell (not-listed or healthy -> any status that matters): an upgrade from
                # Questionable to Out is not new news, the market moved on the first report (Tyler Shough, Dec 2)
                ph = ",".join("?" * len(SITS))
                row = con.execute(f"SELECT max(ts_utc) FROM injury_changes WHERE player_id = ? AND new_status IN ({ph}) "
                                  f"AND (old_status IS NULL OR old_status NOT IN ({ph}))", [pid, *SITS, *SITS]).fetchone()
                ts = row[0] if row else None
            out[t] = {"player": name, "status": status, "sits": SITS[status], "news_utc": ts, "source": "https://www.espn.com/nfl/injuries",
                      "why": f"ESPN lists {name} {status}"}
    if "player_news" in have:
        since = (now - timedelta(days=MAX_AGE_DAYS)).replace(tzinfo=None)
        posts = defaultdict(list)
        for name, sig, src_ts, posted, url, src, head in con.execute(
                "SELECT player, signal, source_utc, posted_utc, coalesce(source_url, url), source, headline FROM player_news "
                "WHERE sport = 'NFL' AND position = 'Quarterback' AND signal IN ('playing', 'not playing', 'uncertain') AND posted_utc >= ? "
                "ORDER BY coalesce(source_utc, posted_utc)", [since]).fetchall():
            t = by_name.get(norm_name(name))
            if t:
                posts[t].append((src_ts or posted, sig, name, url, src, head))
        for t, ps in posts.items():
            last_play = max((p[0] for p in ps if p[1] == "playing"), default=None)
            spell = [p for p in ps if p[1] != "playing" and (last_play is None or p[0] > last_play)]
            decisive = [p for p in ps if p[1] in ("playing", "not playing")]
            cur = out.get(t)
            latest = decisive[-1] if decisive else None
            if latest and (cur is None or cur["news_utc"] is None or latest[0] > cur["news_utc"]):
                ts, sig, name, url, src, head = latest
                out[t] = {"player": name, "status": f"reported {sig}", "sits": 1.0 if sig == "not playing" else 0.0, "news_utc": ts,
                          "source": url or "https://www.nbcsports.com/fantasy/football/player-news",
                          "why": f"{src or 'a reporter'}: \"{' '.join(str(head).split())}\""}
            # the news broke at the FIRST report of this spell (an "uncertain" post counts), not at the latest or most decisive one
            if spell and t in out and out[t]["sits"] and (out[t]["news_utc"] is None or spell[0][0] < out[t]["news_utc"]):
                out[t]["news_utc"] = spell[0][0]
                out[t]["why"] += f" (first reported {_mt(spell[0][0])} by {spell[0][4] or 'a reporter'})"
        for t in out:
            out[t]["news_utc"] = _not_after_injury_game(tab[t], out[t]["news_utc"])
    for t in out:
        out[t]["team_name"] = abbr.get(t)
    return out


def auto_entries(con, matchups: list[tuple[str, str, datetime]], now: datetime, typed: list[dict] | None = None) -> tuple[list[dict], list[str]]:
    """adjustments-style spread entries for quarterback news on each upcoming game's teams, sized by the engine (decision 0050).
    matchups: (home, away, kickoff UTC) as Wagerhouse names them. A typed `adjustments.yaml` spread entry for the same game and team wins
    (no double count). Returns (entries, notes)."""
    from engine.models.props import TEAM_NAMES
    from engine.odds import espn
    try:
        tab = table()
    except Exception as e:
        return [], [f"quarterback values unavailable ({type(e).__name__}: {e}); quarterback news not priced by the engine"]
    try:
        status = starter_status(con, tab, now)
    except Exception as e:      # no database or no news tables: no engine entries, said in the notes
        return [], [f"quarterback news not read ({type(e).__name__}); quarterback news not priced by the engine"]
    unav = unavailable(con)
    taken = {(espn.norm(str(a.get("game"))), espn.norm(str(a.get("team")))) for a in (typed or []) if a.get("market") == "spread"}
    out, notes = [], []
    for home, away, kick in matchups:
        game = f"{away} at {home}"
        for team in (home, away):
            ab = TEAM_NAMES.get(team)
            s = status.get(ab)
            if not s or not s["sits"]:
                continue
            if (espn.norm(game), espn.norm(team)) in taken:
                notes.append(f"{team}: {s['why']}; the typed adjustments.yaml entry is used instead of the engine's")
                continue
            ts = s["news_utc"]
            if ts is not None and (kick.replace(tzinfo=None) - ts) > timedelta(days=MAX_AGE_DAYS):
                continue
            fresh = ts is not None and (now.replace(tzinfo=None) - ts) <= timedelta(hours=FRESH_HOURS)
            v = {**tab[ab], **_with_backup(tab[ab]["starter_epa"], tab[ab]["dropbacks"], tab[ab].get("others") or [], unav)}
            pts = round(v["points"] * s["sits"], 1)
            if pts <= 0:
                continue
            chance = "" if s["sits"] >= 1 else f" x {s['sits']:.0%} chance he sits"
            out.append({"game": game, "team": team, "market": "spread", "points": -pts, "auto": True,
                        "reason": (f"Engine quarterback value (decision 0050): {s['why']}. {v['starter']} is worth {v['points']:g} points over "
                                   f"{v['backup']} (EPA a dropback {v['starter_epa']:+.3f} against {v['backup_epa']:+.3f}, research 34){chance}."),
                        "source": s["source"], "added": _mt(now.replace(tzinfo=None)),
                        "news_at": _mt(ts) if fresh else None, "fresh": fresh,
                        "first_news": _mt(ts) if ts is not None else "unknown"})
    return out, notes
