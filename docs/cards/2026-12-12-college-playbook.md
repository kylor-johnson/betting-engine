# College playbook picks

How these are made: PLAYBOOK.md. Our team points come from the College game-script model; our number is pulled toward the market at the playbook's starting weights (side 0.25, game total 0.35, team total 0.4). Full-game picks: tracked, not sent (issued and graded at $0; decision 0044). Props: off. Units: $25; A = 1 unit, B = half a unit; a $0 stake is tracked, not sent: do not bet it. No cap per game or on the number of bets (decision 0041); a pick Pinnacle has moved against since we first priced it is not issued.

**Record:** 32-21-0, +4.26 units at the grade's size (+1.61 staked), closing-line value +0.4% win chance; 2 open.

## Issued (frozen at the number shown; $0 = tracked, not sent)

| Pick | Game | Grade | Stake | Don't bet past | Start (MT) | Why |
|---|---|---|---|---|---|---|
| Florida Atlantic +3 (-110) | Connecticut at Florida Atlantic | B | tracked, not sent | Florida Atlantic +3 | Fri 9:00 AM | our handicap Connecticut 30.2, Florida Atlantic 33.3 (market Connecticut 34.1, Florida Atlantic 31.5). Blended at the playbook weight, our side number is 1.2 against Wagerhouse's 3; win chance 57.8% against 52.4% needed. |
| Over 43.5 (-110) | Indiana at BYU | B | tracked, not sent | Over 44 | Fri 6:00 PM | our handicap Indiana 24.8, BYU 24.8 (market Indiana 21.2, BYU 22.7). Blended at the playbook weight, our total number is 45.9 against Wagerhouse's 43.5; win chance 56.2% against 52.4% needed. |

## Best of the rest (C: shown, not staked)

CHECK rows clear the edge but our number is far from the market. The research agent writes a verdict for each one in `docs/cards/decisions/<date>-college-checks.yaml` (`key`, `verdict: clear` or `hold`, `why`, `source`; a clear also needs `because`, a positive reason the market is wrong, and `market_assumes`, what the current number already prices); a cleared one is issued on the next read like any other B pick: tracked at $0 in a tracked lane or market, staked otherwise (decisions 0027, 0044).

| Pick | Game | Edge | Our number / market / our handicap alone | Note | Key |
|---|---|---|---|---|---|
| Buffalo +11.5 (-110) | North Texas at Buffalo | +11.2% | 6.5 / 12.0 / -9.9 | CHECK held: North Texas starter Tayven Jackson (collarbone) still has no announced bowl status; previews through Dec 8 call his availability in question, and the tracker (Dec 12 10:03 AM ET) lists nothing for North Texas or Buffalo. The doubt has been public since Dec 6, so the market is pricing it. No new update. Hold. | `401874404|side|home` |
| Middle Tennessee St +4.5 (-110) | Appalachian St at Middle Tennessee St | +8.4% | 2.2 / 4.6 / -5.1 | CHECK: our number is far from the market; held until the research agent finds what the market knows | `401874407|side|home` |
| South Alabama +4 (-110) | Fresno St at South Alabama | +7.9% | 2.1 / 4.0 / -3.8 | CHECK held: No South Alabama or Fresno State quarterback, opt-out or portal news on the SportsBettingDime tracker as of Dec 12 10:03 AM ET. Bishop Davenport's return for South Alabama was reported Dec 8, so the market has it. Nothing found that the market has wrong. | `401932016|side|home` |
| Boise St +20 (-110) | Boise St at Texas | +7.3% | -15.5 / -20.4 / -0.9 | CHECK held: Texas's listed absences on the tracker (Dec 12 10:03 AM ET: Goosby, Smothers, Kanu, Black, Townsend) are season injuries the market has had for weeks, and nothing new on Arch Manning beyond the earlier precautionary sling report. No Boise State entries. Nothing the market has wrong, so hold. | `401874297|side|away` |
| Over 37 (-110) | Iowa at Tennessee | +6.6% | 39.5 / 36.7 / 44.8 | CHECK held: Tennessee's Faizon Brandon (knee) is out for the playoff game and has been public since late November; the total has sat at 36.5 to 37 since it opened. Iowa's tracker entries (DB Tyler Brown uncertain, RB Kamari Moulton out since October) are old news. No quarterback news for Iowa. Hold. | `401874296|total|over` |

## News on this card (adjustments.yaml)

No sourced news entries match games on this card. News is how a shown-only lane gets a staked pick, so an empty section in a busy news week is worth a look.

## Test lanes (tracked, not sent: $0; decision 0036; record in docs/lanes/PAPER-LANES.md)

| Lane | Bet | Price | Why |
|---|---|---|---|
| Wagerhouse trailing Pinnacle | Buffalo +12 (North Texas at Buffalo) | -110 | Wagerhouse +12, Pinnacle +11 (home spread) |
| Wagerhouse trailing Pinnacle | Over 57 (North Texas at Buffalo) | -110 | Wagerhouse 57, Pinnacle 58 |
| Wagerhouse trailing Pinnacle | Fresno St -5.5 (Fresno St at South Alabama) | -110 | Wagerhouse +5.5, Pinnacle +6.5 (home spread) |
| Wagerhouse trailing Pinnacle | Indiana +2 (Indiana at BYU) | -110 | Wagerhouse -2, Pinnacle -1 (home spread) |
