# Handoff: the props model cannot see a just-signed player (Dec 14, 2026)

You are a fresh session. Read `CHARTER.md`, `PLAYBOOK.md`, decision 0060 and research 39, then this file.

## The case

Monday night, Steelers at Jaguars. Chris Rodriguez Jr. (Jacksonville's second back) is out. Jacksonville recently signed J.K. Dobbins.
Our props model (`src/engine/models/props_news.py`, `vacated`) hands a missing back's share only to backs in the team's last two games
("regulars"). Dobbins has no games for Jacksonville, so he doesn't count, and Bhayshul Tuten gets nearly all of Rodriguez's share: his
projection went from 14.3 to 23.0 carries (+55%), 76% over 13.5 against Pinnacle's 51%. Warren Sharp (a red team only, never an input)
played Dobbins over 15.5 rushing yards, because Jacksonville's second back has had 2-11 carries a week (about 6.5). If Dobbins takes those,
Tuten's real number is nearer 16-17 carries.

## The question

When a regular at a position is out and the team has a player at that position with no games for the team yet (signed, traded for, or
elevated from the practice squad), how much of the vacated share does the newcomer take? Today the answer in the code is 0.

## How to answer it (the decision 0060 pattern)

- History: nflverse weekly rosters and player stats, 2018-2025. Find team-weeks where a regular back (or receiver/tight end) was out on the
  injury report and the team had a player at the position playing his first game for the team. Measure his share against the replaced role.
- Proposed rule to test: the newcomer counts as "still playing" at the replaced role's share, scaled by a fitted rate.
- Live: the newcomer must be known before kickoff. Check what the weekly rosters (`nflreadpy.load_rosters_weekly`) or ESPN's depth chart give
  before the game. A rule that can only be known after the game does not count.
- Score it held out (fit on earlier seasons, test on 2021-2025), on what was known before kickoff, against the current rule, on carries,
  rushing yards, receptions and receiving yards, with luck ranges. Then check the move test (decision 0063) for NFL props before and after.

## Locked

- NFL props stay tracked, not sent (decision 0052's gate). No money lane changes.
- Take `engine lock` before `src/`. A rule change gets a decision note; tests must pass; units, luck ranges, plain English.
- Outside picks stay a red team. Sharp's note is why we looked, not evidence.
