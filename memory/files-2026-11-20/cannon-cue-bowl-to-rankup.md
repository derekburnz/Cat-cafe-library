---
name: cannon-cue-bowl-to-rankup
description: Motion-FX cannon cue for the phone drop between bowl cat tame and Tier 2 rank up: PR #5097, switch cannonCue (off), when to turn on
metadata:
  type: project
---

2026-11-17 14:45 UTC, Design-Agent brief (plan /mnt/project-files/Design-Agent/dropoff-2026-11-17/bowl-tame-to-rankup-phone.md). Bowl-first players tame the bowl cat with 2 cats and need a third, so the phone loss covers the whole first hand catch.

- PR #5097 (branch claude/cannon-cue): Effects/CannonCue.luau glows the HUD Cannon button (CatCafeHUD Travel.Cannon) every 4 s (8 s Reduce Motion) while ProfileSync rankUpShort > 0 and the player is in the hometown (World.Zones nil or Cafe), until pressed (session). Reuses RankUpPulse.glow.
- Switch `cannonCue` read straight (LiveFlag_cannonCue == true), off until GE lists it; meant to go on after Growth's Thu Nov 19 per-step read.
- Alleyway stray cue skipped: UIController #5031 strip already marks the nearest Alley stray when rankUpShort > 0.

Related: [[checkin-to-rankup-2026-11-17]], [[park-phone-leak-fx]]
- 15:15 UTC: #5097 merged 14:57. Derek (15:00 UTC) wants all tutorial switches on now, so the staggered date is dropped. LiveFlags listing PR #5109 (claude/cannon-cue-flag); GE sets cannonCue on after it merges and tells Growth.
