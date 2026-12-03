"""Direction POV (Dec 2, 2026): practice-report base rates from nflverse, 2016-2025.

Question (Kylor): how often does a player who misses practice with a concussion play Sunday? A QB limited in practice?
nflverse injury reports carry ONE practice status per player-week: the last one of the week (usually Friday). The Wednesday
status is not in nflverse (nfl.com's public pages show the same single column; footballdb, which shows Wed/Thu/Fri, refuses
scripts). So "missed Wednesday with a concussion" is approximated by "a regular who played the team's last game and is on this
week's report with a concussion" (new concussions almost always miss Wednesday under the protocol); the final practice status is
measured directly.

Played = has a snap row that game (PFR snap counts list only players who took a snap).
Regular = average share of offensive or defensive snaps over his last 3 games played this season, before this week, >= 50%.
QB starter = the same with offense share >= 60%.
Usage: uv run python scripts/direction/base_rates.py <dir with injuries_2016/2017 and snap_counts_2016/2017 parquet>
"""
import sys
import duckdb

EXTRA = sys.argv[1] if len(sys.argv) > 1 else "."
REPO = "data.nosync/raw/nflverse"
inj = [f"{EXTRA}/injuries_{y}.parquet" for y in (2016, 2017)] + [f"{REPO}/injuries_{y}.parquet" for y in range(2018, 2026)]
snp = [f"{EXTRA}/snap_counts_{y}.parquet" for y in (2016, 2017)] + [f"{REPO}/snaps/snap_counts_{y}.parquet" for y in range(2018, 2026)]
c = duckdb.connect()
NORM = "regexp_replace(regexp_replace(lower({x}), '\\b(jr|sr|ii|iii|iv|v)\\b', '', 'g'), '[^a-z]', '', 'g')"
TEAM = "CASE {t} WHEN 'OAK' THEN 'LV' WHEN 'SD' THEN 'LAC' WHEN 'STL' THEN 'LA' WHEN 'LAR' THEN 'LA' ELSE {t} END"
c.sql(f"""CREATE TABLE inj AS SELECT season::INT AS season, game_type, week::INT AS week, {TEAM.format(t='team')} AS team, position,
  full_name, {NORM.format(x='full_name')} AS k, coalesce(report_status,'') AS st,
  CASE WHEN practice_status ILIKE 'Did Not%' THEN 'DNP' WHEN practice_status ILIKE 'Limited%' THEN 'Limited'
       WHEN practice_status ILIKE 'Full%' THEN 'Full' ELSE '?' END AS pr,
  (coalesce(report_primary_injury,'')||' '||coalesce(practice_primary_injury,'')) ILIKE '%concuss%' AS conc
  FROM read_parquet({inj}, union_by_name=true) WHERE game_type IN ('REG','POST')""")
c.sql(f"""CREATE TABLE snaps AS SELECT season::INT AS season, game_type, week::INT AS week, {TEAM.format(t='team')} AS team, position,
  {NORM.format(x='player')} AS k, greatest(coalesce(offense_pct,0), coalesce(defense_pct,0)) AS pct, coalesce(offense_pct,0) AS opct
  FROM read_parquet({snp}, union_by_name=true) WHERE game_type IN ('REG','POST')""")
# order of each team's games: week index within season (post weeks follow reg)
c.sql("""CREATE TABLE tg AS SELECT DISTINCT season, game_type, week, team,
  (CASE game_type WHEN 'REG' THEN 0 ELSE 100 END) + week wk FROM snaps""")
c.sql("CREATE TABLE tg2 AS SELECT *, lag(wk) OVER (PARTITION BY season, team ORDER BY wk) prev_wk FROM tg")
c.sql("""CREATE TABLE s2 AS SELECT s.*, (CASE s.game_type WHEN 'REG' THEN 0 ELSE 100 END) + s.week wk FROM snaps s""")
c.sql("""CREATE TABLE prior AS SELECT season, team, k, wk,
  avg(pct) OVER w3 pct3, avg(opct) OVER w3 opct3 FROM s2
  WINDOW w3 AS (PARTITION BY season, team, k ORDER BY wk ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)""")
c.sql("""CREATE TABLE rows AS
  SELECT i.*, t.prev_wk, p.pct3, p.opct3,
    EXISTS (SELECT 1 FROM s2 WHERE s2.season=i.season AND s2.team=i.team AND s2.k=i.k AND s2.wk=t.wk) played,
    EXISTS (SELECT 1 FROM s2 WHERE s2.season=i.season AND s2.team=i.team AND s2.k=i.k AND s2.wk=t.prev_wk) fresh
  FROM inj i JOIN tg2 t ON t.season=i.season AND t.team=i.team AND t.game_type=i.game_type AND t.week=i.week
  ASOF LEFT JOIN prior p ON p.season=i.season AND p.team=i.team AND p.k=i.k AND p.wk < t.wk""")

def show(title, where, by="st, pr"):
    print(f"\n== {title}")
    for r in c.sql(f"""SELECT {by}, count(*) n, round(100*avg(played::INT)) pct,
          round(200*sqrt(avg(played::INT)*(1-avg(played::INT))/count(*))) luck FROM rows WHERE {where}
          GROUP BY ALL ORDER BY ALL""").fetchall():
        print("  ", r)

REG = "pct3 >= 0.5"
if __name__ == "__main__":
    print("rows", c.sql("select count(*), round(avg((pct3 is not null)::int),3) from rows").fetchall())
    show("Regulars (all positions), status x last practice", REG)
    show("Regulars with a concussion, played the team's last game (new concussion)", f"{REG} AND conc AND fresh")
    show("  same, pooled by status", f"{REG} AND conc AND fresh", by="st")
    show("  same, all statuses pooled", f"{REG} AND conc AND fresh", by="'all'")
    show("Regulars with a concussion who missed the last game (second week+)", f"{REG} AND conc AND NOT fresh", by="st")
    show("QB starters (offense share >= 60%), status x last practice", "position='QB' AND opct3 >= 0.6")
    show("QB starters, played last game (fresh), status x last practice", "position='QB' AND opct3 >= 0.6 AND fresh")
    show("QB starters, missed last game (returning), status x last practice", "position='QB' AND opct3 >= 0.6 AND NOT fresh")
    show("Regulars, Questionable, by season (drift check)", f"{REG} AND st='Questionable'", by="season")
    show("QB starters with a concussion (any week), by status", "position='QB' AND opct3 >= 0.6 AND conc", by="st")
