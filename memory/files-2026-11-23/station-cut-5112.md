---
name: station-cut-5112
description: Station unlock cutscene (#5112) PRs, how the trigger works, and the LiveFlags count clash with the Harvest fold (Nov 17 2026)
metadata:
  type: project
---
Station unlock cut (#5112, Derek Nov 17 15:17 UTC). The cut was built by Motion-FX. GE handed the trigger to Motion-FX on Nov 17 at 15:51 UTC.
- #5116 merged: Effects/StationUnlockCut, play(tier, done), for tiers 3, 4, 8, 9 and 10 (Presets.stationCut).
- #5127 (Review-QA PASS, armed 16:05 UTC): finds a clear view by raycasting Presets.stationCut.views, because the camp gates blocked the view. Locked StationTiers stations come back fully shown. Effects touches no other ScreenGui: Review-QA found that toggling Enabled from Effects can revive a closing window, and a deferred-signal watch would drop the HUD for good.
- #5128 (trigger): shared/StationCut (tipsSeen keys station_cut_N). CafeService StreamAround.start on rank up. Controllers/StationCutController waits for the player to be free, then up to 2 s for the station, then UI.tips.clearStage(true), play, clearStage(false) and TipSeen. Fallback is a toast. Switch stationCut is OFF_BY_DEFAULT. Telemetry is tip_shown, with fallback counted as skipped.
- LiveFlags.spec count: #5128 and the Harvest fold both set 47; whichever merges second bumps to 48.
**Why:** hiding the HUD for a cut belongs to the UI through UI.tips.clearStage, not to Effects.
**How to apply:** before turning stationCut on, Sync needs to run #5128 on phone and PC. See [[harvest-hollow-merge-plan]].

Update 2026-11-17 17:28 UTC: #5128 trigger armed at 260a4739 (Review-QA PASS, Sync phone PASS). Fixes from Sync's runs: waits for UI.bigPull reveal card, AreaTitle banner (Card frame visible), LATE 2 s after rank up, SETTLE 0.6 s free, re-requests stream around the station every 1.5 s while the cut plays. GE flips stationCut right after the 20:00 UTC Nov 17 restart (after hunt and bowl) if #5128 published by 19:40, else next day.
Live: stationCut switched on in every server at 20:39 UTC Nov 17 (v896, after the 20:32 restart), by GE.
