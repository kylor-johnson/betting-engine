"""Direction POV: an established QB starter on the final report as Questionable (2023-2025, ESPN BET opener to close): how far did the
spread move against his team, split by whether he played? Also all starters listed Out/Doubtful who played the team's last game.
Usage: uv run python scripts/direction/qb_q_line_move.py <dir with 2016/2017 nflverse files>"""
import csv, sys
from statistics import mean
sys.path.insert(0, "src"); sys.path.insert(0, "scripts/direction")
import base_rates as B          # builds the rows table (prints nothing when imported)
from engine.models import openers

games = {}
for r in csv.DictReader(open("data.nosync/raw/nflverse_games.csv")):
    if int(r["season"]) >= 2023 and r["espn"]:
        wk = int(r["week"])
        for side in ("home", "away"):
            t = {"OAK": "LV", "SD": "LAC", "STL": "LA", "LAR": "LA"}.get(r[f"{side}_team"], r[f"{side}_team"])
            games[(int(r["season"]), r["game_type"] == "REG", wk, t)] = (r["espn"], side)
def moves(where):
    out = {True: [], False: []}
    for season, gt, week, team, played in B.c.sql(f"SELECT season, game_type, week, team, played FROM rows WHERE season >= 2023 AND {where}").fetchall():
        g = games.get((season, gt == "REG", week, team))
        if not g: continue
        l = openers.nfl_lines(g[0])
        if not l or l[0] is None or l[1] is None: continue
        mv = (l[1] - l[0]) * (1 if g[1] == "home" else -1)     # home spread rising = home worse; flip for away: + = against the team
        out[played].append(mv)
    return out
def se(v):
    m = mean(v); return (sum((x - m) ** 2 for x in v) / max(len(v) - 1, 1) / len(v)) ** 0.5
for label, w in (("QB starter Questionable on the final report", "position='QB' AND opct3 >= 0.6 AND st='Questionable'"),
                 ("QB starter Questionable, played the last game", "position='QB' AND opct3 >= 0.6 AND st='Questionable' AND fresh"),
                 ("QB starter Out/Doubtful, played the last game (new absence)", "position='QB' AND opct3 >= 0.6 AND st IN ('Out','Doubtful') AND fresh")):
    m = moves(w)
    print(label)
    for k in (True, False):
        if m[k]: print(f"   played={k}: n={len(m[k])} open->close move against the team {mean(m[k]):+.2f} (se {se(m[k]):.2f})")
