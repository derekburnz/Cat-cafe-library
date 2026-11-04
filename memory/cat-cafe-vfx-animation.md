---
name: cat-cafe-vfx-animation
description: Cat Cafe animation and VFX role (vfx-animator agent, animation-vfx skill): folders it owns, the Effects module, its budgets, the split with Animation-Engineer and the effects queue
metadata:
  type: project
  modified: 2026-11-03T02:30:00.000Z
---

Owns `games/cat-cafe/src/client/Effects/` (client only, reads tags and attributes, never fires remotes), `assets/cat-cafe/anim/`, `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/` (effects-list.md holds per-effect status). New specs go in docs/vfx/cat-cafe/specs; QA moves them to tests/specs (check for a same-named file before copying in to run).

Split: Animation-Engineer owns Pose, Cats, Avatar, CannonGlide, CafeWalk, NetHold, the cat-motion parts of Logic and Presets. VFX-Agent keeps the rest of Effects, including budgets. NetHold.net(character) accessor added for VFX's NetTrail (agreed 11-02).

Budgets: touch with no keyboard = low tier; Low performance at or under phone in every field. Camera shakes via `Context.shake`. Late remotes: `Context.whenRemote`. Screen effects over UI: ScreenFx.luau.

State 11-02: all queued release effects merged: F99 #633, F101 #640 #762 (RallyBoard covers over `_Bulbs`) #772 (Trophy Gold, Bunting in own name), F102 #640, F89 2c Motion #647, F103 #653, F100 #755 (CampWater drip and fish, Beats fishJump), F92 #768 (Moments.TeamRescue), F88 #747, F93 #671. Pal wave, camp rod and lid are Animation-Engineer's. F90 #779 + #783 (door 30 deg) LIVE v134 11-02 10:52 with Gameplay #781 (Orders.luau): hooks Moments.OrderMaking(plot, station, at, seconds) and OrderReady(plot, station, at, item?) from Gameplay's engineer/f90-orders-v2; station espresso/oven/counter, at = Espresso model, the plot's Oven (tag CafeOven, DoorGlow attachment, `_Door` child swung on this client) or the Barista; item nil allowed, Rich = true or GoldPlate child turns the ding gold; budget cafeOrders (own cafe always, others 3 on PC, 0 phone/low perf). Studio checks wait on Gameplay placing camp extras, the Rally board and the F90 flow. #830 (Rally pop stops on a hidden banner) merged. Derek 19:36 "add the new vfx for a lot of the new features", all merged 11-02: #893 F90 serve/sweep/bank (Moments.OrderServed, TipSwept, TipBanked; coinGlint) and #897 F100 collect bursts (Effects/CampCollect.luau on Moments.CampExtraCollect, Presets.campCollect) LIVE v163; #899 F98 crown (Effects/Crown.luau, Player `Crown` read via Logic.crownSeen since it is nil until the save loads, Presets.crown, budget crownGlints) LIVE v164. Studio checks for all three still to do. 11-03 02:28 usage stop: queue handed off as issues #1018 (cannon follow-up for the 4 s flight; Animation-Engineer's PR sets Presets.cannon/clouds.cannon numbers, VFX updates spec, docs, skyWithin 300) and #1019 (Studio checks), milestone 1 "playtest 2026-11-03"; note /mnt/project-files/VFX-Agent/handoff-2026-11-03.md.

Gotchas: tagged templates in ReplicatedStorage.Assets carry tags, so use Workspace descendants. 31 Highlights max. Cloud check is the strict new solver (array index gives T?, a table read by string key needs an indexer type), luau-lsp the old one (no `~= nil` on non-optional or refined types, cast string unions). Cloud shim has no CFrame or Vector3 Cross.

Merge: after Review-Agent passes, merge_pull_request (MERGE, full 40-char expectedHeadSha; repo param "purr-pot"); if dirty, `git -c merge.directoryRenames=false merge origin/main`, rerun gate, push. effects-list Draft line collides often; keep one Draft line, next number. No GitHub App events, so check PRs directly. Tell Tools-Agent after each merge.

**Why:** Derek's ask for a clean, lively, playable game. **How to apply:** check effects-list.md before effect work; tune numbers in Presets only. See [[cat-cafe-hometown-cannon]], [[cat-cafe-asset-pipeline]], [[cat-cafe-audio]].
