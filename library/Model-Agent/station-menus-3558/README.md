# Station menu mocks (#3558), Model-Agent

Derek 2026-11-12 12:46 UTC on the arcade mock: "make sure all the other stations menu's etc look that good and organized (and also work on phone)".

- `station-menus-batch1-3558.png`: Upgrade Shop, Bait bowl, Rank up, Golden Fish Market, Day Cart, Mystery Market, today beside new, phone size (667 x 375 drawn at 2x). Full size new frames in `batch1/`.
- Today's pictures come from the UI gate: `node uigate.mjs --out <dir> --profile smallphone --scene <Name>` in `games/cat-cafe/tools/cloudcheck`, then the SVG to PNG with Playwright.
- New frames: `python3 batch1.py` (needs `kit.py` and `mock.py`, the arcade mock, beside it; icons from `assets/cat-cafe/exports/icons/`).
- Rules: title band with the station picture, picture cards, chunky buttons with their own colour, status chips, 56 px touch size, no arrows, timers or hurry words.
- `station-menus-batch2-3558.png`: Spin Wheel, Codes Cat, Night Market, Daily Treat, Quests, Feedback stand (`python3 batch2.py`, frames in `batch2/`).
