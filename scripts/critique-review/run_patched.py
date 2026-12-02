"""Stage 2 re-runs: run another critique script with the NFL QB value cache redirected to scratch, so nothing in data.nosync is written.
Usage: CRIT_SCRATCH=<scratch> uv run python scripts/critique-review/run_patched.py <script> [args...]"""
import os, runpy, sys
from pathlib import Path
scratch = Path(os.environ["CRIT_SCRATCH"])
from engine.models import nfl_qb
nfl_qb.CACHE = scratch / "nfl_qb_value.json"
target = sys.argv[1]
sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(target).resolve().parent))
runpy.run_path(target, run_name="__main__")
