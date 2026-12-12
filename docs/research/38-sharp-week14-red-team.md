# Research 38: Warren Sharp's Week 14 Colts plays, checked against our data (Dec 12, 2026)

Kylor sent two Sharp write-ups (Jonathan Taylor over 71.5 rushing yards; Colts +3 -115) and four sharpfootballanalysis.com pages
(injury impact, injury report, props, referees). Question: can we rebuild his inputs from free data, and does any of it belong in the
model? Sharp is a red team here, never an input (standing rule). Script: `38-sharp-week14-check.py`.

## What our engine already said

- **Colts +3:** the engine had it too: a B-grade pick, tracked (not sent). Our number Eagles by 2.6 after the blend, Wagerhouse -3,
  Pinnacle -2.5; 55.1% to cover against 50% needed. It is also on the "Wagerhouse trailing Pinnacle" paper lane.
- **Taylor:** our props model leaned the other way (under 77.5, ours 65% vs Pinnacle 47%). NFL props are tracked because our model
  has not beaten Pinnacle, so this disagreement counts for little.
- **What actually happened to the line:** Pinnacle opened Taylor at 72.5 (Thu 9am MT). After McGowan's Thursday DNP the over went
  -114 → -128 by 4pm, and the line was 77.5 by Fri 9am. A ticket at 71.5 beat the close by about 6 yards. That is the real evidence
  for Sharp on this play, and it is the same edge research 34 found for us: being early on practice-report news.
- **Our model was slow on McGowan.** It only counts teammates listed Out/Doubtful, so his DNP (Thursday) did not move it; it added
  McGowan on Saturday, at +2%. McGowan took 3-12 carries a game in Weeks 2-11; with him out (Weeks 1 and 12) Taylor had 19 and 21.
  The boost uses McGowan's season-long share, which understates a backup whose role grew.

## His claims, rebuilt

| Claim | Free data? | Our check |
|---|---|---|
| Losing team off a bye after Week 12: 18-29-2 ATS; 5-17-1 vs a losing opponent; 68% overs | Yes (nflverse schedules) | 13-24 ATS (35%, luck ±16%); 3-14 vs a losing opponent; overs 22-17 (56%). Reproduces, but 39 games, one slice of many, and late byes barely existed before 2014. It also points **against** the Colts, the side he bet. Not an input. |
| Referee over/under and home-cover records | Yes (nflverse referee per game) | Refs with a 55%+ over rate over the prior three seasons went 49.3% over the next season (446 games); 45%-or-less refs 49.9%. Home-cover refs 50.6%. **No carry-over: nothing to use.** |
| Taylor 4.9 YPC with Richardson vs 4.6 without | Yes (play-by-play) | 5.1 vs 4.6 on 116 carries; inside luck; EPA per rush is *worse* with Richardson (-0.06 vs -0.01). Over 71.5 in 5 of 6 Richardson starts vs 22 of 37 others. Suggestive, small. |
| Snap share / backfield touches when McGowan out | Yes (snap counts, play-by-play) | Confirmed (see above). This is the usable part. |
| Air yards per attempt, throws outside the numbers, deep-pass EPA allowed, red-zone rates, QB designed runs | Yes (play-by-play `air_yards`, `pass_location`, `qb_scramble`, `yardline_100`) | Rebuildable. Our ratings already contain team efficiency; matchup splits on 3-game samples are noise until shown otherwise. |
| Coverage shells (Cover-2 rate, MOFO open/closed splits) | **Only through 2025** (nflverse participation; 2026 not released) | Can't use for the current season for free. |
| Yards before contact | Yes (nflverse PFR advanced stats, current season) | Not loaded yet. |
| Route participation, targets per route (props page) | No (Fantasy Points Data Suite, paid) | Out of scope (no paid data). |
| Injury "betting impact" pages | Practice report yes (we read it) | The pages give no point values; they are prop write-ups. |

## What is worth doing (none of it changes a money lane by itself)

1. **Practice-report news for props:** let a teammate's DNP/limited trend (not only Out/Doubtful) move a projection, and weight the
   absent player's *recent* share, not season-long. Test walk-forward against Pinnacle's close on 2018-2025 injury reports before
   use. Needs Kylor's yes (tuning, decision 0041).
2. **Record a "Pinnacle moved after practice report" signal** for props the way decision 0051 does for QBs, to measure whether we
   are ever early.
3. Drop: referee trends, late-bye trends, coverage matchups (no free current data).
