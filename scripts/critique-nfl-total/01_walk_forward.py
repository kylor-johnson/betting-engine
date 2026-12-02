"""Re-run the NFL script model walk-forward myself; save rows and held-out game predictions (critique nfl-total, Dec 2)."""
import json, math, pickle, sys
from pathlib import Path
from engine.models import script

OUT = Path(sys.argv[1])
rows = script.build_features()
pickle.dump(rows, open(OUT / "rows.pkl", "wb"))
res = script.walk_forward(rows, first_test=2019, last_test=2026)
pickle.dump(res, open(OUT / "wf.pkl", "wb"))
s = script.summary(res)
print(json.dumps({k: s[k] for k in ("total", "weights")}, indent=1, default=str))
