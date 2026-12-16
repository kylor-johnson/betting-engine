# 0052: NBA props tracked, not sent (2026-12-02)

Replaces: decision 0040 for NBA props (staked since Nov 24). Names CHARTER drift guard rule 7: the lane's state changes before its
300-pick yardstick because Kylor asked, on the evidence below.

Kylor, Dec 2, asked for a review of the NBA model "as that one has been failing ... is there anything to learn or tune, or should we
wait until the model tracks more picks?", then on the recommendation: "yes to both, stop nba props and run the research".

## Evidence (Dec 2)

- All 2,796 graded NBA props the model priced (first read of each, both model versions): the mix of model and Pinnacle that predicts
  results best gives the model about 5% (log loss 0.6843); Pinnacle alone 0.6844; the live 25% blend 0.6851 (worse than Pinnacle alone);
  the model alone 0.7017. On the current model version alone, Pinnacle alone is best.
- The model leans to unders: 45.2% chance of the over on average, 48.9% hit, Pinnacle 49.1%. Correcting the lean (learned on the first
  half of the props, tested on the second) still leaves the model adding nothing.
- The 959 graded tracked disagreements (5%+ gaps) claimed a 12.4% edge, went 485-474 (50.6%), −36.8 units [corrected Dec 16, elite plan item 2: the engine's own record is 476-483, −63.8 units (Dec 2 review, finding F6); the verdict is unchanged], and Pinnacle moved toward them
  by 1.7 points of chance by the close. A 10%+ claimed edge did no better than 5%.
- Sent NBA props: 3-2, +0.7 units, −3.0% against the close on 5.

Waiting would not change it: the model's own priced props are already 2,796 against the charter's 300-pick yardstick. Tuning means a
weight near 0, which is no picks.

## What changes

- `playbook.sports.NBA.props_stake: false`. NBA props are still issued, frozen and graded at $0 and named in the 9am recap. The 5%+
  disagreements keep being tracked. Nothing NBA reaches Telegram as a bet until a lane comes back.
- Nothing else: NFL props stay staked, the NBA full-game Jan 15 check stands, no weights or thresholds change.

## Way back

Research 35 (NBA player value, started the same day): if a measured value for each player makes an engine-priced NBA news path work
like decisions 0050 and 0051, that is a new decision. NBA props come back only on a new model that beats Pinnacle on props it never saw.
