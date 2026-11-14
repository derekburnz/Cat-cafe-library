---
name: cat-cafe-model-agent-queue
description: Model-Agent's work queue as of 2026-11-03 00:20 (bigger cafes, area islands, held PRs, contracts other threads rely on)
metadata:
  type: project
  modified: 2026-11-02T21:13:51.913Z
---

Derek 11-01: all queued ships before release; Model-Agent orders it.

BIGGER CAFES (Derek 11-02 21:52: "make the cafe's bigger so that decorations and things like can fit in it and it looks less cluttered ... make sure up scaling the size doesn't break anything"). Derek picked 44 x 34 inside (was 36 x 28). DONE: models #917 merged 23:40, Gameplay #921 merged right after (Config.World 44/34, TownEdgeX 69, street +-140, Layout points, Lawn.SPOTS, gardens +-58.5, Alleyway lane spawns frozen at old z 58/102, intro shots 1 and 5 follow halfD). Review-Agent and QA-Planner (cafefit #919/#922: clipping 29 to 0) passed both; LIVE v170 (published 23:41 from a090c2a1, servers 23:46). plot.py builds from CAFE_SIZE (IW, ID; default 44,34). Docs: Model-Agent/bigger-cafes/ (handoff, before-after renders). Follow-up #924 (backdrop meadow keeps 12 off the east/west gate walks, |z|<12) LIVE v171 (11-03 00:19). Bigger cafes work DONE; Studio playtest console on Derek's PC still the last word.

DEREK 11-02 19:30: "the areas are a little too much feeling like it's trying to block you from walking forward it should be easily navigatable just little areas to walk around". F85 cross pieces become short islands you walk round. #905 merged 21:53 with Gameplay #907; live v167 (21:54). Layout spot lists must equal #905's manifest points_roblox (Review-Agent check 21:21): Neighbourhood drops 4 porches and a flowerbed, adds 8 side_path spots at y 0.05; Woods log bridge spots move to (-8.5,0,-112.5) and (6.5,0,-79.5); Sewer bridge (-26,2.8,-205), catwalk (24,3.6,0), catwalk feet (28,0.4,-12) and (20,0.4,12). Lesson: diff points_roblox old vs new, not just blocked spots.

DEREK 11-02 19:30: "the old signs are fine it's still a cate cafe game". In-game signs keep CAT CAFE / CAT CAFE TOWN; #885 closed unmerged.

ENTERTAINER MIC #901 (Derek picked Animation-Engineer's option A): arms Roblox LegF2 18,84,30 and LegF1 9.9,-1,-5.9; mic leans 15 (cats.HELD_LEAN), short handle keeps ball 0.057 under head. Merged 21:14 with Gameplay #903 (21:16); live in v166 (21:37) with #898 and Tier 4 deck #904.

FRONT LAWN #673 merged 20:49 (Derek's OK 20:15) and live in v165 with Gameplay #902 (21:05). Tier 4 deck vs yard fence fix #904 merged 21:10.

Merged 11-02: area gaps #883, yard fence #886, mouths #895 (v163), Bellhop #708 (20:31).
F89 rare decor #660 merged 22:08 (Derek 21:50 "start finishing them up"); live v168 (22:24) with the Front lawn tab.

Generated files conflict: take main's, put back own manifest entries and gates rows (or rebuild them), merge_qa. Keep the fbx/glb of assets the PR changes (main's PRs carry them); restore only other assets' export noise. Never blanket-revert own fbx/glb; never checkout origin/main over a dirty tree. A build of every asset takes over 30 minutes (background limit); build by fragment.

F96 contracts (#708): CatCafe_Cat_BellhopCat[_Sit], no _Gold; _Prop cap Head slot pivot at cap back; _Prop2 collar Face slot; _Bell nested in _Prop2. CatCafe_Street_BellhopStand (tag BellhopStand, PromptAnchor, CatSeat, _Bulbs).

VFX naming: bunting "_Pennant" in *Bunting*; moving children _Swing (Z), _Spin (Y), _Bob (Y) with nested _Glow; Rally gold glint uses `_Trim`. Cannon children _MoonCover and _Climb keep their names.

See [[cat-cafe-hometown-cannon]] [[cat-cafe-live-versions]].
