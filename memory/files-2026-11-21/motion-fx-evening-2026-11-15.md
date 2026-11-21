---
name: motion-fx-evening-2026-11-15
description: Motion-FX work on the evening of 2026-11-15 (3 New Worlds update): Fusion, Dragon Keep, Fire Trail, admin strip, tutorial Tier 2 fix, and the follow-ups left
metadata:
  type: project
  modified: 2026-11-15T22:22:42.341Z
---

All merged on 2026-11-15 (Effects only unless said). Publish 697 (22:00 UTC restart) came from e59f1e2e; anything merged after it ships with the next publish.

- #4572 Fusion swirl: `FusionFx.landing` lands the five copies on the dome card's left square (its picture) and caps the meet ring at `Presets.fusion.acrossMax` 180 px. Design-Agent keeps the dome picture at the card's left end (#4107 window, #4563 layout half).
- #4591 Fusion dome follows ProfileSync's `fusion` view (set every sync, `collected` when running is gone and made count rose). Merged after 697. Review-QA wants a Studio check that an instant fusion still gets its burst.
- #4555 dome found by tag `FusionObservatory`. Other players' dome glow still needs the server to set `FusionCoat` (GE gap, not done).
- #4578 `Effects/DragonStageCut` plays DragonRise on the server's `DragonStage` remote, with the `KeepDragon` model as info.dragon. Nit: old look flashes ~1 s after the scene until KeepDragon's refresh.
- #4581 `Effects/KeepSets` (named so its sorted require does not sit next to DragonStageCut; StyLua sort_requires is on) reads the `DragonSets` attribute ("flame5,claw3").
- #4559 Fire Trail (attribute `FireTrail` set in DragonKeepService.applyReach next to DragonSets). Merged after 697.
- #4493 tutorial ends at Tier 2 (Derek #4480): the UI gate failures were the wrap-up cannon hint holding the first-visit card; with parkGateTrail off, cannonHint's wrapUp counts only below Tier 2. Merged after 697.
- #4604 admin event strip steady in its last minute, no swell (Derek #4603, "no need to make this flash its annoying"). AdminFlashLogic.pulse and Presets.adminFlash.pulse/pulseHz are now dead code to clear.
- #4506 Harvest leaf steps merged.

Later on Nov 15 (laptop off): #4621 cutscene camera from above (KeepShot, Derek #4612), #4627 KeepDragon.refresh after the scene, #4630 FireTrail/DragonSets follow the dragonKeep switch flip. #4642 closed as a duplicate of Design's #4542 (#4540): before taking another lane's issue, search open PRs for its number. AdminFlash pulse dead code: clear after #4633 merges (adjacent hunks).

Lesson: when CI is cancelled before a publish, it was deliberate (Derek's word via coordinator); re-run only after the publish. Hold arming during a pre-restart freeze when Review-QA asks. See [[ci-queue-and-publish-2026-11-15]], [[harvest-hollow-motion-fx]].

## Night of Nov 16 (00:00 to 01:00 UTC), Motion-FX
- Armed for 02:00 UTC publish: #4671 station circles setting (off by default, Codes stand ring/ticket hidden by name), #4682 steady Fish Market bubble (SizeOffset 0.5, fixed line break), #4683 locked stations show no sign and no "!" (PoolBang.locked hook), #4693 Yard Sale pick laps twice, #4700 tutorial paw prints to camp basket (tutorialStep<2 or secondCatDone==false), #4707 Swift Paws to level 10.
- SWITCH WAITING: swiftPaws10 (off by default) opens Swift Paws levels 6 to 10. Turn on ONLY after a restart once no server older than #4707's publish runs (old ProfileSchema clamps levels to 5 and players lose fish).
- #4689 Snowy aurora redo as upright soft rays: first Studio look FAILED (flat Beams read as stripes; a Beam fades only along its length). Rebuilt at dd696afd, waiting on Sync's second look before arming.
- CI luau-lsp is stricter than local analyze.mjs (optional-type narrowing, table casts): expect CI-only type errors.

Trait Auto Roll (#4712, PR #4714, Nov 16 01:20 UTC): RollTrait(uid, stopAt) = one auto step, no golden fish, re-rolls below target dropped server side; PlayerState.traits.autoRoll {id,n} (server memory via CafeService.autoRolled hook set by TraitService). Client loop in MysticPool (_autoStep/_autoAnswer), sheet "AutoRoll". Waits on Review-QA, Sync Studio check, then arm.
