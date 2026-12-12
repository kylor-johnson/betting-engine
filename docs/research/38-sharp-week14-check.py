import duckdb, math
c = duckdb.connect()
G = "read_csv_auto('data.nosync/raw/nflverse_games.csv')"
c.execute(f"create table g as select * from {G} where game_type='REG' and result is not null")
# team-game rows with record before game
c.execute("""create table tg as
select game_id, season, week, gameday, team, opp, home, rest, margin, spread, total, total_line, referee from (
 select game_id, season, week, gameday, home_team team, away_team opp, 1 home, home_rest rest, result margin, -spread_line spread, total, total_line, referee from g
 union all
 select game_id, season, week, gameday, away_team, home_team, 0, away_rest, -result, spread_line, total, total_line, referee from g)""")
c.execute("""create table tr as select *,
 coalesce(sum(case when margin>0 then 1 when margin<0 then 0 else 0.5 end) over w,0) w_before,
 coalesce(count(*) over w,0) n_before
 from tg window w as (partition by season, team order by week rows between unbounded preceding and 1 preceding)""")
def ats(where, label):
    r = c.execute(f"""select count(*), sum(case when margin+spread>0 then 1 else 0 end), sum(case when margin+spread<0 then 1 else 0 end),
                     sum(case when total>total_line then 1 else 0 end), sum(case when total<total_line then 1 else 0 end)
                     from tr t where {where} and spread is not null""").fetchone()
    n,w,l,o,u = r
    se = 0.5/math.sqrt(max(w+l,1))
    print(f"{label:60s} n={n:3d} ATS {w}-{l} ({w/max(w+l,1):.0%} ±{2*se:.0%})  totals O {o}-{u} ({o/max(o+u,1):.0%})")
print("== Losing team off a bye after Week 12 (nflverse closing spreads; ATS for the team off the bye) ==")
base = "t.week>=13 and t.rest>=13 and t.n_before>0 and t.w_before/t.n_before<0.5"
opp_losing = """exists (select 1 from tr o where o.game_id=t.game_id and o.team=t.opp and o.n_before>0 and o.w_before/o.n_before<0.5)"""
for yrs,lab in [("t.season between 1999 and 2025","1999-2025"),("t.season between 2003 and 2015","2003-2015"),("t.season between 2016 and 2025","2016-2025")]:
    ats(f"{base} and {yrs}", f"off bye, losing record, {lab}")
    ats(f"{base} and {yrs} and {opp_losing}", f"  ...and opponent also losing, {lab}")
ats("t.week>=13 and t.n_before>0 and t.w_before/t.n_before<0.5 and t.rest between 6 and 8 and t.season between 1999 and 2025", "comparison: losing team, normal week, after Week 12")
print()
print("== Referee over/under: last 3 seasons' over rate (min 40 games) vs this season, 2012-2025 ==")
c.execute("""create table rg as select season, referee, total>total_line ov, total<total_line un from g where referee is not null and total_line is not null and total<>total_line""")
rows = c.execute("""
with prior as (select s.season, r.referee, avg(r.ov::int) prate, count(*) n from (select distinct season from rg where season>=2012) s
   join rg r on r.season between s.season-3 and s.season-1 group by 1,2 having count(*)>=40)
select case when prate>=0.55 then 'over refs (>=55%)' when prate<=0.45 then 'under refs (<=45%)' else 'middle' end grp,
       count(*) games, avg(cur.ov::int)
from prior p join rg cur on cur.season=p.season and cur.referee=p.referee group by 1 order by 1""").fetchall()
for grp,n,rate in rows: print(f"{grp:22s} next-season games {n:4d}: over {rate:.1%} (±{2*0.5/math.sqrt(n):.1%})")
rows = c.execute("""
with h as (select season, referee, (result - spread_line > 0)::int hc from g where referee is not null and spread_line is not null and result<>spread_line),
prior as (select s.season, h.referee, avg(hc) prate, count(*) n from (select distinct season from h where season>=2012) s
   join h on h.season between s.season-3 and s.season-1 group by 1,2 having count(*)>=40)
select case when prate>=0.55 then 'home-cover refs' when prate<=0.45 then 'road-cover refs' else 'middle' end, count(*), avg(cur.hc)
from prior p join h cur on cur.season=p.season and cur.referee=p.referee group by 1 order by 1""").fetchall()
for grp,n,rate in rows: print(f"{grp:22s} next-season games {n:4d}: home covers {rate:.1%} (±{2*0.5/math.sqrt(n):.1%})")
