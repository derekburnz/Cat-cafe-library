---
name: cat-cafe-crate-models
description: F53 crate furniture/decor model names, decor spot rules, crate_decor.py status and the Fish Market stall contract the server clones (2026-10-27)
metadata:
  type: project
  modified: 2026-10-27T22:06:54.183Z
---

Gameplay-Engineer, 2026-10-27 20:38 (F53 in PR #316): the server clones crate pieces by name from ReplicatedStorage.Assets (CatCafe_Decor_ plus the piece name without spaces) and shows placeholders until the models land.

22 models in `assets/cat-cafe/blender/crate_decor.py` (built 2026-10-27 ~22:00, PR from branch assets/crate-decor): the 19 new pieces MilkCrateStools, RetroJukebox, JarLights, PicnicTableSet, DuckFountain, BlossomTree, PorchSwing, IceCreamCounter, BicyclePlanter, LogStools, HollowLogBooth, LanternStump, CrateShelf, BathtubSofa, RubberDuckRow, BistroSet, VelvetBooth, HangingPlants, CatTreeTower, plus the three Index Epics that only had code placeholders: MailboxPlanter, MushroomLamp, PipeFountain. MuralPrint and ParkBench were already in decor.py. No _Gold decor models are needed: F54 stopped Index prizes giving decor and nothing in code looks up a decor _Gold.

Decor spot rules: spots sit 1.4 studs off a wall, so a piece keeps to about x ±2 and z ±1.25 around a base-centre pivot, front -Z; tall is fine. CatCafe_Decor_ never collides. `_Glow` Neon, `_Water` Glass 0.3, `_Glass` Glass 0.45. BlossomTree's flowers are the child Model `CatCafe_Decor_BlossomTree_Canopy`; VFX PR #341 drops petals from any child model ending Canopy.

Fish Market: `CatCafe_Street_FishMarket` at street plaza x -8.5, z 64, rotY -90, pivot base centre, front -Z, with an ATTACHMENT named PromptAnchor (the relay said Part; WorldBuilder looks for an Attachment); the server tags it FishMarket. Merged #330, awning fix #339.

Wallpaper and paint: shell parts named <shell>_Paint / <shell>_Wallpaper, tagged by rbx_export PART_TAGS (merged #320); the floor is code-built and tagged by the server.

**Why:** names must match Catalog or the server keeps placeholders; a new asset thread should not redo the scope.
**How to apply:** check Catalog.luau CRATE_PIECES on main before naming; Mythical pieces get a VFX effect via a DecorId attribute set by the server. Related: [[cat-cafe-cosmetics-models]].
