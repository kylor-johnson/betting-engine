"""Research 42: loaders for the free CBB history (Prediction Tracker spreads, CBBD lines with conferences, Action Network this season).
Read-only; pure Python plus the standard library, so it runs with `python3 -I`."""
import csv, glob, json, math, re
from datetime import datetime, date

RAW = "data.nosync/raw"
POWER = {"ACC", "Big 12", "Big East", "Big Ten", "SEC", "Pac-12"}
MID = {"Atlantic 10", "A-10", "American", "American Athletic", "Mountain West", "WCC", "West Coast", "MVC", "Missouri Valley"}

# Prediction Tracker name -> CBBD name, for the names that do not match after normalising (checked by hand on 2022-23 and 2023-24).
ALIAS = {
    "A&M-Commerce": "East Texas A&M", "Albany-NY": "UAlbany", "American": "American University", "Appalachian St.": "App State",
    "Arkansas-Little Rock": "Little Rock", "Boston": "Boston University", "CS Bakersfield": "Cal State Bakersfield",
    "CS Northridge": "Cal State Northridge", "CS Sacramento": "Sacramento State", "Cal Poly SLO": "Cal Poly", "Cal Riverside": "UC Riverside",
    "Central Conn. St.": "Central Connecticut", "Central Florida": "UCF", "Citadel": "The Citadel", "Connecticut": "UConn",
    "Detroit": "Detroit Mercy", "Grambling St.": "Grambling", "IPFW": "Purdue Fort Wayne", "IUPUI": "IU Indianapolis",
    "Illinois-Chicago": "UIC", "LIU Brooklyn": "Long Island University", "Louisiana-Lafayette": "Louisiana", "Louisiana-Monroe": "UL Monroe",
    "MD Baltimore Co": "UMBC", "McNeese St.": "McNeese", "Md. Eastern Shore": "Maryland Eastern Shore", "Miami-Florida": "Miami",
    "Miami-Ohio": "Miami (OH)", "Middle Tenn St.": "Middle Tennessee", "Miss Valley St.": "Mississippi Valley State",
    "Mississippi": "Ole Miss", "Mo Kansas City": "Kansas City", "NC Asheville": "UNC Asheville", "NC Central": "North Carolina Central",
    "NC Charlotte": "Charlotte", "NC Greensboro": "UNC Greensboro", "NC Wilmington": "UNC Wilmington", "Nebraska Omaha": "Omaha",
    "Nicholls St.": "Nicholls", "North Carolina St.": "NC State", "Prairie View": "Prairie View A&M", "Queens": "Queens University",
    "SE Missouri St.": "Southeast Missouri State", "SW Missouri St.": "Missouri State", "Sam Houston St.": "Sam Houston",
    "San Jose St.": "San José State", "Seattle": "Seattle U", "South Carolina Upstat": "South Carolina Upstate",
    "St. Joseph's PA": "Saint Joseph's", "St. Thomas (Mn)": "St. Thomas-Minnesota", "Tennessee-Martin": "UT Martin",
    "Texas A&M Corpus": "Texas A&M-Corpus Christi", "Texas Arlington": "UT Arlington", "Texas San Antonio": "UTSA",
    "Troy St.": "Troy", "VA Commonwealth": "VCU", "Wisconsin-Green Bay": "Green Bay", "Wisconsin-Milwaukee": "Milwaukee",
}


def norm(s: str) -> str:
    s = s.lower().replace("state", "st").replace("saint", "st").replace("é", "e")
    return re.sub(r"[^a-z]", "", s)


def tier(conf, season=None):
    if not conf:
        return None
    if conf == "Pac-12" and season and season > 2024:   # the rebuilt Pac-12 (2025-26 on) is a mid-major league
        return "mid"
    if conf in POWER:
        return "power"
    if conf in MID:
        return "mid"
    return "low"


def game_tier(c1, c2, season=None):
    order = {"power": 0, "mid": 1, "low": 2}
    t = [tier(c1, season), tier(c2, season)]
    if None in t:
        return None
    return max(t, key=lambda x: order[x])


