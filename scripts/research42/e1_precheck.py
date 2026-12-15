"""Pre-check run Dec 14 before the CBB session started (see docs/handoffs/2026-12-14-college-basketball.md, 'Kylor's research pack').
Reads The Prediction Tracker season files saved in data.nosync/raw/tracker/cbb/ (ncaabb03.csv to ncaabb25.csv; https://www.thepredictiontracker.com/ncaabbYY.csv).
Usage: python3 -I scripts/research42/e1_precheck.py [folder]"""
import csv, sys, glob, math, collections
d = sys.argv[1] if len(sys.argv) > 1 else "data.nosync/raw/tracker/cbb"
skip = {"date","home","hscore","road","rscore","line","lineavg","std","neutral","lineopen"}
by = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0]))  # sys -> season -> [w,l]
games = 0; openmiss = []; closemiss = []
for y in range(3, 26):
    with open(f"{d}/ncaabb{y:02d}.csv", newline="", encoding="latin-1") as fh:
        for r in csv.DictReader(fh):
            r = {k.strip().strip('"'): (v or "").strip().strip('"') for k, v in r.items() if k}
            try:
                m = float(r["hscore"]) - float(r["rscore"]); L = float(r["line"])
            except (ValueError, KeyError):
                continue
            games += 1
            closemiss.append((m - L) ** 2)
            if r.get("lineopen"):
                try: openmiss.append(((m - float(r["lineopen"])) ** 2, (m - L) ** 2))
                except ValueError: pass
            if m == L: continue
            for k, v in r.items():
                if not k.startswith("line") or k in skip or not v: continue
                try: p = float(v)
                except ValueError: continue
                if abs(p - L) < 3: continue
                win = (p > L) == (m > L)
                by[k][y][0 if win else 1] += 1
print("games", games, "close RMS", round(math.sqrt(sum(closemiss)/len(closemiss)), 2))
if openmiss:
    print("open vs close RMS on", len(openmiss), round(math.sqrt(sum(a for a,_ in openmiss)/len(openmiss)),2), round(math.sqrt(sum(b for _,b in openmiss)/len(openmiss)),2))
rows = []
for s, ss in by.items():
    w = sum(v[0] for v in ss.values()); l = sum(v[1] for v in ss.values()); n = w + l
    if n < 300: continue
    late = [ss[y] for y in (23, 24, 25) if sum(ss[y])]
    late_ok = all(a/(a+b) > .5 for a, b in late) and len(late) == 3
    p = w / n; se = math.sqrt(p*(1-p)/n)
    rows.append((p, s, n, p - 1.96*se, p + 1.96*se, late_ok, min(ss), max(ss)))
for p, s, n, lo, hi, ok, a, b in sorted(rows, reverse=True):
    print(f"{s:14s} {n:6d} {p*100:5.1f}% ({lo*100:4.1f}-{hi*100:4.1f})  seasons 20{a:02d}-20{b:02d}  last3>50%: {ok}")
