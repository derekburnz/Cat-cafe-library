---
name: cat-cafe-gameplay-engineer-queue
description: Gameplay-Engineer's work order as of 2026-11-03 02:06 UTC (done, in flight, next), worked from GitHub issues; details in linked files
metadata:
  type: project
  modified: 2026-11-03T02:28:33.843Z
---

Rules: Derek 10-28 finish the current task, new asks go to the bottom, skip what is done. Derek 11-03 01:14 (low weekly usage, friend takes over later): every open request is a GitHub issue with details; grab work from issues (claim label, rule 15 claim before shared files like Config/Remotes/DataService).

Done and live before 11-03 (git log has the list): F84 to F103 server halves, F85 long areas, F91 front lawn (save v28), bigger cafes #921 (44 x 34). Save bumps: v25 #801, v26 #809, v27 #850, v28 #902. Details [[cat-cafe-f85-long-areas]] [[cat-cafe-f102-trade-shapes]] [[cat-cafe-f101-rally-hooks]] [[cat-cafe-f91-lawn-hooks]].

CrateReelLanded type Signal.Signal<string?> is in #1007 (was owed to Sound-Agent). Do NOT add BaitPlaced/BaitArrive/BaitTame/BaitLetGo/GoldReveal/OfflineClaim moments.

11-03 playtest batch (Derek 00:45 to 01:14), state at 02:06 UTC:
- Merged: #929 signpost (closes #944), #930 CannonHeading, #931 net landing marker (#938), #936 rescue one bar, trees too (#935), #998 leaderboards show players in the server (#941), #993 net away on Town Square (#943, also N345). No save bumps.
- #941 finding: live leaderboard stores were empty because no live profile was saved since 10-31 (all tests in Studio, which never writes). Not a write bug. Read-only checks LeaderboardCheck.luau and ProfileActivityCheck.luau run via run-luau.yml (actions_run_trigger on main). At 02:03 the Open Cloud key got HTTP 403 on the universe (group transfer); Tools-Agent owns it.
- Also merged by 02:22: #991 NetSmackDelay 0.22 (with AE's #1005), #1007 intro Moments.IntroCut(at, nextSeconds) for #958.
- STOPPED 02:30 (Derek 97% usage, rest to the friend). Only open item: #1002 cannon beats 4.0/2.6 + CannonCloudsAt 2.0, CannonTouchdownAt 3.5, Intro.STAND_AT 2.05 (passed review) merges right after AE's arc PR; AE asked to merge it. Handover notes on #939, #941, #958 and /mnt/project-files/Gameplay-Engineer/handover-2026-11-03.md.
- 03:08 filed #1023 Bellhop cat no face / blocky after claim (unclaimed, for the friend; guess: face images not shared after group move, or Effects sitCopy failing).
- #942 Index claim all already exists; button styling is UI-Engineer's.

Hooks other threads wait on: [[cat-cafe-engineer-contracts]], [[cat-cafe-f100-camp-extras-hooks]].

**Why:** the thread may end mid-queue; a new Gameplay-Engineer or the friend needs the order without asking Derek again.
**How to apply:** check each item against main and its issue before building; update as items land.
