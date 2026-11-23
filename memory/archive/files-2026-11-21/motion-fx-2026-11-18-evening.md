---
name: motion-fx-2026-11-18-evening
description: Motion-FX Nov 18 evening: companion cut #5289, quickFirstRings on 18:31, wow first catch #5301 (firstCatchWow), arcade screen #5306, social clips #5295
metadata:
  type: project
  modified: 2026-11-18T17:21:50.034Z
---

Nov 18 evening, Motion-FX lane (follows [[motion-fx-2026-11-18-pm]]):
- #5280 quickFirstRings merged 16:57 UTC; Sync PASS (prompt readable as long as needed). Switch held at 18:31 (tameCannonPoint and parkLead on 16:59, GE nextGoalBeat 19:01); moved to 01:15 UTC Nov 19 (task trig_012zDdK1nLyqpcEaX1fZTQxm; Design 18:45, 19:00, 21:00 and GE nextGoalBeat 23:10 in between).
- #5289 CompanionUnlockCut (Effects half of #5284): cat enters from SCREEN right (yAxis:Cross(forward)), smoothstep walk (peak ~6 studs/s). Sync PASS on look; tap-to-skip check waits for PC idle. GE wires it in #5290: fire SetFollower inside done (else two cats), gate on cutscene.held/introScreen/StationUnlockCut/cannon.
- #5301 wow first catch (#5285 E2, switch firstCatchWow, off by default): Effects/FirstCatchWow, hooked from FirstMinuteFx first-catch test. Review-QA code pass; waits its LiveFlags count turn (80th in queue at 17:19 UTC). After merge: Sync look, then switch on at a clear minute.
- #5306 Cat Arcade screen (Sync PASS live 18:58 UTC) (Derek "make the cat arcade screen show something", issue #5305): Effects/ArcadeScreen SurfaceGui Mouse Dash loop on the cabinet's Screen part, no switch, reuses MouseDash sheet ids. Cause: the model's Screen is SmoothPlastic; ArcadeGlow only drifted its colour (read as grey).
- #5295 social clips (Growth): 7 hooks x 2 versions + Moments version, 1080x1920 60 fps, 10 to 20 s, target Thu Nov 19 noon ET in Derek's short-video\ready. Plan: Motion-FX writes shot list, Sync records on PC. Companion and Christmas teaser last.

- #5334 Snowglobe world (claim #5333) passed Review-QA and armed 18:39 UTC. GE EventArea row must merge before christmasEvent goes on.
- Shot list has a covers section (Model-Agent covers for Shorts as last 0.5 s).
- #5338 Perfect catch sky blue burst (Effects/Catch perfectPlus, reads perfectCatch) passed Review-QA, armed 18:54.
- Page video (#5285 B1, Growth): cut script /mnt/project-files/Motion-FX/page-video-2026-11-19/cut.sh RAW_DIR [MUSIC]; waits on Sync raw takes hook/catch/coats/cafe/wide/close.mp4; music /mnt/project-files/Motion-FX-Agent/Sound-Agent/trailer/CatCafe_Trailer_Music_28s.wav; raw comes via library Sync-Agent/page-video-2026-11-19/raw/ after Derek pushes; then ping Growth.

**How to apply:** check these PR states before redoing any of them; the switches need a Studio look before going on.
- 19:20 UTC: main unit tests red (SnowglobeWorld spec vs Town Square v5 arch move to (-24,35)); fix #5345 (PORTAL_AT = HarvestWorld.ARCH_AT). After it merges, update #5342 branch (its CI failed on that). #5344 Christmas cat beats armed.
