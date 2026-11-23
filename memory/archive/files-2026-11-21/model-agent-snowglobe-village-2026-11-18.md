---
name: model-agent-snowglobe-village-2026-11-18
description: Model-Agent Nov 18 evening: Snowglobe Village models PR #5326 (issue #5325), part names, points, previews folder
metadata:
  type: project
---
**Snowglobe Village models (PR #5326, closes #5325, opened 18:35 UTC Nov 18; due Nov 24).** Module assets/cat-cafe/blender/snowglobeset.py, built on harvestset.py (Builder in Blender axes; Roblox = (-x, z, y)).
- CatCafe_Snowglobe_Set: round village, glass `_001_Sky_Glass` at radius 60 (straight 16 high, curves to r30 at 68), `_002_Edge_Barrier` ring 30 high at r57.8, `_003_TreeLights_Glow`, `_004_Pond_Water`, `_005_Marks_Decor`, `_006_TreeStar_Glow` (child at the star), `_007_Snowfall` (new invisible no-collide suffix in rbx_export). Lodge at Roblox (36, 26), patch (-36, 24), pond (-32, -22), square (0, 4).
- points_roblox: player_spawn, spawn 14, nook, snowflake 12, stall, fireplace and rug (GE places existing StoneFireplace and FiresideRug).
- CatCafe_Snowglobe_Portal (_Glass, _Glow, _Screen 8x2.6, _Portal_Glow 7x8.6, _Spin 18 s), _Stall (_Glow), _Snowflake (_Glow).
- Pipeline: gates.CATEGORIES gained Snowglobe; rbx_export COLLIDE and OUTDOOR prefixes; spot_clear.SETTLE.
- Previews: /mnt/project-files/Model-Agent/snowglobe-village-2026-11-18/. Names were sent to GE and Motion-FX (Nov 23 ask done early), and the review ask to Review-QA.
- Gift Stall items PR #5328 (stacked on #5326), module christmasitems.py: Accessory_SantaHat, _ReindeerAntlers, _KnitBeanie (Hat spot); Decor_PresentPile, _Snowman, _GingerbreadHouse, _StockingWall (against a wall, back at z 0.4), _LittleLitTree. Mapping sent to GE. #5326 armed by Review-QA after the CanQuery fix (_Snowfall and _Sky_Glass have CanQuery off in rbx_export).
