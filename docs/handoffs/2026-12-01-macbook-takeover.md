# Handoff: the MacBook takes the engine back, and builds decision 0048 (Dec 1, 2026)

Paste the prompt at the bottom into a fresh Claude Code session opened in this folder **on the MacBook**.

## Where things stand

- **The Mac mini move is cancelled for the betting engine. The MacBook runs it, as before.** The jobs were stopped on the MacBook at
  11:26 MT on Dec 1 by `stop_on_macbook.sh` (`launchctl bootout`; the plists are still in `~/Library/LaunchAgents/`). The Mac mini runs
  no engine jobs and must never load them: the two Macs must never both run the engine.
- **Research 33** (`docs/research/33-is-it-worth-running.md`, commit d66f92d) answered "is it worth running":
  - the playbook's sent picks lose to the close after Wagerhouse's price (−1.2% ±0.9 on 58);
  - "Wagerhouse is slow" fails after the price (L1 −2.4% ±0.7 on 96; chase test −0.3% ±0.7 on 117);
  - the one lead above luck is **underdog teaser legs** (+1.5 to +2.5, total ≤ 49): about 79% in 2015-17, 2018-22 and 2023-26,
    against a 72.4% break-even. Favorite legs fell to 63.6% in 2023-26.
- **Kylor said yes, Dec 1**, replying to research 33's recommendation and its one decision (send underdog-only teaser tickets now):
  "that is fine as long as these updates are made for the macbook to run automated as it has been doing". So decision 0048 is approved,
  and the MacBook must run automated exactly as before.

## Your job, in order

### 1. Check the machine (read-only)

- `git status`, `git log -5`. Expect d66f92d (research 33) and this handoff's commit at the top. If there is uncommitted work you did not
  write, stop and ask Kylor. Generated outputs are not work.
- `ls -la data.nosync/engine.duckdb`. It should be the MacBook's own database, last written about 11:08 MT Dec 1. The stop script
  *copied* it and did not move it. If it is missing, stop and tell Kylor. The copy is in iCloud
  `Personal mac-mini move 2026-12-01/betting_data/`, and restoring it is his call.
- `launchctl list | grep betting` should be empty (stopped). `UV_PROJECT_ENVIRONMENT=.venv.nosync uv run pytest -q` should pass
  before you touch anything.

### 2. Build decision 0048 (take the lock first)

`UV_PROJECT_ENVIRONMENT=.venv.nosync uv run engine lock take "decision 0048 underdog-only teasers"`.

Write `docs/decisions/0048-underdog-only-teasers.md` from research 33 §6. It is approved as written there; quote Kylor's yes above.
It replaces decision 0047 item 2's "not before Jan 5 2027". It names CHARTER drift guard rule 7, and says why the date can't wait: the
regular season ends Jan 3.

What to build (small):
1. **Tickets pair underdog legs only.** Add a config switch, e.g. `teasers.ticket_legs: underdog` (values `both` / `underdog`), and
   make `teasers.tickets_to_send` pair only legs with a positive line when it is `underdog`. Favorite legs are still frozen in
   `teaser_legs` and graded, tracked, not sent; `teasers.by_kind` already reports them. A ticket is still 1 NFL unit at −110, A grade.
   The NFL stop still counts tickets. The per-game and weekly caps stay off.
2. **The ticket text is generated from config.** The "Only if each leg is still..." line names only the underdog range when the switch
   is `underdog`. The "Why" line gives research 33's figure: underdog legs 266-70, 79.2%, since 2018, needing 72.4%. Today it says 75.8%
   for both kinds (decision 0014).
3. **Kill rules from the note.**
   - At 100 graded underdog legs frozen on or after 0048's build date, below 72.4%: one Telegram `system` line and a session review.
     Use the existing review-line or lane-event path; don't invent a new message kind.
   - Wagerhouse's 2-team 6-point price worse than −110: the ticket text already tells Kylor to check before placing; keep that.
4. **Documents that quote the old rule**, in the same commit:
   - CHARTER lanes and the staked list ("NFL Wong teasers, underdog legs only, decision 0048");
   - PLAYBOOK §9's teaser row;
   - the `config.yaml` lane note at `lanes.nfl_teasers` (it says "75.8% of legs");
   - `by_kind_text`: underdog-only tickets are now the live ones, so the $0 comparison should be the favorite legs.
