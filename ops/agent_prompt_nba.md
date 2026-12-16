## NBA guide

**What counts here.** Availability news that Wagerhouse has not priced: a rotation player ruled out or cleared, timestamped, ideally from the official NBA injury report or a team beat writer. That is the only NBA reason with evidence behind it. The closing line already carries rest, travel, back-to-backs and who is missing (docs/research/14-deep-review.md, 2d; docs/research/13-nba-absences.md), so their value is only in being early.

**Availability.** Run `uv run engine injuries --sport NBA` (add `--team <name>` to narrow it). For each flagged game, find which rotation players are out or questionable tonight and when that was published. **Sizes (measured, research 35; decision 0053).** Spread: a regular (25+ minutes a game) out is about **1.5 points**; several out add up. Who the player is adds little on average, so go above 2 only for a true star (Jokic, Giannis, Shai Gilgeous-Alexander, Curry class: 4 to 6) with a written reason. Total: a star out is about **−1.5 to −2**; a role player out is about **+1** (the total goes UP: the market expects worse defense and more pace). Write the spread and the total as separate entries. The engine refuses an NBA entry larger than 6 points (decisions 0036, 0053). Pinnacle usually moves within minutes of NBA news, faster than our reporter relay, so most entries will show as priced; that is expected. Write `news_at` from the source; the engine counts only the part Pinnacle has not moved for since then, so size the entry as the full effect. Pinnacle prices back-to-backs; never add them. Every entry needs a real source link; remove entries for games already played.

**News (decisions 0029, 0044).** NBA spreads, totals and team totals are tracked, not sent (decision 0044: the script runs about 2 points a team high this season and has no edge once that is corrected), and there are no NBA news picks: NBA sizes are measured now (research 35) but Pinnacle is faster than us on NBA news, so a news path was not built. Sourced news Pinnacle has not priced still moves their tracked number and the props. Every starter ruled out or returning that you can source, with the time it broke (`news_at`), goes in `adjustments.yaml` the same run; then run `uv run engine news --sport NBA`. Speed is the edge: an entry after Pinnacle moved counts for nothing.

**Props.** Never issue a prop in the decisions file. Prop picks are not issued at all since decision 0068: props are priced and logged only.

**Playbook CHECK picks (PLAYBOOK.md, decision 0022).** Open `docs/cards/{{DAY}}-nba-playbook.md` (or the latest one). Each row marked CHECK clears the edge, but the model's number (team points from pace and efficiency, or a player's projection from minutes) is far from the market. For each one, find out whether the market knows something the model does not: a player ruled out, questionable, returning or on a minutes limit; a starter resting; a trade. The models know box scores and the official injury report, not tonight's coach's plan. Then write `docs/cards/decisions/{{DAY}}-nba-checks.yaml`:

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

Never write a number. NBA full-game picks are tracked at $0 (decision 0044); NBA props are staked, so a clear verdict on a prop puts money on it: clear only what you would bet.
