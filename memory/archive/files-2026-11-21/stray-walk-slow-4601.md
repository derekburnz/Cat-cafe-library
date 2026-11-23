---
name: stray-walk-slow-4601
description: Alley network bursts (#4601) come from server stray walks; strayWalkSlow switch (#5130, #5131) and why welding cats is ruled out (Nov 17 2026)
metadata:
  type: project
  modified: 2026-11-17T18:20:19.065Z
---
Cause (Model-Agent, Nov 17): shared/Mover.walkTo calls PivotTo on a stray every server Heartbeat. Every cat part is anchored with no welds (60 to 140 parts per walking body), so each part's CFrame replicates at 60 Hz while a stray walks. That works out to about 60 to 170 kB/s per stray, which matches Review-QA's Alley bursts of 100 to 1076 kB/s against a 2 kB/s baseline.

Fix, merged Nov 17 behind the LiveFlags switch `strayWalkSlow` (OFF_BY_DEFAULT):
- #5130: a server walk writes at most every 0.1 s (Mover.SLOW_STEP) with no bob. Client walks (draw given) are untouched.
- #5131 (Motion-FX): Pose.read eases between writes over 0.1 s while the flag is on.

Before the flip: Sync does an Alley side-by-side look, including far strays (raw 10 Hz), plus a network read with the switch on. Asked Nov 17 18:20 UTC.

Sync's Studio run, Nov 17 18:30 UTC. Alley network with it on: average 119.5 to 8.3 kB/s, peak 631 to 47, no bursts. Look: near strays hold still on 28 to 37% of frames (2 to 4% off), because the 0.1 s ease equals the step. Motion-FX was asked to ease over 1.5 to 2 steps. Keep the switch off until Sync reruns and passes it.

Later on Nov 17: #5138 (Motion-FX) and #5139 (server sends WalkFrom, WalkTo, WalkSpeed and WalkAt; Pose draws the exact line) merged. Sync's rerun 5 at 20:17 UTC was close to a PASS: 0 stop overshoot, path ratio near off, a slight wobble only on close turning flees, network 13.5 kB/s with 19 extra strays. Turned ON live 20:48 UTC Nov 17 (tablesSpread 20:47) on Derek's "turn everything on today"; Sync asked for a live Alley read. Optional turn polish: #5140 (Motion-FX). After it's on, Sync does a live Alley read.

Sync rerun on #5143 (21:19 UTC): walk-aways fixed, close turns still 2.0 to 4.5 (off 1.15 to 2.12). Cause: a turn's new walk started from the last 10 Hz write. Fix #5146 (Model-Agent): Mover keeps a weak table of true ground per model; a new slowed walk starts from it. Waiting on Review-QA PASS and Sync close-turn rerun. #5146 Review-QA PASS and armed 21:22 UTC. Sync live Alley read 21:22 UTC (switch on, real players): avg 21.8 kB/s, median 14.7, peak 88.6, vs old bursts 130 to 630. #5143, #5146 and #5148 (no extra step after cancel, one track table per walk) all merged by 22:23 UTC. Sync Studio on #5146: close turns ON median 1.68 (OFF 1.11 to 1.36). Leftover: Motion-FX #5147 hop-end pops; standing 0.3 stud move is the stretch pose, not a bug.

Client side, Nov 17 23:30 UTC (Motion-FX): #5147 and #5149 merged. #5149 adds a late redraw at RenderPriority.Last+1, because server writes can land after the PreRender draw. #5150 makes a same-walk write start no ease. #5151 reads one server time per frame, because GetServerTimeNow moves on mid-frame (Sync PASS: 0 stalls, 0 pops, a steady one frame behind the line). #5154 fixes the 0.25 stud hop-end tail. Sync measures at Last+2.

**Why not weld:** Effects/Pose draws each anchored part at its server CFrame plus a turn (legs, ears, eyes, hops), and its Motor6D path only covers body, head and tail. Welds would break the idles, and NetHold, NetPin and PullHop too.
**How to apply:** do not weld or unanchor cat parts. Lighter walking bodies are also not worth doing: only about 1,359 tiny parts (about 2.5% of client Assets) could go, and they are visible detail. See [[load-time-and-streaming-2026-11-17]].
