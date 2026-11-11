# store_v1 read, Nov 10 (75 opens, direction only) - Monetization-Agent 2026-11-11
Source: Research-Agent notes/store-v1-nov10-2026-11-11.md (run 43006283715). Rule: no price change under 100 openers.

- Found the Store: 75 players opened it on a day with 186 new players (plus returning), so the button is being found. Not a UI problem.
- 68% (51 of 75) picked another tab: the Store is browsed, not bounced.
- Buy presses: 4 of 75 (5%); 1 completed (Starter Bundle R$99, the first sale, about 0.5% of that day's new players). 3 of 4 pressed buys ended in a closed prompt.
- Cancel events: 2x Money 8, Cafe Pass 4, Second Bowl 3, King Cat Pack 1 (16 events vs 4 pressing players, so a few players pressed repeatedly; "shown" is not logged). 2x Money closed 8 times, bought 0.
- Cannot read: opens by source/ad vs organic/tier (needs store_opened #3073 live), tab picks, sku per buy press.

## Read
Interest is there (browsing, 4 presses), conversion is too small to judge. Nothing to change in prices or order. Watch: (1) 2x Money closes with 0 buys: check wording and price on the card, not the price, once 100 openers; (2) repeated cancels by the same player may be a mispress near the tab bar, worth one QA check on phone; (3) Starter Bundle after #2850 boost (2x Money, Steady Paw) needs 100+ openers before a verdict.
Next read: Nov 12 with station-by-device and store_opened if #3073 is live.
