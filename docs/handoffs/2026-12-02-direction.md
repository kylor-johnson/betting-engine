# Handoff: a point of view on where the engine goes next (Dec 2, 2026)

You are a fresh session. Kylor wants **one clear point of view, with brains behind it**, on where this engine goes from here. He does
not want another list of what is broken. In his words: "we went from sending picks to now just saying it's all broken and wrong with
ZERO brains behind it either."

## Where things stand (check it; the repo wins)

- **Nothing is sent.** Since decision 0054 (today, commit f7f0e97) every lane in every sport is tracked, not sent: picks are still issued,
  frozen and graded at $0. Kylor: "until this model is dialed then nothing is sent and just tracked so we can learn."
- **The models don't beat the close.** Eight outside critiques and a reviewer checked them today:
  - critiques: `docs/handoffs/2026-12-02-critiques/*.md`;
  - the reviewer's verdicts: `_review.md` in the same folder.

  Each game model (NFL, college, NBA) and each props model adds nothing over the closing line on games it never saw. Their weight
  against the close is about zero, and below zero for NFL since 2023. Every pick's claimed edge came mostly from pulling our number a
  fixed share of the way toward the model.
- **The news path had no judgment.**
  - It counted Caleb Williams going back to Active as 2 points of fresh news. The earlier "Questionable" was a precautionary X-ray after
    Thanksgiving, never a real injury (`_review.md` section 0).
  - It reads ESPN's status tags without reading what they mean.

## What Kylor wants (binding)

- Be sharp and ahead of the market, not reactive. A model-driven bet is the goal, but nothing goes back to money until it has earned it.
- News with brains. ESPN's fantasy player news gives the context a status tag doesn't. Two examples Kylor pasted:
  - Fannin (Browns TE): "diagnosed with a concussion and won't practice Wednesday… reported symptoms Monday… will wait and see." His
    read: probably bad, "but needs to be data backed, i.e. missing Wednesday practice with a concussion and how often they play."
  - Purdy: "will take part in Wednesday's practice in a limited capacity… appears to have a chance to return."
- **Base rates, not vibes.** For example: how often does a player who misses Wednesday practice with a concussion play Sunday? A QB
  limited on Wednesday? And what was the line move when he did or didn't play? nflverse injury reports carry practice status by day back
  for years. Use them.
- Answer his question directly: **is it more elite to have a different model for each sport, or one model for all?** (DFS is separate
  and out of scope.)
- Plain English, units first, no decision numbers he has to look up, an example bet for any money question. Don't relitigate a choice
  he already made.

## Rules

- **Change nothing live.** No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`. No launchd
  jobs, no Telegram, no commits, no pushes.
- **You may write only:**
  - `docs/handoffs/2026-12-02-direction/POV.md`;
  - scripts in `scripts/direction/`.
- **Database:** copy `data.nosync/engine.duckdb` to your scratch folder and open the copy read-only.
- **Shell:** `UV_PROJECT_ENVIRONMENT=.venv.nosync` on every `uv run`; search with `git grep --cached`; `brctl download <path>` if a file
  reads as missing.
- Public data (ESPN, nflverse, CollegeFootballData) is fine to fetch without asking. Keep downloads in scratch.

## Read

1. `CHARTER.md`, `PLAYBOOK.md`, `docs/decisions/0054-nothing-sent-everything-tracked.md`.
2. `docs/handoffs/2026-12-02-critiques/_review.md` (the summary), then the eight critiques as needed.
3. Research 28-36 in `docs/research/`: 32 (what pros do), 33 (is it worth running), 34 and 35 (player value), 36 (NBA who's out).
4. The news path: `src/engine/models/nfl_qb.py` (auto entries, the timeline), `src/engine/picks/player_news.py` and `news.py` (the
   reporter relay that already exists), `src/engine/picks/playbook.py` (`apply_news`, `qb_out`).
5. `git log --oneline -60`.

## What to produce: `POV.md`, under 2 pages

1. **The answer in five lines.** Where the edge realistically is for a bettor at Wagerhouse with Pinnacle as the reference, and what the
   engine should be. Ground it in this engine's own data and research 32, not in general lore.
2. **What to stop.** Things that cost effort and can't produce an edge. Say why in one line each.
3. **What to build, in order, each with a gate.** Each item needs:
   - what it is;
   - the test that proves it, done walk-forward on games it never saw, with the luck range;
   - the number that would send it back to money.

   At least one item must be the news-with-brains path: the context source, base rates from practice reports, and its timing against
   Pinnacle's moves in our own snapshots.
4. **One model or one per sport.** Your recommendation with the reason, separating the shared parts (pricing, grading, closing-line
   value, news handling, money rules) from the parts that predict a number.
5. **What Kylor decides.** At most three questions, each with an example bet.

Measure anything you claim that the data can settle (for example the practice-report base rates on nflverse 2016-2025, or how often
our reads came before Pinnacle's move on real news). Say plainly what you did not measure.

## End

A message under 15 lines: the five-line answer, the build order, the one-model-or-many answer, and the path to `POV.md`. Then stop.

## The paste to start the session

```
Read docs/handoffs/2026-12-02-direction.md and do what it says. Write docs/handoffs/2026-12-02-direction/POV.md, end with the short message it asks for, then stop.
```
