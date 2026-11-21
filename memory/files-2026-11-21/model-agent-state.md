---
name: model-agent-state
description: Model-Agent thread state (updated 2026-11-16 14:00 UTC): PRs in flight, facts worth keeping, tools
metadata:
  type: project
  modified: 2026-11-16T02:14:48.016Z
---

Model-Agent thread in Derek's project. Full role file: `/mnt/project-files/Model-Agent/Model Agent.md`.

## Facts worth keeping
- Mystery Market signboard `CatCafe_Square_MysterySign` is a picture of the shelf, not a live list: rebuild when the shelf gets a new item.
- Town Square (#4672, Studio walk passed): every station on the east or west edge x 50 facing straight in at z 28.625 / 48.75 / 68.875; `sideStation`, `endStation`, `SIDE_X`, `SLOT_Z` in Layout. Thanks board (33.125, -82).
- Fusion Observatory: Snowy camp, set space x 32, z -294, turn 90. Effects find it by tag `FusionObservatory`.
- Keep dragon: `Effects/KeepDragon.luau`; Studio test attribute `KeepDragonTest` 0 to 5. Castle camp props stay out of the keep footprint (x 24.5 to 39.5, z -300.5 to -285.5).
- Camp models are in set space; gate line z -280, back wall -310, pad (0, -293).
- goldTone: #4641 and #4673 merged. Gameplay-Engineer flips the switch. Never turn it OFF on a live server (pushes 40 K instances; revert by restart). Keep the `_Gold` cat files in the repo until it has been on a day with no reports.
- Rank up ladder (Derek 2026-11-16): Tier 4 costs 1,000,000 and Tier 5 17,000,000 (#4701 merged); Tier 4 needs 1 Legendary, Tier 5 2 Legendaries, Mythicals only from Tier 6 (#4719). Pace.spec bands were lowered to match (free Tier 5 median about 1 h 04).
- Bellhop Cat (#4690 merged): `GroupJoinPrompted` remote; a claim within `Config.GroupJoinTrustSeconds` (600) of pressing Join the group passes even if Roblox still says "not a member". Derek was told a player who cancels the prompt also gets the cat.
- Placeholders.luau: the builders that remain are the fallback #4656 asks to keep (assets path is optional in the Rojo project). Do not gut it.
- ON HOLD, never arm: #4423 Cherry Blossom Grove and Motion-FX #4446 (see [[cherry-blossom-grove-area]]). No hourglass countdown icons (see [[model-agent-countdown-icons]]).
- LiveFlags.spec has a hard count of OFF_BY_DEFAULT switches: two PRs that each add a switch break main when both merge (fixed once in #4721).

## In flight (14:00 UTC Nov 16)
- Join download (#4601): #4767 merged 09:13 UTC Nov 16, cat _Sit bodies server only but Tuxedo, Tabby, BellhopCat (ServerOnlyAssets.CLIENT_SIT); Studio client Assets 78,496 to 52,945. On-demand loading plan for walking bodies and decor is on #4601; build only after a phone join time measurement or Derek's say. Unused models scan: 21 models, 600 instances, list on #4656, not removed.
- Switch PRs: Review-QA runs a one-at-a-time queue; LiveFlags.spec count was 34 on main after #4756. A green clean PR cannot be armed: ask Sync to merge it.

## Tools
Model-Agent/tools: rbx_shot.py (renders), manifest_order.py and gates_order.py (run after every build). Full cloud suite takes about 12 minutes: run it in the background, do not switch branches meanwhile. Second checkout: `git worktree add /home/claude/sq`, symlink tools/cloudcheck/node_modules. worldscan.mjs takes over 10 minutes and can run out of memory.
- TOYS REMOVED (Derek 2026-11-16 10:42 UTC: no player toys or random cosmetics, only cat cosmetics fit): PR #4768 reverts #4755/#4756/#4759 and deletes the Water Squirter and Pool Noodle models; LiveFlags count back to 33. Do not rebuild player toys.
- 2026-11-16 town part cuts (#4783): #4798 paving as 3 tiling pictures (first use of Texture in the export) is held until Roblox approves the pictures and someone looks by eye; Sync's PC can GET the thumbnails API, cloud cannot. Yard fence must keep pointed pickets (Review-QA). Cafe shell and hero pieces left alone.

## New project, 2026-11-17 12:30 UTC
- storeRework retire (#3572) is PREPARED on game branch `claude/project-thread-ubuagx` (pushed, no PR yet): LiveFlags key and OFF_BY_DEFAULT row gone (spec count 44 to 43), StoreLogic REWORK_FLAG/REWORK_RAIL/railTabs gone (TABS now Cats above Passes), every self._rework branch gone, flags.sh lines gone. StoreLogic and LiveFlags specs pass. Open the PR only after a clean storeRework day AND the Harvest stack merge (Wed Nov 18); merge main in first and recount the spec.
- storeRework ON in every server 14:01 UTC Nov 17 (GE, flags run 44098529549); clean day ends 14:01 UTC Nov 18.
- Harvest launch art merged #5090 (aceab2a); arch moved to (-21,0.1,55) Sync PASS; #5052 white lines = Secret stray beams (by design).
- Reminders in this thread: 21:30 UTC Nov 18 retire PR; 06:00 UTC Nov 19 arm #4763.
- Derek's Desktop folder is granted to Model-Agent; it holds only shortcuts. No unclaimed model issues on Nov 17.
