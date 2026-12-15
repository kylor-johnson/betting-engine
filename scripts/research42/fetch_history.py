"""Research 42: fetch free CBB line history once, politely (one call a second), into data.nosync/raw/.
- CBBD /lines by season and month window (free key CFBD_API_KEY, shared 1,000-call monthly pool): 2013-14 (season 2014) to 2026-27.
- Action Network public scoreboard, one call per date, this season (Nov 2, 2026 to yesterday).
Files already on disk are skipped, so a rerun costs nothing.
Usage: UV_PROJECT_ENVIRONMENT=.venv.nosync uv run python scripts/research42/fetch_history.py [cbbd|an]"""
import json, os, sys, time, urllib.request, urllib.parse
from datetime import date, timedelta

from engine import config

ROOT = "data.nosync/raw"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
      "Accept": "application/json"}
# Month windows: CBBD returns at most 3,000 games a call; a month is under that.
WINDOWS = [("11-01", "11-30"), ("12-01", "12-31"), ("01-01", "01-31"), ("02-01", "02-28"), ("03-01", "04-15")]


def get(url, headers):
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.load(r)


def cbbd():
    key = config.load_env()["CFBD_API_KEY"]
    h = {"Authorization": f"Bearer {key}", "Accept": "application/json"}
    os.makedirs(f"{ROOT}/cbbd", exist_ok=True)
    calls = 0
    for season in range(2014, 2028):
        for i, (a, b) in enumerate(WINDOWS):
            y = season - 1 if i < 2 else season
            if date(y, int(a[:2]), int(a[3:])) > date.today():
                continue
            f = f"{ROOT}/cbbd/lines_{season}_{i}.json"
            if os.path.exists(f):
                continue
            q = urllib.parse.urlencode({"season": season, "startDateRange": f"{y}-{a}", "endDateRange": f"{y}-{b}"})
            d = get(f"https://api.collegebasketballdata.com/lines?{q}", h)
            calls += 1
            if len(d) >= 3000:
                print("WARNING: hit the 3,000 cap", f)
            json.dump(d, open(f, "w"))
            print(f, len(d), "games")
            time.sleep(1)
    print("CBBD calls used:", calls)


def an():
    os.makedirs(f"{ROOT}/an_cbb", exist_ok=True)
    d = date(2026, 11, 2)
    while d < date.today():
        f = f"{ROOT}/an_cbb/{d:%Y%m%d}.json"
        if not os.path.exists(f):
            url = f"https://api.actionnetwork.com/web/v2/scoreboard/ncaab?bookIds=15,30,68,69,71,75,79&periods=event&date={d:%Y%m%d}"
            data = get(url, UA)
            json.dump(data, open(f, "w"))
            print(f, len(data.get("games") or []), "games")
            time.sleep(1.5)
        d += timedelta(days=1)


if __name__ == "__main__":
    which = sys.argv[1:] or ["cbbd", "an"]
    if "cbbd" in which:
        cbbd()
    if "an" in which:
        an()
