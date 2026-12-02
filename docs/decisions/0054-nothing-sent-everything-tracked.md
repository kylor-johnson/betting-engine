# 0054: Nothing sent; every lane tracked (2026-12-02)

Replaces: decision 0049 (NFL spreads and totals staked), decision 0035 (college spreads and totals staked), decision 0040 for NFL props,
decision 0019 and 0048's money state for teasers (tickets keep underdog legs only), and the news-pick staking of decisions 0029 and 0044.
Names CHARTER drift guard rule 7: lane states change before their review dates (NFL Jan 5, college about Jan 12) because Kylor asked.

Kylor, Dec 2, after the eight model critiques and the reviewer's summary: "until this model is dialed then nothing is sent and just
tracked so we can learn."

## Evidence (Dec 2, `docs/handoffs/2026-12-02-critiques/_review.md`)

- NFL spread script, 842 games it never saw (2023-26): weight against the close −0.43 ± 0.14; the picks the live rule would have staked
  went 6-23.
- NFL total script: walk-forward weight 0 in 6 of 8 seasons; live rule 22-34 in 2023-26.
- College spreads +0.03 and totals +0.12 ± 0.13 of weight over the close; the totals lane only bets overs on low totals.
- NFL props cannot reach the 4% bar at their weight; NBA lanes were already tracked.
- The QB news path counted a non-event (Caleb Williams back to Active after a precautionary X-ray) as 2 points of fresh news, so news
  picks are not trusted either until it is fixed.

## What changes

- `playbook.sports.NFL`: `full_game: paper`, `news_picks: false`, `props_stake: false`.
- `playbook.sports.College`: `full_game: paper`, `news_picks: false`.
- `teasers.real_money: false`.
- Every pick is still issued, frozen and graded at $0, named in the 9am recap, and kept on the tracker, so the record keeps growing.
- Picks already sent stand and are graded as sent (Jaguars +3, half a unit, Dec 2).
- No weights, thresholds or models change here (decision 0041).

## Way back

A lane is staked again only by a new decision note, on a model that beats the close on games it never saw and on its tracked record,
with Kylor's yes. The point of view on what to rebuild is `docs/handoffs/2026-12-02-direction.md`.
