---
name: store-v2-and-packs-2026-11-13
description: Derek's Nov 13 store asks: themed outfit packs (Stylish, Winter, Chef, Space), white i breakdown, Mystic token side panel, 4-per-row shop grids
metadata:
  type: project
  modified: 2026-11-13T21:01:10.230Z
---
Derek 2026-11-13 19:40 to 19:55 UTC asked for:
- **Mystic Pool token offer:** a side panel with a small X, not a pop-up over the card (#4006, in PR #4017). The X hides it for the session.
- **Shop grids:** "4 per row" for the Day Cart and Night dealer (#4007, in #4017, Components/GridFit).
- **New Store menu** that helps sales.
- **Themed outfit packs:** each pack is a full outfit plus decor, at R$99, with art in the store, a pass icon and a white i button for the full breakdown. Decor pieces give +25%, wearables +15%; he wants a pack to read "+100% money total".

Design-Agent draft (picture: Design-Agent/for-derek-2026-11-13/store-v2-draft.png, sent 20:20 UTC as a decision card):
- A Packs tab with four packs:
  - **Stylish:** club banner, disco ball, suits and ties, shades.
  - **Winter:** snowy banner, Cocoa Stand decor, coats, bobble hats.
  - **Chef:** bakery banner, pastry case, aprons, chef hats.
  - **Space:** star banner, rocket lamp, space suits, helmets.
- Each pack is +25% per decor, +15% per wearable and +20% for the full set.
- Cat Accessories and Uniform Styles drop from 149 to 99.
- 2x Money and the newest pack move up front on Featured. A Sale row names the halved items.
- Codes stays in the Store.
- Money ladder prices follow Growth's private plan. Nothing changes until Derek OKs.

Derek approved the draft ("the store draft looks good with me"). Pack art and icons by Model-Agent (cats close up in the fits, per Derek): Model-Agent/for-derek-2026-11-13/packs/, image ids in image-ids.md there (uploaded 21:00 UTC Nov 13). Models in PR #4031. Build issue #4026, after the 22:00 restart.

Also: Derek's cutoff is 21:10 UTC Nov 13 for non-event merges before the 22:00 restart.

**Why:** Derek's own asks. Halved passes sold nothing, which points to a visibility problem, not price.

**How to apply:** build the packs only after his OK. Wearables go on the head or face, never the neck. Model-Agent makes the art and icons, and Gameplay-Engineer checks how the bonuses stack. Related: [[menu-theme-black]], [[growth-agent-lane]].