5. **Leave already-sent tickets alone.** The Rams +1.5 / Bengals −7.5 ticket from Nov 30 stands. Don't cancel or resend anything.
6. Tests: `tests/test_decision_0048.py`, covering:
   - an underdog-only pairing;
   - favorite legs never in a ticket under `underdog`;
   - `both` still behaves as before;
   - the generated text.

   Then run `uv run pytest`, `uv run engine status` (check the teaser lane row) and `uv run engine teasers` or the card dry run if one
   exists (see README). Commit, then `engine lock release`. The lane-change Telegram line goes out by itself on the next read: that's
   expected.

Also, under the same lock (Kylor, Dec 1: "do not only use this one source as the model to refer, just another data point along with
originals like billy walters (which should be referenced in this model as that was a primary source etc)"):
- **PLAYBOOK §6 names its method sources.** Replace the opening line ("Warren Sharp's write-ups are one example; Walters, Benter and the
  academic work are others") with a short "Primary method sources" table.
  - **Billy Walters first**, with research 33 addendum 2's principle-by-principle map (where each principle sits in the engine and its
    test result), cited to research 14a §1.
  - Then Benter and Voulgaris (14a).
- Then one line: "Data points to red-team, never inputs or reasons: Warren Sharp, ArmchairLogan's site (research 33 addendum), handicapper
  leaderboards (research 33 §5)."
- This is a text change, not a rule change, so it needs no decision note. Mention it in the 0048 commit message.

Change nothing else: no weights, thresholds, read times or other lane states (decisions 0041 and 0047 rule 7). College spreads and totals
and props stay as they are until their review dates.

### 3. Restart the automation on the MacBook (Kylor runs this; it's his rule that he loads the jobs)

Give him this, to paste into Terminal on the MacBook after your commit:

```
for p in ~/Library/LaunchAgents/com.kylor.betting-engine.*.plist; do launchctl bootstrap gui/$(id -u) "$p"; done
launchctl list | grep betting-engine
```

He should see five jobs: poll, burst, agent, nba-watch, weekly. If the build is going to take more than about an hour, tell him to
load them first. The jobs run fine while you hold the lock; only the auto-commit waits. NFL week 14 starts Thursday Dec 3.

`stop_on_macbook.sh` also stopped his two DFS jobs (`com.dfs.weekly`, `com.dfs.thursday`). They are a separate project
(`~/Documents/dfs`, its own HANDOFF.md), and Kylor wants them running on the MacBook too. Give him this second command and touch nothing
else in DFS:

```
for p in ~/Library/LaunchAgents/com.dfs.*.plist; do launchctl bootstrap gui/$(id -u) "$p"; done
launchctl list | grep com.dfs
```

The next DFS run is Wed Dec 2 at 6:00 PM.

### 4. Check it is running as before

After the first hourly read (on the hour, 7am-9pm MT):
- `tail ~/Library/Logs/betting-engine/*.log`: no errors.
- `uv run engine check`: expect check 7 (missed reads) to flag the gap from Dec 1 11:26; anything else failing is a real problem.
- `docs/lanes/STATUS.md` regenerated, and the teaser row says underdog legs only.

Tell Kylor in plain English what Telegram will carry now: underdog-only teaser tickets, college spreads and totals, NFL news picks, NFL
and NBA props (rarely, because CHECK holds them), the 9am recap and system lines.

### 5. GitHub

Kylor asked on Dec 1 for this work to be saved to GitHub; it was pushed then. After your 0048 commit, push only if he says so
(standing rule: generated files reach GitHub only when he says "push").

## Rules

CHARTER.md, PLAYBOOK.md and CLAUDE.md as always. Plain English; say "tracked, not sent", not "paper". Secrets stay in `.env`. Never load
jobs on the Mac mini.

---

## Prompt to paste into the fresh session (on the MacBook)

```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-12-01-macbook-takeover.md and docs/research/33-is-it-worth-running.md,
and do what the handoff says. This MacBook runs the engine again (the Mac mini move is off for the betting engine). Check git and the
machine first, build decision 0048 (underdog-only teaser tickets, which I approved), commit, then give me the one command to restart the
scheduled jobs and confirm everything runs automated as before.
```