def pt_games():
    """Every Prediction Tracker game with a final score and a line. Season = the year it ends (file 03 = 2003-04 = 2004).
    Margin and lines are home minus away (positive = home favoured)."""
    out = []
    for y in range(3, 26):
        with open(f"{RAW}/tracker/cbb/ncaabb{y:02d}.csv", newline="", encoding="latin-1") as fh:
            for r in csv.DictReader(fh):
                r = {k.strip().strip('"'): (v or "").strip().strip('"') for k, v in r.items() if k}
                try:
                    m = float(r["hscore"]) - float(r["rscore"])
                    L = float(r["line"])
                    d = datetime.strptime(r["date"], "%m/%d/%Y").date()
                except (ValueError, KeyError):
                    continue
                op = None
                try:
                    op = float(r["lineopen"]) if r.get("lineopen") not in (None, "") else None
                except ValueError:
                    pass
                neu = r.get("neutral")
                out.append(dict(season=2001 + y, date=d, home=r["home"], away=r["road"], margin=m, line=L,
                                open=op,
                                neutral=(neu == "1") if neu not in (None, "") else None,
                                total_pts=float(r["hscore"]) + float(r["rscore"])))
    return out


PROVIDERS = ["consensus", "teamrankings", "ESPN BET", "Draft Kings", "Bovada", "numberfire"]


def cbbd_games():
    """CBBD games with a final score and at least one line, using the first provider in PROVIDERS that has a spread or total.
    Spread is home spread (negative = home favoured); converted here to home margin expected (positive = home favoured)."""
    out = []
    for f in sorted(glob.glob(f"{RAW}/cbbd/lines_*_*.json")):
        for g in json.load(open(f)):
            if g.get("homeScore") is None or g.get("awayScore") is None:
                continue
            if g["homeScore"] + g["awayScore"] == 0:
                continue
            lines = {l["provider"]: l for l in g.get("lines") or []}
            ps = next((lines[p] for p in PROVIDERS if p in lines and lines[p].get("spread") is not None), None)
            pt = next((lines[p] for p in PROVIDERS if p in lines and lines[p].get("overUnder") is not None), None)
            if ps is None and pt is None:
                continue
            sp = ps.get("spread") if ps else None
            so = ps.get("spreadOpen") if ps else None
            out.append(dict(season=g["season"], start=datetime.strptime(g["startDate"][:19], "%Y-%m-%dT%H:%M:%S"),
                            home=g["homeTeam"], away=g["awayTeam"], hconf=g.get("homeConference"), aconf=g.get("awayConference"),
                            margin=g["homeScore"] - g["awayScore"], total_pts=g["homeScore"] + g["awayScore"],
                            line=-sp if sp is not None else None, open=-so if so is not None else None,
                            total=pt.get("overUnder") if pt else None, total_open=pt.get("overUnderOpen") if pt else None,
                            provider=ps["provider"] if ps else None, total_provider=pt["provider"] if pt else None,
                            tier=game_tier(g.get("homeConference"), g.get("awayConference"), g["season"])))
    return out


def conf_map(cbbd):
    """(season, normalised CBBD name) -> conference, from CBBD games."""
    m = {}
    for g in cbbd:
        for t, c in ((g["home"], g["hconf"]), (g["away"], g["aconf"])):
            if c:
                m[(g["season"], norm(t))] = c
    return m


def pt_conf(cm, season, name):
    for s in (season, season + 1, season - 1):
        c = cm.get((s, norm(ALIAS.get(name, name))))
        if c:
            return c
    return None


def mean_se(xs):
    n = len(xs)
    if n < 2:
        return (xs[0] if xs else float("nan")), float("nan"), n
    mu = sum(xs) / n
    var = sum((x - mu) ** 2 for x in xs) / (n - 1)
    return mu, math.sqrt(var / n), n


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def slope(xs, ys):
    """OLS slope with intercept, and its standard error."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    rss = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys))
    return b, math.sqrt(rss / (n - 2) / sxx), n
