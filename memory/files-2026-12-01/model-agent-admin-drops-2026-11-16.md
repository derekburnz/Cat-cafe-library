---
name: model-agent-admin-drops-2026-11-16
description: Model-Agent's Nov 16 afternoon PRs (Tier 3 two Rares, Rummage Bin reach, golden crate drop, Fish Fountain, phone lag issue), what each waits on and how the drops now work
metadata:
  type: project
  modified: 2026-11-16T17:04:42.402Z
---

Model-Agent work from Derek's asks on 2026-11-16 (15:49 to 16:52 UTC), state at 17:05 UTC.

- **#4853** (Closes #4844): Tier 3 rank up needs 2 Rare or better instead of 1 Epic. Review-QA passed, armed.
- **#4865** (Closes #4862): Rummage Bin. East bench out of the Alleyway camp model, `Config.BinPadRadius` 4 to 7, `RummageBin.RANGE_STUDS` 10 to 16. Code pass; arm after Sync's Studio look at the ring.
- **#4891** (part of #4888): Crate Drop. New model `CatCafe_Prop_Crate_Drop` (Derek OK'd the look 16:57 UTC). In `AdminDropService` the crate is Model `AdminCrate` with an unseen solid `Box`, child `Art`, a "!" billboard, and a 0.2 s server loop that opens it for the nearest player within 7 studs. Code pass; arm after the Studio run. Motion-FX's grab pop is #4893.
- **#4897** (Closes #4889), stacked on #4891: Fish Fountain. Models `CatCafe_Square_FishFountain` and `CatCafe_Prop_GoldenFish`. Fountain (`AdminFountain`) at (26, 28) in the Town Square while the event runs; fish land round it on ray-checked ground; `AdminFish` part keeps its name and attributes with the model as child `Art`; pickup within 4.5 studs on the same loop. Spot not seen in Studio.
- 17:37 UTC: #4891 passed Sync's Studio run and is armed. #4897 waits on its Studio run, then arm (stacked on #4891).
- **#4906** (art half of #4900): Eclipse Treat icon (`Icon_Clean_EclipseTreat` 101916822452098), Royal Feast icon (`Icon_Clean_RoyalFeast` 133381821214039), bowl model `CatCafe_Item_EclipseTreat`, `ShopIcons.catFood` picture lookup. Design's #4903 has the Catalog rows; whichever merges second fixes the `eclipse_treat` spec line and asset name. Previews in `Model-Agent/late-game-foods-2026-11-16/`.
- **Bacon thumbnails** (Derek 17:11 UTC): Home thumbs A and D and the video poster now use Roblox's real bacon avatar, cut from Sync's Studio shots (`Review-QA-Agent/bacon-2026-11-16/`, magenta key script `home-thumbs-2026-11-16/src/key.py`). Old ones in `old-blocky-player/`. Build needs `EV_FONTS` and `FA_EV` pointed at `Model-Agent/store-and-ads/update-2026-11-12`. Never use our blocky player on store pictures again.
- **#4857** phone lag: no runaway loop found by reading; candidates on the issue. Waits on Sync's Studio stats read and Growth's FPS by device (Tue Nov 17 12:00 UTC read).

**Why:** `Touched` only fires as a touch starts, which is why crates and fountain fish often did nothing; pickups are now server proximity checks.

**How to apply:**
- A `build_all.py --only X` run rewrites the whole `manifest.json`, `gates.md` and the `docs/concepts` sheets: restore those from git and patch in only the changed asset's rows (and the header count).
- Previews: `Model-Agent/crate-drop-2026-11-16/`, `Model-Agent/fish-fountain-2026-11-16/`. This thread is at its 24 attachment cap; the coordinator posts pictures.
- Derek banned the wooden crate with the gold cat coin icon (rule added to `Model Agent.md`).
- Related: [[model-agent-state]], [[admin-events-lane]].
