---
name: cherry-blossom-grove-area
description: Cherry Blossom Grove future area (#4386): where the concept and the on-hold blockout PR #4423 are, and what waits on Derek
metadata:
  type: project
  modified: 2026-11-15T09:46:18.506Z
---

Cherry Blossom Grove is a future area from a player's idea (Derek saved it 2026-11-14; on 2026-11-15 08:56 UTC he said "will worry about when it should come later"). No date, tier, cats or station yet.

- Issue #4386 (needs-derek). Concept sheet and views: /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/.
- Blockout of the real set: PR #4423, branch `claude/cherry-grove-blockout`, label on-hold, NOT armed. `assets/cat-cafe/blender/cherryset.py` builds `CatCafe_Cherry_Set` (150 x 120, about 20,600 triangles, wall ring barrier, 14 spawn spots, a nook by the waterfalls, player_spawn). Gates, z-fight and spot_clear pass. Overview render in the folder above under blockout/.
- 2026-11-15 11:20 UTC: third pass on the key models (pagoda, tea house, koi, wishing tree) is commit 50a06a430, and the waterfall split (`_005_Waterfall_Water`, for Motion-FX PR #4446) is eaff71fe6. Both are LOCAL ONLY until the 18:30 UTC push hold ends; backup patch in the folder above under blockout/cherry-unpushed-commits.patch. 27,054 triangles, 1,987 parts. Four close views with cats at blockout/cherry-set-pass3-*-with-cats.png.
- Growth asked (11:11 UTC) for Better on Every Device art by Tue Nov 17 20:00 UTC: brief in /mnt/project-files/Growth-Agent/launch-2026-11-18/better-on-every-device-launch-pack.md section 5 (event picture, four 1200 ads, countdown set).
- Cannon area card draft (512 x 256, not in the repo, not uploaded): /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/Area_cherry_draft.png. When the area gets a date, add it as assets/cat-cafe/ui/area-pictures/Area_cherry.png and upload.
- Left for later: a second look pass (roof curves, water edges, props), moving pieces, a gate or portal model, then cats and station once Design has a tier.

- Trap found 2026-11-15: a new area prefix must be added in four places or the set is not solid and the checks pass against nothing: `gates.CATEGORIES`, `rbx_export.COLLIDE_PREFIXES` and `OUTDOOR_PREFIXES`, `spot_clear.SETTLE`. After a build, confirm `spot_clear.parts()` returns collidable parts (Cherry: 1,024).

**Why:** the coordinator asked for the blockout to be started early so the area is not built in a rush once Derek picks a date.

**How to apply:** do not arm or merge #4423 until Derek gives a date or a yes; merging would add a 1,500 part model to the place for nothing. When main moves, merge main into the branch and re-append its manifest and gates rows.
