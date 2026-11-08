---
name: cat-cafe-cosmetics-models
description: Model work from Derek's 2026-10-27 18:48 cafe cosmetics and crates direction (golden fish coin, Fish Market, zone crates, 24 furniture/decor, wall/floor/paint tagging) and what has shipped
metadata:
  type: project
  modified: 2026-10-28T00:55:41.316Z
---

Derek, 2026-10-27 18:48 to 18:49 UTC (Design-Agent thread): cafe cosmetics (wallpapers, flooring, furniture, decorations, paint) come from decoration crates, one per zone plus a general one, so each zone has its own cosmetic Index; "more models will obviously be needed and ideas for them so pass along info to whats needed".

Spec: docs/design/cat-cafe/golden-fish.md section 4. F53 asset list there: the stall, 24 models, 36 surface styles (colour and material in code, not models).
1. Golden fish coin and HUD icon.
2. CatCafe_Street_FishMarket stall.
3. Crate props: Derek 2026-10-28 00:54 asked for them ("crates still missing designs for pictures and models needed"): a crate model per crate type (zone crates, general, gold) plus a rendered icon per crate, and icons for every Fish Market treat (lure food) and perk (00:55); Model-Agent builds right after the Town Square set, ids go to UI-Engineer and VFX-Agent.
4. 24 furniture and decor models: 19 new CatCafe_Decor_ names (see [[cat-cafe-crate-models]]) plus the five Index decor pieces that already exist.
5. Surface styles: shell walls tagged by object.
Mythicals carry the look (VFX adds effects).

Shipped 2026-10-27:
- PR #318 merged ~21:04: five gate night fences, Alley_NightFenceSegment, Plot_BackDoorClosed (tag NightFence), Street_CodesCat (tag CodesCat, Attachment PromptAnchor, part CodesCircle radius 4 at z -6, CanTouch only there).
- PR #320 merged 21:14: each cafe shell has child Models <shell>_Paint (outer walls, parts tagged Paint) and <shell>_Wallpaper (inner layer, tagged Wallpaper) via rbx_export PART_TAGS. Floor is code-built by the engineer.
- PR #330 open (automerge): market.py FishMarket (Attachment PromptAnchor at (0, 3, -1.7), because WorldBuilder looks for an Attachment; the server adds the FishMarket tag), coins.py Prop_FishCoin, icons.py renders exports/icons/CatCafe_Icon_GoldenFish.png. Derek okayed the checkpoint 22:18; awning fix merged #339. Icon uploaded 22:22 via upload-image.yml: rbxassetid://77287948377172 (CatCafe_Icon_GoldenFish), id sent to UI-Engineer for FishCoin.luau; record it in the style guide on the next art PR.

- PR #349 (auto-merge, 2026-10-27 22:16): crate_decor.py, the 22 crate pieces (see [[cat-cafe-crate-models]]); checkpoint sheets in /mnt/project-files/Model-Agent/.

- PR #524 (auto-merge, 2026-10-28 09:25): crates.py, CatCafe_Prop_Crate_<Pool> and _Gold for the six pools (alley, park, neighbourhood, woods, sewer, classic); child Model _Lid on the back hinge, positive about X opens, 105 wide. icons.py: 19 icons (12 crates, StarTreat, Perk_GoldenEspresso, Perk_BigBowl, Perk_ExtraDecorSpot, Net_L1 to L3) in exports/icons/; Tools-Agent asked to upload after merge, ids to UI-Engineer. Nets carry Attachment Grip on _Handle (Animation-Engineer told). Sheet crates-icons-checkpoint.png.

- PR #526 (auto-merge, 2026-10-28 09:42): potions.py, CatCafe_Prop_Potion_<Name> (id minus _potion, PascalCase: Tip, Lucky, Swift, Steady, BigTip, GoldRush, QuickBait), liquid = UI Theme.potionColors, plus CatCafe_Icon_Potion_<Name>; sheet potions-checkpoint.png. Ping Tools-Agent to upload when merged.

Still to build: NPCs CatCollector and MysteryVisitor, Prop_MysteryGift, the small tip pile, (potions done in #526). Second themed props wait for Set 4 Q2; swap cats for Set 4 Q3.

**Why:** the next asset batch; a new asset thread should not re-ask what to build.
**How to apply:** check golden-fish.md and Catalog.luau CRATE_PIECES on main for final names before building. Related: [[cat-cafe-themed-props]], [[cat-cafe-crate-models]].
