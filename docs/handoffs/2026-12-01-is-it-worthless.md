# Handoff: is the engine worth running, and what would make it worth it? (Dec 1, 2026, for a fresh session on the Mac mini)

Paste the prompt at the bottom into a fresh Claude Code session opened in this folder on the Mac mini. You review and recommend. You change
nothing live.

## Why this exists

Kylor, Dec 1: "this thing has become worthless now... unless I'm missing something (please be adversarial and push back if needed)".

Between Nov 30 and Dec 1 there were nine sessions: research 26 to 32 and decisions 0044 to 0047, each reviewing the one before. The result
is that Telegram now carries very little. NFL and NBA full-game picks and college team totals are tracked, not sent. From Dec 6 to about
Dec 19 expect roughly 1 to 4 sent bets a week, mostly NFL teasers (research 31).

**Do not write a tenth review of the reviews.** That chain is part of the problem: each session anchored on the last, and the lanes flipped
between sent and tracked five times in a week (research 32, decision 0047). Answer one question from the data instead:

> **Is there any market where this engine has evidence that it beats the closing line after Wagerhouse's price? If there is, how do we
> send more of it? If there isn't, what should the engine be?**

## What the session before you thinks (push back on it)

The Dec 1 session (which wrote research 31 and built 0046) does not agree that the engine became worthless on Nov 30. Its case:
1. **It never had a demonstrated edge.** Before 0044 it was sending bets that lost to the close: NFL full-game weight −0.15 ± 0.08, NBA
   −0.04 ± 0.06 (research 29, re-run in research 31). Sending fewer bets is the engine admitting that, not breaking.
2. **The losing parts were cut and the rest is thin.** College team totals were close to a coin flip at Wagerhouse's price (333-289 at −115,
   needs 53.5%, luck ±3.9%). The NFL news path has never fired (0 of 65 playbook messages). Research 32 put 55% as the realistic ceiling.
3. **What it does well is the vetting standard the outside sources below name:** every pick is timestamped before kickoff, graded, and
   compared with the close. That's worth something, but it isn't a reason to bet.
4. **Where Kylor is right:** if the goal is "something worth betting most weeks", the current setup won't deliver it in December. That's a
   product question, not a bug, and the chain of sessions never asked it directly.

Prove or refute each point.

## Machine notes (the Mac mini)

- Commit `526f98d` says "before the move to the Mac mini". Check where the engine runs now, read-only:
  - `launchctl list | grep -i bet`;
  - `ls ~/Library/Logs/betting-engine/`.
- `data.nosync/` and `.venv.nosync/` are not synced by iCloud.
  - Use a copy of the Mac mini's own `data.nosync/engine.duckdb`. If there isn't one, stop and say so; don't guess.
  - Run `UV_PROJECT_ENVIRONMENT=.venv.nosync uv sync` if the environment is missing.
- If this folder is the iCloud copy and the other Mac still runs git in it, don't run git write commands at the same time. Commit only if
  `git status` is clean apart from your own files and no automatic commit is running.

## Read in this order

1. `CHARTER.md`, `PLAYBOOK.md`, `CLAUDE.md`.
2. Research 31 (§1 to §3) and research 32 (summary only). Decisions 0044, 0045, 0046, 0047.
3. The data, on a copy:
   - `playbook_picks` and `playbook_grades`, sent against tracked, by sport and market;
   - `paper_lane_picks`, every lane, especially **L1** (Wagerhouse trailing Pinnacle). The charter's one stated hypothesis is that
     Wagerhouse is slow to follow news. L1 is the direct test, and no session has made it the headline;
   - teaser legs split by underdog and favorite (`teasers.by_kind`);
   - props, sent against held by CHECK.

## The questions

1. **Live evidence by lane.** For each lane, sent and tracked, give:
   - the record, units and closing-line value after the price;
   - the luck range;
   - the sample needed before the result means anything.

   Rank the lanes by evidence, not by profit.
2. **Is any lane a real candidate?** The leads, none proven:
   - underdog teaser legs (78.6%, 250 of 318 since 2018, needs 72.4%);
   - college totals (pooled 81-61, 57.0%, luck ±8.2%);
   - props;
   - L1;
   - picks issued 3+ days early (research 32 §3).

   For each lead, say whether the evidence is above luck, what more it needs, and the cheapest test with no look-ahead.
3. **What would the engine have to be to be worth running?** Recommend one. The choices:
   - (a) a tracker that sends rarely, kept as-is;
   - (b) narrowed to the one or two leads with evidence, staked small;
   - (c) rebuilt around news speed (NBA injury and lineup news against Wagerhouse's lag, which is L1's idea and the NBA watcher);
   - (d) stopped.

   Give the cost of each in Kylor's time and money.
4. **The outside ideas Kylor sent** (below). For each, say whether the engine already does it, has tested it and failed, or should test
   it. If it should, fix the test before running it.

## Outside ideas Kylor sent, with the Dec 1 session's first check

