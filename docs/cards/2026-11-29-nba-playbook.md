# NBA playbook picks

How these are made: PLAYBOOK.md. Our team points come from the NBA game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4, props 0.25). Full-game picks: staked. Props: staked. Units: $25; A = 1 unit, B = half a unit; a $0 stake is a paper pick: do not bet it. At most one unit a game across picks and teaser legs; a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 6-10-0, -2.00 units at the grade's size (-2.43 staked), closing-line value -3.5% win chance; 0 open.

## Issued (frozen at the number shown; $0 = paper)

None open.

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-nba-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued and staked like any other B pick on the next read (decision 0027).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Over 218 (-110) | Minnesota Timberwolves at Sacramento Kings | +4.4% | 221.0 / 217.7 / 227.3 | CHECK held: Sacramento ruled out Zach LaVine (knee) at 12:50 MT today (ESPN feed), on top of Ben Simmons and Maxime Raynaud; Minnesota is without Anthony Edwards, LaMelo Ball (feed Nov 28 18:13 MT), Donte DiVincenzo and Jaylen Clark, and Rudy Gobert is questionable. Our pace-and-efficiency script does not see that two teams' lead scorers are out, which is why it sits above the market's 220.5. I found nothing saying the market has this total wrong. | `401910060|total|over` |

## Props: best of the rest (C: shown, not staked)

| Prop | Game | Edge | Why | Note | Key |
|---|---|---|---|---|---|
| Terrence Shannon Jr. under 16.5 Points (Pinnacle +106) | Minnesota Timberwolves at Sacramento Kings | +3.5% | typical outcome 12.9 against a line of 16.5; chance over: ours 48%, Pinnacle 55%; out: LaMelo Ball (+4% on the projection) | under the minimum edge | `prop|4432847|pts|under|16.5|401910060` |
| Keegan Murray under 1.5 Threes Made (Pinnacle +106) | Minnesota Timberwolves at Sacramento Kings | +1.3% | typical outcome 1 against a line of 1.5; chance over: ours 50%, Pinnacle 55%; blowout risk (spread 10) (-2% on the projection) | under the minimum edge | `prop|4594327|fg3m|under|1.5|401910060` |
| Rudy Gobert under 9.5 Points (Pinnacle -110) | Minnesota Timberwolves at Sacramento Kings | -0.4% | typical outcome 8 against a line of 9.5; chance over: ours 48%, Pinnacle 51%; out: LaMelo Ball; blowout risk (spread 10) (+2% on the projection) | under the minimum edge | `prop|3032976|pts|under|9.5|401910060` |
| Jonathan Kuminga under 5.5 Rebounds (Pinnacle +112) | Minnesota Timberwolves at Sacramento Kings | -0.4% | typical outcome 5 against a line of 5.5; chance over: ours 53%, Pinnacle 56%; blowout risk (spread 10) (-2% on the projection) | under the minimum edge | `prop|4433247|reb|under|5.5|401910060` |
| Ayo Dosunmu under 5.5 Assists (Pinnacle -166) | Minnesota Timberwolves at Sacramento Kings | -0.7% | typical outcome 4 against a line of 5.5; chance over: ours 38%, Pinnacle 42%; out: LaMelo Ball; blowout risk (spread 10) (+3% on the projection) | under the minimum edge | `prop|4397002|ast|under|5.5|401910060` |
| Bones Hyland under 2.5 Threes Made (Pinnacle -115) | Minnesota Timberwolves at Sacramento Kings | -0.8% | typical outcome 2 against a line of 2.5; chance over: ours 47%, Pinnacle 50% | under the minimum edge | `prop|4592492|fg3m|under|2.5|401910060` |
| Darius Acuff over 6.5 Assists (Pinnacle -112) | Minnesota Timberwolves at Sacramento Kings | -1.0% | typical outcome 7 against a line of 6.5; chance over: ours 52%, Pinnacle 49%; out: Zach LaVine; blowout risk (spread 10) (+2% on the projection) | under the minimum edge | `prop|5142620|ast|over|6.5|401910060` |
| Ayo Dosunmu over 2.5 Threes Made (Pinnacle +139) | Minnesota Timberwolves at Sacramento Kings | -1.0% | typical outcome 2 against a line of 2.5; chance over: ours 41%, Pinnacle 39%; blowout risk (spread 10) (-2% on the projection) | under the minimum edge | `prop|4397002|fg3m|over|2.5|401910060` |
| De'Andre Hunter under 4.5 Rebounds (Pinnacle +116) | Minnesota Timberwolves at Sacramento Kings | -1.1% | typical outcome 4 against a line of 4.5; chance over: ours 55%, Pinnacle 57%; blowout risk (spread 10) (-2% on the projection) | under the minimum edge | `prop|4065732|reb|under|4.5|401910060` |
| De'Andre Hunter over 14.5 Points (Pinnacle -130) | Minnesota Timberwolves at Sacramento Kings | -1.5% | typical outcome 16 against a line of 14.5; chance over: ours 55%, Pinnacle 53%; out: Zach LaVine; blowout risk (spread 10) (+2% on the projection) | under the minimum edge | `prop|4065732|pts|over|14.5|401910060` |

## News on this card (adjustments.yaml)

| Game | Entry | Counted? |
|---|---|---|
| Minnesota Timberwolves at Sacramento Kings | Minnesota Timberwolves -2: LaMelo Ball (ankle) is out for Sunday against the Kings (feed Nov 28 18:13 MT). Rudy Gobert (foot) is questionable and is not counted. Starter out, sized at the | NO: not applied: no Pinnacle line stored from before the news, so it cannot be shown unpriced |
| Minnesota Timberwolves at Sacramento Kings | Sacramento Kings -1.5: Zach LaVine (knee), questionable earlier, was ruled out for Sunday against Minnesota (ESPN feed Nov 29 12:50 MT; Questionable to Out on the official report). St | NO: priced: Pinnacle moved +1.5 since the news |
