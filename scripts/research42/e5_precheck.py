"""Pre-check run Dec 14 before the CBB session started (see docs/handoffs/2026-12-14-college-basketball.md, 'Kylor's research pack').
Reads The Prediction Tracker season files saved in data.nosync/raw/tracker/cbb/ (ncaabb03.csv to ncaabb25.csv; https://www.thepredictiontracker.com/ncaabbYY.csv).
Usage: python3 -I scripts/research42/e5_precheck.py [folder]"""
import csv, sys, math
d = sys.argv[1] if len(sys.argv) > 1 else "data.nosync/raw/tracker/cbb"
def run(years):
    w = l = 0
    for y in years:
        with open(f"{d}/ncaabb{y:02d}.csv", newline="", encoding="latin-1") as fh:
            for r in csv.DictReader(fh):
                r = {k.strip().strip('"'): (v or "").strip().strip('"') for k, v in r.items() if k}
                try:
                    m = float(r["hscore"]) - float(r["rscore"]); L = float(r["line"]); n = int(float(r["neutral"] or 0))
                except (ValueError, KeyError):
                    continue
                if not r.get("date"): continue
                mo = int(r["date"].split("/")[0])
                if n != 1 or mo not in (11, 12) or abs(L) < 15 or m == L: continue
                fav_cover = (m > L) if L > 0 else (m < L)
                w += fav_cover; l += not fav_cover
    n = w + l; p = w / n; se = math.sqrt(p*(1-p)/n)
    return f"favorites {w}-{l} = {p*100:.1f}% (95% range {100*(p-1.96*se):.1f}-{100*(p+1.96*se):.1f})"
print("2005-2015 (unseen by the rule):", run(range(5, 16)))
print("2016-2025 (where it was mined):", run(range(16, 26)))
