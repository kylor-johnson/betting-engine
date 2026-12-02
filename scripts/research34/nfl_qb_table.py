"""2026: each team's established starter, his likely backup (the team's other QB with the most dropbacks this season and last),
and the points the market should move if the starter is out: 1.9 + 0.445 x quality gap x dropbacks a game."""
import sys, json
from collections import defaultdict
from statistics import mean
import duckdb
sys.path.insert(0, "src"); sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
import nfl_qb_research as R
rows_q, tagged, names, qs = R.build()
con = duckdb.connect()
files = ",".join(f"'{R.RAW}/pbp_{y}.parquet'" for y in (2025, 2026))
team_qb = con.sql(f"""SELECT season, posteam, coalesce(passer_player_id, rusher_player_id) q, count(*) n FROM read_parquet([{files}], union_by_name=true)
                      WHERE qb_dropback=1 AND posteam IS NOT NULL GROUP BY ALL""").fetchall()
db26 = dict(con.sql(f"SELECT posteam, count(*)::DOUBLE / count(DISTINCT game_id) FROM read_parquet('{R.RAW}/pbp_2026.parquet') WHERE qb_dropback=1 GROUP BY 1").fetchall())
starts = defaultdict(lambda: defaultdict(int)); last = {}
for r, i in tagged:
    if int(r["season"]) == 2026:
        for side in ("home", "away"):
            starts[i[side]["team"]][i[side]["qb"]] += 1; last[i[side]["team"]] = i[side]["qb"]
def q(qb):
    n = qs[(qb, 2026)][0] + qs[(qb, 2025)][0]; e = qs[(qb, 2026)][1] + qs[(qb, 2025)][1]
    return (e + R.K * R.PRIOR) / (n + R.K), n
out = []
for team, st in sorted(starts.items()):
    est = max(st, key=st.get)
    others = defaultdict(float)
    for s, t, qb, n in team_qb:
        if t == team and qb and qb != est and (s == 2026 or qb in st):
            others[qb] += n
    bk = max(others, key=others.get) if others else None
    qe, ne = q(est); qb_, nb = q(bk) if bk else (R.PRIOR, 0)
    V = (qe - qb_) * db26.get(team, 37.0)
    out.append((team, names.get(est), st[est], round(qe, 3), names.get(bk, "unknown backup"), int(nb), round(qb_, 3), round(1.9 + 0.445 * V, 1), names.get(last[team])))
out.sort(key=lambda x: -x[7])
print("team | starter (starts) | EPA/db | backup (dropbacks) | EPA/db | points if starter out | started last game")
for o in out: print(f"{o[0]} | {o[1]} ({o[2]}) | {o[3]:+.3f} | {o[4]} ({o[5]}) | {o[6]:+.3f} | {o[7]} | {o[8]}")
