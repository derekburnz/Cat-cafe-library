---
name: cat-cafe-gameplay-engineer-queue
description: Gameplay-Engineer's work order as of 2026-11-02 21:30 UTC (done, in flight, next); details in linked files
metadata:
  type: project
  modified: 2026-11-02T18:44:52.115Z
---

Rules: Derek 10-28 finish the current task, new asks go to the bottom, skip what is done. Derek 11-01 22:59: finish ALL queued updates before release.

Done and live (never roll back before a save bump; git log has the list): F84 to F103 server halves. Save bumps: #801 F100 (v25), #809 F101 (v26), #850 F102 part 1 (v27). F102 trading done end to end (#854 server, UI #848/#856); shapes [[cat-cafe-f102-trade-shapes]]. F101 hooks [[cat-cafe-f101-rally-hooks]]. Small asks done 11-02: ClaimAll #818, restart #821, night doors #824, decor Equip Best #828, nap beds #831, work pose #833, rush 10 s #836, night lights #838, bug report filter #839, Reset my save #842, first rainbow fish #844.

F85 long areas, all five live by v155: Park #816, Neighbourhood #817, Woods #858 (160 x 490 along world X), Sewer #865 (120 x 570, turn 90, setLift 0.4). Numbers [[cat-cafe-f85-long-areas]]. Alleyway blockers #867 and F95 v2.1 Tier 2 cost 12,000 #871 live v156.

Live by v161 (no save bumps): #877 one Alleyway lane, #878 zoom cap 60, #879 name in asks, #882 Neighbourhood gaps, #889 yard fence art. In-world signs keep 'CAT CAFE TOWN' (Derek 19:30). worldscan needs node --max-old-space-size=7000 and free disk.

Owed when next touching src/client/Moments.luau (Sound-Agent 19:44): CrateReelLanded type Signal.Signal<string?> (UI #892 fires the won rarity). Do NOT add BaitPlaced/BaitArrive/BaitTame/BaitLetGo/GoldReveal/OfflineClaim moments (Sound #888 no longer needs them).

MERGED 21:04 (5c555168): F91 #902 front lawn server+world, SAVE BUMP v28 (lawnOwned, lawn, lawnStyles); details in modules.md. Later lawn extras: bench NapSpot cat, UmbrellaTable customer seat.

F91 LIVE in v165 (21:10) with art #673. Front lawn tab: UI-Engineer's #909 and my wiring #910 merged 22:22 (7a2853bb), Tools-Agent publishing both. No open engineer PRs as of 22:23.

ENTERTAINER MIC: #901, #903, #898 live in v166.

AREA ISLANDS: #905 merged 21:53, my #907 merged 21:54 (166177ac) with all manifest spots (Neighbourhood 77: 32 near, 45 deep).

QA A25 bait coat hook #908 merged 21:37 (Debug.baitReady(player?, coat?)); QA-Planner and Tools-Agent told.

BIGGER CAFES (Derek 21:52): 44 x 34. My #921 merged 23:41 (a090c2a1) right after Model-Agent #917 (7f3cf120); claim #918 closed; live v170 (23:46). Alley lane points frozen at old rows (LANE_ROW_Z 58, 102). Intro shots halfD-relative. Scans in Gameplay-Engineer/bigger-cafes/. QA cafefit (npm run cafefit) passed. No save bump. Queue empty after this.

Derek's small asks [[cat-cafe-derek-small-asks]] are all done or other threads'. Later passes go in tools/opencloud/passes.json in the PR with their code. Lawn art hooks [[cat-cafe-f91-lawn-hooks]].

Hooks other threads wait on: [[cat-cafe-engineer-contracts]], [[cat-cafe-f100-camp-extras-hooks]].

**Why:** the thread may end mid-queue; a new Gameplay-Engineer needs the order without asking Derek again.
**How to apply:** check each item against main before building; update as items land.