### Logan Armstrong's NFL model post (@ArmChairLogan, football.armchairlogan.workers.dev)

Claims: 42-14 picking winners; **28-28 against the spread**; "35 and 5 when it picks a team by 3+"; 1-2 against the Vegas favorite; 50/50
when within 1 to 2 points of Vegas; struggles with backup QBs and weather.

Check: regular-season Vegas favorites in `data.nosync/raw/nflverse_games.csv`, 2015-2026, straight up (pushes dropped):

| Vegas favorite by | Straight-up record | Win % | Luck range |
|---|---|---|---|
| under 3 | 369-329 | 52.9% | ±3.7% |
| 3 to 5.5 | 760-454 | 62.6% | ±2.7% |
| 6+ | 902-245 | 78.6% | ±2.4% |

He went against the Vegas favorite only 3 times in 56 picks, so his model mostly picks the Vegas favorite. On 20 picks each, his 18-2 and
17-3 are within luck of what the favorite alone wins. The number that matters for betting is the 28-28 against the spread, which is below
the 52.4% needed at −110. Picking winners straight up isn't a bet anyone can place at a profit without the moneyline price.

Ideas to consider:
- size of disagreement as confidence: the engine's A/B/C grades already do this, and research 29 found the same "small disagreement =
  coin flip";
- backup-QB news: the engine's news path, which has never fired;
- weather: the engine's wind and weather models failed against the close and are off (`PLAYBOOK.md` §9).

Confirm or refute this, and say whether anything in the post is new.

### NBA handicapper leaderboards (Betfirm, BoydsBets, PickDawgz, WinningCappers, Juice Reel; Kylor's paste)

The Dec 1 session searched but **did not read the Betfirm pages themselves** (betfirm.com/handicappers, betfirm.com/betting-tools). Do that.

What it found:
- Betfirm's leaderboard is self-published. No independent audit was found, and it isn't known whether dropped handicappers stay on it.
- Luck check: if 200 handicappers each make 500 picks with no edge at all, the best of them finishes about 2.75 standard deviations high.
  That's about **56% against the spread by luck alone**. A leaderboard leader at 55-57% on a few hundred picks is what chance produces.
- Only sportsbook-synced records with a timestamp (Juice Reel) can be checked, and even those need closing-line value, not a win rate.

The parts of the paste that are method, not names:
- move fast on lineup and rest news;
- pace and matchup by area of the floor;
- size of disagreement with the line;
- timestamped records before news breaks.

The engine's NBA script, NBA watcher and news path cover the first three, and its grading covers the last. The open question is whether
the news path is fast enough to beat Wagerhouse to injury news. Measure it from `alerts_sent`, the injury feeds and Wagerhouse snapshot
times.

Per Kylor's standing rule, a handicapper is an example to red-team, never an input or a reason for a pick.

## What I want from you

Write `docs/research/33-is-it-worth-running.md`. Start with half a page Kylor can read on his phone. Its first line is one recommendation
from question 3, in plain words, with what it costs.

Then:
1. live evidence by lane, with luck ranges;
2. the leads, and the test each one needs;
3. the outside ideas, one line each: already does it, tested and failed, or test it;
4. if you recommend a change, the decision note text for Kylor to say yes or no to. Under decision 0047, a lane state change before its
   review date needs a note that names that rule and says why it can't wait.

## Rules

- Plain English. Lead with what Kylor should do. Say "tracked, not sent", not "paper".
- **Be adversarial in both directions.** Don't defer to research 26 to 32 or decisions 0044 to 0047 because they exist. Don't agree with
  "worthless" because Kylor said it either. If the engine has no edge, say so plainly.
- **Change nothing live.**
  - No edits to `src/`, `ops/`, `config.yaml`, `adjustments.yaml`, `CHARTER.md` or `PLAYBOOK.md`, and don't take the lock.
  - Scripts go in `scripts/research33/`. Use a database copy only.
  - Commit only your document and scripts, and only under the machine notes above. Do not push.
- No look-ahead. Put the luck range next to every result, and say how many variants you tried.
- Secrets live in `.env`: never print or commit them.
- End with a short chat summary: the recommendation, what Telegram would carry under it, and the one decision Kylor has to make.

---

## Prompt to paste into the fresh session

```
Read CHARTER.md, PLAYBOOK.md and CLAUDE.md, then docs/handoffs/2026-12-01-is-it-worthless.md, and do what it says. Run git status
and git log first, and check the machine notes before touching the database (copy only). Kylor thinks the engine has become
worthless after Nov 30: be adversarial with him and with the sessions before you, and answer from the data whether any market
beats the close after Wagerhouse's price and what the engine should be. Also judge the outside ideas in the handoff (Logan
Armstrong's NFL post, the NBA handicapper leaderboards). Write docs/research/33-is-it-worth-running.md, starting with a
plain-English half page. Change nothing live, commit only your document and scripts, do not push.
```
