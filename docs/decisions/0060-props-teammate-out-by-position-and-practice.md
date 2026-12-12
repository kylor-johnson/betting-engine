# 0060: NFL props: a missing teammate's work goes to his position, and practice reports count

Date: 2026-12-12. Kylor: "do it" (research 38's proposal, after Warren Sharp's Jonathan Taylor play).
Evidence: research 39. Replaces the teammate-out rule in `props_news.py` (research 06) and the props sheet sentence built from it.

What changes, NFL props model only:

1. **History counts only injury absences.** A regular who missed a game counts as out only if he was on that week's injury
   report. Before, every missing regular counted, and about 1,600 running-back games where a back sat healthy (benched, cut,
   scratched) hid the effect: when an injured back with a big share is out, the other backs got 1.41x their projected carries.
2. **Same position group.** A back's carries go to the other backs; a receiver's or tight end's targets to the receivers and
   tight ends. Not to the whole roster.
3. **Recent size.** The missing player's share is the larger of his season-long share and his last two games.
4. **Questionable teammates count in part.** A teammate listed Questionable counts as out at the share of earlier seasons'
   Questionable regulars who then sat, by his last practice (nflverse practice report): did not practice 58%, limited 33%,
   full 25%, unknown 40% (2018-2025; refitted each season on seasons before it).

Held-out test, 2021-2025, scored only on what was known before kickoff (the injury report): better than the old rule on carries,
rushing yards, receptions and receiving yards, in every season. Clear of the luck range on three of the four. The gains are small
(about half a percent of probability error), and largest on carries.

What does not change: NFL props stay tracked (not sent) until they beat Pinnacle's close (decision 0052's gate). No money lane
changes. A Thursday DNP before any game status is still not counted: the history only holds the final report, so that case
cannot be tested.

For Taylor this week, the McGowan effect goes from +2% to +7% on rushing yards and +11% on carries.
