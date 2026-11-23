---
name: cherry-blossom-grove-area
description: Cherry Blossom Grove spring event Mar 27 to Apr 3 2027, spec v2 Nov 18 on the EventArea row; old blockout PRs #4423 #4446 on hold
metadata:
  type: project
  modified: 2026-11-15T09:46:18.506Z
---

SPEC v2 2026-11-18 (Design): /mnt/project-files/Design-Agent/cherry-grove-2027-03-27/cherry-blossom-grove-spec-v2.md. Third EventArea row, Mar 27 20:00 to Apr 3 20:00 UTC 2027, Tier 2, switch cherryGrove, Petal patch, 8 cats (sakura, koi, matcha, origami, paper_lantern, bonsai, blossom_fox, petal_dragon), Blossom Stall 6 items 950 Petals, Wishing Tree daily pick of 3, code BLOSSOM, build Mar 1 to 24. Supersedes the Dec 5 spec below.

MOVED 2026-11-17 (Derek 14:29 UTC, after Christmas): proposed Sat Mar 27 2027 20:00 UTC to Sat Apr 3 2027 20:00 UTC; Christmas update slot Sat Dec 12 to Sun Jan 3 between (Derek drafts). Cherry entry leaves Config.UpdateEvents before Nov 25 (GE); Growth moves or cancels Event page 6693355219203523122. Issue #5098, PR #5099. Plan /mnt/project-files/Design-Agent/schedule-2026-11-17/cherry-move-and-christmas-slot.md. The Dec 5 dates below are OLD.

VAULTED (Derek 2026-11-16 11:10 UTC, with the store video #977): issue #4386 and PRs #4423 and #4446 closed unmerged, branches kept; reopen when the build starts next month.

Cherry Blossom Grove is a future area from a player's idea (Derek saved it 2026-11-14; on 2026-11-15 08:56 UTC he said "will worry about when it should come later"). No tier, cats or station yet.

- Issue #4386 (needs-derek). Concept sheet and views: /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/.
- Blockout of the real set: PR #4423, branch `claude/cherry-grove-blockout`, label on-hold, NOT armed. `assets/cat-cafe/blender/cherryset.py` builds `CatCafe_Cherry_Set` (150 x 120, about 20,600 triangles, wall ring barrier, 14 spawn spots, a nook by the waterfalls, player_spawn). Gates, z-fight and spot_clear pass. Overview render in the folder above under blockout/.
- 2026-11-15 11:20 UTC: third pass on the key models (pagoda, tea house, koi, wishing tree) is commit 50a06a430, and the waterfall split (`_005_Waterfall_Water`, for Motion-FX PR #4446) is eaff71fe6. Both are LOCAL ONLY until the 18:30 UTC push hold ends; backup patch in the folder above under blockout/cherry-unpushed-commits.patch. 27,054 triangles, 1,987 parts. Four close views with cats at blockout/cherry-set-pass3-*-with-cats.png.
- Cannon area card draft (512 x 256, not in the repo, not uploaded): /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/Area_cherry_draft.png. When the area gets a date, add it as assets/cat-cafe/ui/area-pictures/Area_cherry.png and upload.
- Left for later: a second look pass (roof curves, water edges, props), moving pieces, a gate or portal model, then cats and station once Design has a tier.

- Trap found 2026-11-15: a new area prefix must be added in four places or the set is not solid and the checks pass against nothing: `gates.CATEGORIES`, `rbx_export.COLLIDE_PREFIXES` and `OUTDOOR_PREFIXES`, `spot_clear.SETTLE`. After a build, confirm `spot_clear.parts()` returns collidable parts (Cherry: 1,024).

**Why:** the coordinator asked for the blockout to be started early so the area is not built in a rush once Derek picks a date.

**How to apply:** do not arm or merge #4423 until Derek gives a date or a yes; merging would add a 1,500 part model to the place for nothing. When main moves, merge main into the branch and re-append its manifest and gates rows.

Old v1 spec (Dec 5, superseded): /mnt/project-files/Design-Agent/cherry-grove-2026-11-15/cherry-blossom-grove-spec.md.
