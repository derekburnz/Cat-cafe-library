---
name: cat-cafe-area-kits
description: Area set models (Park, Woods, Sewer and Neighbourhood v3.2): pivot and spot contract, barrier and jump rules, v3.2 rebuild queue, where the scratch tools live
metadata:
  type: project
  modified: 2026-10-28T04:31:30.913Z
---

Builders in `assets/cat-cafe/blender/` (areakit, neighbourhood, woods, sewer, parkset, woodsset); contract `assets/cat-cafe/exports/area-sets.md`.

- Pivot = area centre on floor top, gate side local -Z; world does `PivotTo(CFrame.new(cx, floorY, cz) * CFrame.Angles(0, turn, 0))`. Spots in manifest `points_roblox`: v3.2 points are `[x, y, z, zone]` (near z<0, deep); trap spots add a 5th number, the prop's or piece's turn.
- Collision (#452): outdoor parts collide down to 0.12 thick when >= 0.9 long; ellipsoids 75%; `_Climb` invisible trusses; `_Flowers` never collide; `_Barrier` invisible and always solid.
- Jump rule (2026-10-28, #466): a jump clears 7.2, WB side walls were 6 high, so every v3.2 set puts a 30-high `_Barrier` on each blocker and in its outer wall band (open only at the gate). Gameplay #469 caps WB area walls to 30 too.
- Park v3.2 merged (#460, #463, #466): 160 x 120, 40 spots (24 deep), world-placed traps. Gameplay #467 places it.
- Woods v3.2 (PR #470, auto-merge on, 2026-10-28 04:36; handoff sent to Gameplay-Engineer): NEW name `CatCafe_Woods_SetV32` so the live v3.1 set stays until Gameplay switches Config and name together (merges publish live). 240 x 240, trail 379 studs, tree line z -66 gap x 36..52, stream with one log bridge at x -38, rock ridge z 46 gap x 28..44, Great Oak (-38, 88). 64 spots (38 deep), traps built in with turns. Budget 120k tris, ~4.5k parts.
- Sewer v3.2 (PR #491, auto-merge on, 2026-10-28 06:13; handoff sent to Gameplay): NEW name `CatCafe_Sewer_SetV32` (sewerset.py). 180 x 180, gate z -90, roofed halls at 24 with skylights, culvert in the far wall, canal bridge x 44 + two channel catwalks (z -47.4, z 50), cross wall archway x 66..85. 52 spots (20 near, 32 deep, zone by region), traps built in with turns. Walk ~330 to far chamber. 89k tris, 4,471 parts. Interiors render dark in Cycles: use rbx_shot AMBIENT=1.6 (shadowless suns, mimics Roblox Ambient).
- Neighbourhood v3.2 (PR #505, auto-merge on, 2026-10-28 07:22; handoff sent to Gameplay): NEW name `CatCafe_Neighbourhood_SetV32` (neighbourhoodset.py). 280 x 280, centre (0, 266), gate z -140. Blocks with offset gaps, crescent round a hub, corner shop at its head, back gardens left/right, allotments in far corners. 72 spots (28 near, 44 deep); traps shed x2 and gutter x2 (y 7.05) with turns. Walk 340 to 470. 115k tris, 5,478 parts. walk_grid.py (scratch tools) checks every spot is reachable on foot; lamp posts must sit on plot lines or they block garden gates. Gameplay #508 switches it in (07:35). Once #497 and #508 are published, remove the v3.1 CatCafe_Sewer_Set and Neighbourhood set models.
- Scratch tools backed up in /mnt/project-files/Model-Agent/tools/ (rbx_shot.py renders with cats, set_clip.py with -v for where pairs overlap, compose_solid.py, sewer_walk.py). bpy: `python3.13 -m venv bpyenv && bpyenv/bin/pip install bpy`. Push WIP after every build (a container reset lost work once).

**Why:** the next asset or engineer thread needs the placement contract, the collision rules and the open follow-ups without re-reading the PRs.
**How to apply:** new sets follow the same pivot and points contract; check `set_clip` and toolkit QA (0 visible overlaps) before a PR. Related: [[cat-cafe-asset-pipeline]], [[cat-cafe-town-layout-v3]], [[cloud-session-tooling-limits]].
