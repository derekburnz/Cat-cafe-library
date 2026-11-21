---
name: gameplay-engineer-2026-11-17
description: Gameplay-Engineer state in the new project on Nov 17: rankUpRightAway on 12:22 UTC, place v863 live, #5074 repro asked of Sync, reminders set
metadata:
  type: project
  modified: 2026-11-17T12:26:12.181Z
---
New project, Gameplay-Engineer thread started 12:16 UTC Nov 17.

- rankUpRightAway ON in every server at 12:22 UTC Nov 17 (flags run 44082473747). Growth and Design told. This is the before/after split, not 12:05.
- Live: place version 863 from main 2b3cb5f5 (publish run 44080684389, 12:11 UTC), includes #5069 to #5073.
- Reminders set (send_later in this thread): 14:00 UTC storeRework then fxAfterLoad on (close #5068, tell Model, Growth, ask Sync for Deal and Potions look); 19:40 UTC Better on Every Device restart prep.
- #5074 (first bait cut "none", camera stuck Scriptable after Tame): claimed by GE. FirstBaitCut.play refuses when the camera is not Custom and always restores Custom, so another holder is suspected (IntroController park step forces Scriptable each frame while parked). On Nov 16 night the cut played fine (2.1 s, Motion-FX note on #4821). Sync runs a real first bait repro with trace /mnt/project-files/Gameplay-Engineer/5074/camera-trace.client.luau. Review-QA told to leave it to Sync (one Studio).

- #5074 CLOSED 12:45 UTC: not reproducible, 3 real first bait runs by Sync (cut shown, camera Custom after a real Tame); it was the Debug baitReady shortcut. Motion-FX raises FirstBaitCut waitCat 2.0 to 3.0.
- Park phone leak = #5034. Fixes built: parkRingEarly Thu, tier3Path Fri; PR #5078 adds park_left telemetry (seconds in Park, device, closest free stray bucket), sent to Review-QA. Motion-FX #5077 parkFinder (wider Park gems) needs a LiveFlags key from GE; slot Sun Nov 22 earliest.
- Bowl-first tame logs every Alleyway onboarding step in one second (Sync run C); Growth told to check the v8 funnel.

- SWITCH DATES MOVED (Design 12:57 UTC Nov 17): cafeGrows Wed Nov 18, parkRingEarly Thu Nov 19, tier3Path Sat Nov 21 (was Fri), parkGateTrail plus parkTrailBack Mon Nov 23 (was Sat), all 12:05 UTC. Reminders set in the GE thread. Plan: /mnt/project-files/Design-Agent/reads-2026-11-17/park-switches-read-plan.md.
- PR #5082 (armed): onboarding_v8 steps 9, 11 to 14 from real moments (bowl tame's first_role_assigned had backfilled the Alleyway ledger). Growth's rankUp baseline is now step 7 to 15 (32.1% loss before 12:22). PR #5083: PalDayDue attribute for Motion-FX #5081. Harvest fold LiveFlags.spec count 46 (tomorrowCard #5079 plus harvestPieLow).
- Harvest fold heads (Review-QA SAME_CODE 13:22 UTC): owned #4439 e6e2fd55 (Design economy, Motion-FX #5089 sprouts, Model ARCH_AT move; Review-QA PASS 13:38), board #4435 88d0a21a3; fold LiveFlags.spec count 46. park_left #5078 live v865 13:18 UTC, Growth told.

- storeRework ON 14:01 UTC Nov 17 (run 44098529549), fxAfterLoad ON 14:01 UTC (run 44098636021), #5068 closed; Growth, Model, Sync, Motion-FX told. #5082 live v866 13:24 UTC.

- TONIGHT 20:00 UTC admin events (Derek 14:07 UTC): Secret Hunt (`hunt`) then Bowl Frenzy (`bowl`), NOT Cat Storm. Build live in v868; final check 18:20 UTC.
- #4438 robux_purchase empty: cap and privacy floor ruled out by Growth (new names and 1-player names have rows); store_cancelled and pal_join have Nov 15 rows. PR #5100 (armed) adds twin event paid_item; Sync Studio run queued. #5101 Cherry Blossom Grove UpdateEvents re-dated to 1806177600 (Mar 27 2027), fold into Harvest Wed; Christmas when Growth has the id: startsAt 1797105600, name "CHRISTMAS EVENT", title "🔔 Next update Sat Dec 12: CHRISTMAS EVENT! Want a reminder when it lands?"; spec Harvest+600 gives Christmas, Dec 12+600 gives Cherry. cannonCue (Motion-FX #5097) needs a LiveFlags key after Thu Nov 19 read.
- DEREK 15:00 UTC: all tutorial switches ON now (overrides stagger): parkRingEarly 15:05, parkGateTrail 15:06, parkTrailBack 15:06, tier3Path 15:07, tomorrowCard 15:07 UTC. cafeGrows Wed and areaOnly stay off. cannonCue via Motion-FX LiveFlags PR then set. Strip RANK UP button removed: PR #5108 (armed); step 2 dim = Modal backdrop already. Thu/Sat/Sun/Mon switch reminders are now void.

**Why:** a new thread must know the real switch-on minute and what is pending.
**How to apply:** use 12:22 UTC for Growth's rankUpRightAway split; check #5074 results from Sync before building a fix. See [[gameplay-engineer-lane]], [[area-only-and-funnel-switches-2026-11-17]].
