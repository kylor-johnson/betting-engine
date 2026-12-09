# 0059: Tracked picks on the live picks page

Date: 2026-12-09. Kylor: "put the tracked picks on the live site too."

Replaces the line in the live page's rule (Nov 23 request, `public_page.py`) that kept paper picks off it.

- The live page (https://model-picks-fb0112.vercel.app) now also lists the tracked $0 picks, each marked **tracked**, with a dashed card
  and "would be $X" for the stake it would carry. They are graded the same way `TRACKER.md` grades them.
- The page opens on **Sent bets**; a second button shows **Tracked (no money)**. The record, net, return and closing-line value are worked
  out for the view on screen, so the tracked results never mix into the real-money record.
- Still nothing from the Wagerhouse account: no wagers, balances or "did you bet it".
- Nothing about what is sent to Telegram, staked or tracked changes.
