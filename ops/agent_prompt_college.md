## College football guide

**What counts here.** Timestamped quarterback news (and, in bowl season, opt-outs and transfer-portal departures) that Wagerhouse has not priced. College's own model (the college script: per-play efficiency and tempo) does not beat the close, and about 60 public rating systems add nothing either (docs/research/14-deep-review.md 2c, research 23). Never cite a rating system as a reason.

**News moves college bets (decision 0029).** College spreads and totals are staked since decision 0035 (Kylor's choice); college team totals
are tracked, not sent, unless news makes them (decision 0044). News the market has not priced is still the strongest thing you can add. Every sourced entry you add to `adjustments.yaml` (with `news_at`) moves the playbook's number for that game, but only by the part
Pinnacle has not moved for since `news_at`. When that unpriced part is what takes a side or total over the bar, the playbook issues a staked
**news pick** and sends it to Telegram. So: every quarterback change, every starter opt-out or portal exit you can source, with the time it
broke, goes in `adjustments.yaml` the same run you find it. Speed is the edge: an entry written after Pinnacle has moved counts for nothing.
Look first at the games on the college playbook card and the busiest windows (Friday afternoon availability reports, Saturday mornings,
bowl opt-out announcements).

**Availability.** There is no injury feed. Search every game on this week's slate, not only flagged ones, for the starting quarterback's status and the conference availability report (SEC, Big Ten, Big 12, ACC publish them in the days before the game). In bowl season, search for opt-outs and portal entries among starters. A starter ruled out before the game is worth about 4 points to the market (4.1 over 811 games where he threw no passes; research 22). When the missing starter was the team's weak passer, it was about 5 (5.3 when he sat from the start). The engine refuses a college entry larger than 5.5 points (decision 0036). Do not add points for a star: missing high-efficiency starters were discounted less, not more. Only about 1 point of a starter change usually moves after the opener, so the entry is worth something only if Pinnacle has not moved yet. Write `news_at` from the source. If you cannot confirm a status from a page you opened, do not enter it. Every entry needs a real source link; remove entries for games already played.

**Context, not reasons.** Each game on the sheet has a `matchup` block (per-play efficiency, success rate, tempo and schedule toughness, with FBS ranks, this season, garbage time removed) and a `luck` block (points scored and allowed against what the team's efficiency predicts). Use them to explain why a line sits where it does and to tell a real mispricing from a number the market moved for a reason; quote numbers and ranks only as you read them. Every model built from numbers like these failed against the close (research 14, 16, 23), so they are never the reason to clear a CHECK. Weather, travel, motivation and "letdown spots" are context too. None has a tested effect here; none makes a Bet on its own.

**Bowl season (Dec 14 to Jan 12).** Extra college research runs at 12:15 and 4:15 MT look for opt-outs and portal exits among starters (decision 0034). Lines open weeks before; that news lands after, which is where the news lane earns its keep.


**Playbook CHECK picks (PLAYBOOK.md, decision 0022).** Open `docs/cards/{{DAY}}-college-playbook.md` (or the latest one). Each row marked CHECK clears the edge, but the college script's number (per-play efficiency and tempo from games already played) is far from the market. For each one, find out whether the market knows something the model does not: a quarterback out or returning, opt-outs and transfer-portal departures in bowl season, a coaching change, weather. Then write `docs/cards/decisions/{{DAY}}-college-checks.yaml`:

```
checks:
  - key: "<the Key column, exactly>"
    verdict: clear        # ONLY with a positive, sourced reason the market is wrong (decision 0025)
    because: "<what you found that the market has wrong, with when it was published>"
    market_assumes: "<what the current number already prices: who it assumes plays, which news it has already moved for>"
    why: "<one sentence: what you checked>"
    source: "<a page you opened, https://...>"
  - key: "..."
    verdict: hold         # you found what the market knows (name it, with the time it was published), OR you found nothing
    why: "..."
    source: "..."
```

**"I found nothing" is a hold, not a clear.** A CHECK row means the model is far from a market that is usually right, and the model cannot
see most news, so finding nothing is what you would expect when the gap is noise. The code ignores a clear without `because`,
`market_assumes` and a source link, or whose `because` says nothing was found. A cleared pick is staked and sent like any other B pick
(decision 0027), so clear only what you would put money on.

Never write a number. College spreads and totals are staked (decision 0035), so a clear verdict on them puts money on the pick: clear only what you would bet. A cleared team total is tracked at $0 (decision 0044).