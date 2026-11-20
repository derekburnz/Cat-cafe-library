---
name: park-phone-leak-fx
description: Motion-FX side of the Park phone leak (#5034): parkFinder gem reach PR #5077, the switch-on order with GE's Park switches, and what is left
metadata:
  type: project
  modified: 2026-11-17T12:45:12.783Z
---

Park phone leak (coordinator, 2026-11-17 12:40 UTC): Growth Nov 16 split park_arrived to park_catch phone 133 to 84, tablet 96 to 68, console 55 to 35, PC 57 to 53 (run 44049999925). Phone leavers stay 3 to 10 min and give up: finding a stray is the gap.

- GE's side (do not overlap): parkRingEarly Thu Nov 19, tier3Path Fri Nov 20, parkGateTrail plus parkTrailBack Sat Nov 21, server park_left event (seconds in Park, device, closest free stray distance). The existing ring is ParkFirstController (StepTarget Highlight plus edge arrow).
- Motion-FX PR #5077 (branch claude/park-finder-gems): switch `parkFinder`, read straight from `LiveFlag_parkFinder` (off until GE lists it in LiveFlags, after Friday's read so Growth can split). Before the first Park cat, Park strays' rarity gems reach 160 studs (was 80), 40 px min, AlwaysOnTop past 30 studs. Presets.rarityMark.finder, Logic.rarityFinder.
- Left: Park Effects cost on phones, catch circle size on small screens.

Related: [[load-time-and-streaming-2026-11-17]], [[area-only-and-funnel-switches-2026-11-17]]
- 12:46 UTC: #5077 Review-QA PASS, armed. GE lists parkFinder on Sun Nov 22 (after Sat's parkTrailBack slot). GE's park_left telemetry PR #5078 has a closest-stray field to judge it. Sync does the phone Studio look first.
- Pal Day (#4913, Design's only Wed ask): PR #5081 claude/pal-day-heart-over, still pink heart over nearest 4 pals in 120 studs while player attribute PalDayDue and palDay are true. GE asked to set PalDayDue in PalDayService.
- 13:35 UTC: Park cost PR #5088 (claude/townsfolk-throttle): Townsfolk moves only the nearest budget.animatedCats, idle at budget.animHz, greet/follow every frame. No switch. Sync to re-read vs 0.224 ms baseline after merge. Portrait "twice a frame" is likely two visible CatPortraits (one Heartbeat each), not a bug; asked Sync which screens were open.
- Tonight Nov 17 20:00 restart: only Cat Storm then Bowl Frenzy (GE). Effects looks and RestartNotice words checked OK on main 1800bd87.
- 13:40 UTC: Portrait double settled: Park had 2 open cards (bait card plus one more), not a bug. 100 Index board portraits are still=true with SurfaceGui MaxDistance 90 (UI/Screens/IndexBoards.luau), so small win, UI folder; left alone.
- 13:41 UTC: PalDayDue attribute live in v866 (#5083, nil while palDay off); #5081 hearts merged, so Pal Day hearts show from Wed switch-on. Wed restart words #5085 in v868.
- 13:54 UTC: "gemless Common" in Park was a StuckCat rescue cat (tag StuckCat, not Stray), which has its own StuckCall cue; not a gem bug. #5077 Studio PASS.
- 14:05 UTC: #5088 reread on main 25c25e66b: Park landing Townsfolk 0.224 to 0.048 ms (-79%), total 0.59 to 0.38; pond total 0.63 to 0.44; Alley same. Worst frame 0.87 to 1.01 (run noise). Remaining animated portraits with no panel open are likely CatCard (Catch card near a stray), BaitCard, BigPull or Popups (only those lack still=true); by design.
- 14:10 UTC: Derek changed tonight's (Nov 17 20:00) post-restart events: Secret Hunt (admin "hunt", 3 cats, 3 min) then Bowl Frenzy, no Cat Storm. Effects side checked OK on main (secretHunt flash row, violet drift).
