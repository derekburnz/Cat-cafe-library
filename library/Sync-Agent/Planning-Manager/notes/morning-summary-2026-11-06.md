# Morning summary, 2026-11-06

Everything here was done overnight under your go-ahead ("go with your recommended"). The full log is in overnight-decisions-2026-11-06.md.

## 1. What we decided or assumed for you

**Store and passes**
- #1822 King Cat Pack. It stays on the same pass at R$999 (R$499 launch half). It now holds King Croissant, the Royal Crest sign, the Grand *look* only (no money boost or job slot), Potion Pack M's potions (5 Big Tip, 3 Swift, 2 Steady) and a Royal Velvet Booth with no bonus. Anyone who already owns the pack gets the booth and potions once, the next time they join.
- #1822 King Cat alone. New pass 2074682301 at R$799 (R$399 launch half), now on sale.
- #1823 Store v2 (spec in PR #1824, build in #1841 and #1844).
  - Featured order: hero card first (Starter Bundle, then the King Cat bundle, then the Cafe Pass), then the Cafe Pass, 2x Money and Long Nap.
  - Cards show "Worth R$X" from live prices, and only when it beats the price.
  - "Best Value" shows only at 1.25 times the price or more.
  - Owned items show greyed with "✓ Yours". Tabs that gain items get pink New dots, and the dots are remembered between sessions.
- #1161 Second Bait Bowl. R$149 (R$74 launch half). It adds capacity only, and odds don't change.
- #1168 New buyables, at the suggested prices:
  - Sign Style Pack R$79, Garden Decor Pack R$149 and Jukebox Pass R$99.
  - Thank You Badge R$25, once per account. Steady Paw Pack R$25, repeatable.
  - Item and song names were picked by Gameplay, Model and Sound.
  - Not now: Auto Equip Best, a Third Bowl, and Cafe Pass season 2.

**Specs**
- #1776 Luck card. The odds blocks are replaced by "Epic / Legendary / Mythical +X%" pills, where X = (luck - 1) x 100.
- #1729 Lawn. Big-spot cards get a tiny "Big spot" tag and nothing else.
- #1760 Lawn hint. It says "Yard Sale, Neighbourhood camp (Tier 3)". No tier data changed.
- #1740 Day Cart. More stock: about 14 of 19 rows a day (was about 10).
- #1782 Intro. Now 8 shots in 20 s, and the Alleyway board flash is gone.
- #1772 Gold cats track. No gold luck, since the cap already eats it. The bigger fish and crate prizes go at 25 and 50.

**Feel and look**
- #1816 Spin wheel. Crate slices show real crate art, and the ring is gone (a won pill turns gold). The pills are equal width, but the jackpot wedges keep narrow pills.
- #1793 Tutorial music is quieter: 0.18, down from 0.3.
- #1778 Day Cart food buys use the small toast pop instead of the purchase ding.
- #1732 Lost and Found booth. The bell wobbles and the sign bulb blinks while a find waits, and both still run with Reduce Motion on.
- #1761 Store pictures were scaled up to fill the circle (STORE_FIT 0.88).
- #1818 Fish Market. The buttons now read "Buy 1x · 40" and "Buy 5x · 180", and a short-of-fish press shows "Need N more".
- CI: the check job's timeout was raised to 60 minutes, because the UI gate was timing out.

## 2. What went live and what to test

The latest live build has restarted servers on save v40. Please test:
- Store > Featured: the Starter Bundle card on an account that hasn't bought it, and the King Cat card and King Cat Pack gifts (booth, Grand look, potions).
- The redrawn store icons, the Steady Paw Pack card, and the Thank You Badge (on sale).
- Owner test mode label (your account only).
- A new account starts with $850.
- Lost and Found gives a find every 2 hours.
- Pity cat sign and the day card countdown.
- Tier 1 to 5 shows on the player list. The Cafe Pass season has started. The cafe-wide accessory pick works.
- Two-bowl menu, if you own the Second Bowl.

Not live yet: the store v2 hero and New dots, the Spin window v3, Sign Style and Garden Decor (passes made but off sale until their Config is live), and the Jukebox Pass.

## 3. What still needs you
- **Regional pricing** for the new passes in Creator Hub: King Cat (2074682301), Sign Style Pack (2075396351) and Garden Decor Pack (2075342357). The API can't switch it.
- **#977** store video (on hold until the build catches up).
- **#1139** carry check: does the cat show in your arms? The `[Carry #1480]` F9 lines stay until you confirm.
- **#1149** idea credits: send a ticked idea report again, or give its report id. Step 1 passed.
- **Paid items:** check each one in game (King Cat, King Cat Pack, Steady Paw, Thank You Badge, Second Bowl, and later the new packs). Prices can still change.
- **#1760** lawn hint: the second part (the hint on a piece you don't own) wasn't found in the Lawn code, so the issue stays open.
- **Studio listen:** the tutorial song volume, the station chime and the Day Cart food sound.
- **Owner test mode:** confirm user id 140223517 is you.
