---
name: gameplay-engineer-2026-11-18-early
description: GE Nov 18 05:00 to 07:00 UTC: #5164 fixed by time spread #5194, half-step #5195, goldTone retired #5196 (#4656)
metadata:
  type: project
  modified: 2026-11-18T06:35:59.386Z
---
Follows [[gameplay-engineer-2026-11-18-night]].

- #5194 merged 06:14 UTC: NightSpread.STEP_SECONDS = 0.15 between steps, not one frame. It covers dusk strays, dusk stuck-cat clear (RescueService.nightFalls), sunrise first strays (CatService.sunriseWave order.now) and sunrise stuck-cat areas. Sync measured dusk server step 116 to 31 ms and client 133 to 55 ms; sunrise server 149 to 38 ms and client 204 to 65 ms. #5164 closed.
  **Why:** frames apart still lands in one network send; time apart splits replication.
- #5195 (merged): RescueService.sunrise waits STEP/2 before the first area so stuck-cat and stray steps alternate sends. Refs #4601.
- #5196 (merged): goldTone is no longer a switch (GoldTone.open() true unless test override false; AssetRegistry.followGoldTone just stows gold twins). LiveFlags count down by one. Refs #4656. Next retire candidates: launch-switch batch on the Thu Nov 19 12:05 trigger; LateTiers tier8/9/10 are infrastructure, keep.
- Retired flag keys left in the store are harmless: LiveFlagService only reads keys in LiveFlags.KEYS.
- Local full uigate.mjs times out at 25 min in the cloud container; rely on CI's UI gate or use --scene.
- Worktrees in scratchpad need node_modules symlinked from the main checkout (games/cat-cafe and tools/cloudcheck).
- #5197 (Model-Agent) dropped all CatCafe_Cat_*_Gold twin files; #5198 merged 07:37 UTC removed stowGoldTwins, followGoldTone, GoldTone.isTwin and ServerOnlyAssets _Gold patterns. GoldTone.names/apply stay (gold cat = toned base).
