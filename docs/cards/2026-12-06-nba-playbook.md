# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: tracked, not sent (issued and graded, not staked; decision 0025). Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 12-12-0, -0.35 units at the grade's size (-2.50 staked), closing-line value -2.6% win chance; 0 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Sacramento Kings +14.5 (-110) | Sacramento Kings at Denver Nuggets | +0.7% | -13.6 / -14.9 / -9.7 | under the minimum edge | `401937102|side|away` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| De'Andre Hunter under 15.5 Points (Pinnacle -133) | Sacramento Kings at Denver Nuggets | +0.1% | typical outcome 12 against a line of 15.5; chance over: ours 43%, Pinnacle 47%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|4065732|pts|under|15.5|401937102` |
| Aaron Gordon under 11.5 Points (Pinnacle +111) | Sacramento Kings at Denver Nuggets | -0.2% | typical outcome 10 against a line of 11.5; chance over: ours 53%, Pinnacle 56%; out: Spencer Jones; blowout risk (spread 15) (+2% on the projection) | under the minimum edge | `prop|3064290|pts|under|11.5|401937102` |
| Darius Acuff under 7.5 Assists (Pinnacle -124) | Sacramento Kings at Denver Nuggets | -0.4% | typical outcome 6 against a line of 7.5; chance over: ours 45%, Pinnacle 48%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|5142620|ast|under|7.5|401937102` |
| Keegan Murray under 12.5 Points (Pinnacle -126) | Sacramento Kings at Denver Nuggets | -0.7% | typical outcome 10 against a line of 12.5; chance over: ours 45%, Pinnacle 48%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|4594327|pts|under|12.5|401937102` |
| Nikola Jokic under 44.5 Pts & Rebs & Asts (Pinnacle -110) | Sacramento Kings at Denver Nuggets | -0.8% | typical outcome 41.5 against a line of 44.5; chance over: ours 48%, Pinnacle 51%; out: Spencer Jones; blowout risk (spread 15) (-5% on the projection) | under the minimum edge | `prop|3112335|pra|under|44.5|401937102` |
| Domantas Sabonis under 30.5 Pts & Rebs & Asts (Pinnacle -102) | Sacramento Kings at Denver Nuggets | -0.9% | typical outcome 27.8 against a line of 30.5; chance over: ours 50%, Pinnacle 53%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|3155942|pra|under|30.5|401937102` |
| Domantas Sabonis under 4.5 Assists (Pinnacle +117) | Sacramento Kings at Denver Nuggets | -1.2% | typical outcome 4 against a line of 4.5; chance over: ours 55%, Pinnacle 57%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|3155942|ast|under|4.5|401937102` |
| Darius Acuff under 35.5 Pts & Rebs & Asts (Pinnacle -115) | Sacramento Kings at Denver Nuggets | -1.3% | typical outcome 32.2 against a line of 35.5; chance over: ours 48%, Pinnacle 50%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|5142620|pra|under|35.5|401937102` |
| Keegan Murray under 4.5 Rebounds (Pinnacle -118) | Sacramento Kings at Denver Nuggets | -1.4% | typical outcome 4 against a line of 4.5; chance over: ours 47%, Pinnacle 49%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|4594327|reb|under|4.5|401937102` |
| Domantas Sabonis under 13.5 Points (Pinnacle +107) | Sacramento Kings at Denver Nuggets | -1.4% | typical outcome 13 against a line of 13.5; chance over: ours 53%, Pinnacle 55%; blowout risk (spread 15) (-7% on the projection) | under the minimum edge | `prop|3155942|pts|under|13.5|401937102` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.
