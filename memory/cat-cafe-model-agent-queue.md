---
name: cat-cafe-model-agent-queue
description: Model-Agent's work queue as of 2026-11-03 02:10 (bigger cafes, area islands, held PRs, contracts other threads rely on)
metadata:
  type: project
  modified: 2026-11-02T21:13:51.913Z
---

Derek 11-01: all queued ships before release; Model-Agent orders it.

BIGGER CAFES (Derek 11-02 21:52: "make the cafe's bigger so that decorations and things like can fit in it and it looks less cluttered ... make sure up scaling the size doesn't break anything"). Derek picked 44 x 34 inside (was 36 x 28). DONE: models #917 merged 23:40, Gameplay #921 merged right after (Config.World 44/34, TownEdgeX 69, street +-140, Layout points, Lawn.SPOTS, gardens +-58.5, Alleyway lane spawns frozen at old z 58/102, intro shots 1 and 5 follow halfD). Review-Agent and QA-Planner (cafefit #919/#922: clipping 29 to 0) passed both; LIVE v170 (published 23:41 from a090c2a1, servers 23:46). plot.py builds from CAFE_SIZE (IW, ID; default 44,34). Docs: Model-Agent/bigger-cafes/ (handoff, before-after renders). Follow-up #924 (backdrop meadow keeps 12 off the east/west gate walks, |z|<12) LIVE v171 (11-03 00:19). Bigger cafes work DONE; Studio playtest console on Derek's PC still the last word.

WORK FROM GITHUB ISSUES (Derek 11-03 01:14: usage nearly out, his friend takes over on GitHub). Model-Agent's issues: #946 claim: NET REDESIGN all tiers (Derek 01:08 "The net designs should be improved also as they are seen all the time"; Derek OK'd 01:21, PR #989 MERGED 01:55, #946 closed; live with the next publish; sheet Model-Agent/net-designs/nets-today-vs-new.jpg; 56-71 parts, no _Bag_Glass, ears at 45 deg so rim far end stays farthest from Grip; Tools-Agent asked 01:45 to redo CatCafe_Icon_Net_L1-4 after merge); #947 signpost CLOSED 01:45; #949 Studio playtest of bigger cafes; #950 F90 dishes OK'd by Derek 02:53, issue retitled to UI order bubble pictures, labels claim+ui (both claim + milestone 1 'playtest 2026-11-03'). HANDOVER 11-03 02:30 at 97% usage: Model-Agent stopped; friend picks up from issues; handover notes atop library Model-Agent/README.md, render tools in Model-Agent/tools/.

SIGNPOST (Derek 11-03 00:48) REMOVED: Gameplay #929, Model #927, UI #933 all merged 01:39; goes with the next publish. Studio check rides with the next playtest.

DEREK 11-02 19:30: areas must not feel like they block you; F85 cross pieces became islands (#905 + Gameplay #907, live v167). Lesson: diff manifest points_roblox old vs new, not just blocked spots.

DEREK 11-02 19:30: "the old signs are fine it's still a cate cafe game". In-game signs keep CAT CAFE / CAT CAFE TOWN; #885 closed unmerged.

F89 rare decor #660 merged 22:08 (Derek 21:50 "start finishing them up"); live v168 (22:24) with the Front lawn tab.

Generated files conflict: take main's, put back own manifest entries and gates rows (or rebuild them), merge_qa. Keep the fbx/glb of assets the PR changes (main's PRs carry them); restore only other assets' export noise. Never blanket-revert own fbx/glb; never checkout origin/main over a dirty tree. A build of every asset takes over 30 minutes (background limit); build by fragment.

F96 contracts (#708): CatCafe_Cat_BellhopCat[_Sit], no _Gold; _Prop cap Head slot pivot at cap back; _Prop2 collar Face slot; _Bell nested in _Prop2. CatCafe_Street_BellhopStand (tag BellhopStand, PromptAnchor, CatSeat, _Bulbs).

VFX naming: bunting "_Pennant" in *Bunting*; moving children _Swing (Z), _Spin (Y), _Bob (Y) with nested _Glow; Rally gold glint uses `_Trim`. Cannon children _MoonCover and _Climb keep their names.

See [[cat-cafe-hometown-cannon]] [[cat-cafe-live-versions]].
