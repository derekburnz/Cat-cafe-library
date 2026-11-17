---
name: cat-cafe-f101-rally-hooks
description: Model-Agent's F101 Rescue Rally board, bunting and proposed Rally Crate rows (PR #759), as relayed 2026-11-02 08:46 UTC
metadata:
  type: project
  modified: 2026-11-02T09:41:55.193Z
---

F101 Rescue Rally models, Model-Agent PR #759 (auto-merge on).

- CatCafe_Square_RallyBoard: pivot base centre at y 0.1, front -Z. Place at Layout (15, 0.1, 12) turned 30 degrees (faces the spawn, NE quarter of the square, off the lane and the cannon lines). Its Screen part (10 x 4, Front) takes the UI's SurfaceGui.
- Bunting: during a Rally swap CatCafe_Square_RallyBunting and _RallyBuntingShort in at the edge bunting's ten placements (same pivots, spans and _Pennant models).
- Rally Crate (Classic mix) proposed CRATE_PIECES rows, models built to these names:
  - wallpaper C Pennant Wall (217,72,59) Fabric "Red felt like a team pennant."
  - wallpaper R Team Banner (47,62,92) Fabric "Deep navy banner cloth for the big game."
  - floor C Running Track (196,84,62) Rubber "Springy red track, made for zoomies."
  - floor C Gym Floor (214,170,110) WoodPlanks "Polished boards that squeak under paws."
  - paint C Team Stripes (60,125,217) SmoothPlastic "Bright blue trim in the team colours."
  - paint M Trophy Gold (255,201,77) Foil "Shines like a first-place cup."
  - furniture R Bleacher Bench, furniture E Trophy Shelf, decoration R Cheer Bunting, decoration L Victory Podium (models CatCafe_Decor_<Name>)
  - door C Medal Door (CatCafe_Door_Medal _Front/_Back), catflap R Finish Line Flap (CatCafe_CatFlap_FinishLine)

- Model-Agent 09:16, PR #766 (assets only): styles CatCafe_Style_PennantWall, _TeamBanner, _RunningTrack, _GymFloor, _TeamStripes, _TrophyGold; decor CatCafe_Decor_BleacherBench, _TrophyShelf, _CheerBunting, _VictoryPodium (cup is child Model _Trophy_Spin); door set "Medal" (CatCafe_Door_Medal_Front/_Back, in doorsets.SETS); flap "FinishLine" (CatCafe_CatFlap_FinishLine, in FLAPS); crate CatCafe_Prop_Crate_Rally with the usual _Lid hinge and NO golden twin (crates.NO_GOLD). style_icons.py uses a PENDING copy of the six style rows until Catalog rows with the same ids land; the Catalog rows win, so colours, materials and rarities may change.

- VFX-Agent 09:41 (#772): the Rally Crate's Catalog crate row needs area "rally" (Logic.crateModelName builds CatCafe_Prop_Crate_Rally from it). Trophy Gold's id is rally_trophy_gold; adding it to Catalog.crateDecor means tests/specs/EffectsDecor.spec.luau's Mythical count goes 6 to 7 in the same PR (Presets.decor already has it).

**Why:** F101 is later in the queue ([[cat-cafe-gameplay-engineer-queue]]); the relay would otherwise be lost.
**How to apply:** use these rows and placements when building F101; tell Model-Agent if a name or colour changes (style_icons builds samples from the rows).
