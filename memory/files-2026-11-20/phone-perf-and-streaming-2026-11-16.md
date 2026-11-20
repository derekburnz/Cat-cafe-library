---
name: phone-perf-and-streaming-2026-11-16
description: Phone load and FPS work Nov 16 (#4783): new client_load and client_fps events, census facts (streaming off, shadows off, 127k parts), streaming prep PRs for #4788
metadata:
  type: project
  modified: 2026-11-16T12:40:44.104Z
---
Phone players leave early (32% wait over 10 s, about 49 FPS vs 86 PC). Gameplay-Engineer's work on #4783 and #4788, 2026-11-16:

- Analytics (live v754 / #4787 after): `client_load` (every player once, seconds from PlayerAdded to world ready; device, client bucket, first/back) and `client_fps` (average FPS 0-1, 1-3, 3-10 min; device, m1/m3/m10, low|std:q<quality>). client_load is only right from #4787's version on.
- Census (Sync, Studio client, main): Workspace.StreamingEnabled=false (TargetRadius 1024, MinRadius 64), Lighting.GlobalShadows=false, about 127k parts on every client in town or Alleyway, 13.6k within 150 studs of spawn. Shadows are already off, so CastShadow trims do nothing. Scripts: /mnt/project-files/Gameplay-Engineer/perf-2026-11-16/census*.luau; results Library Sync-Agent/census-2026-11-16.md.
- Phone FPS: #4785 sky steps 0.5 s on phones (tier low) outside eases; follow-up branch claude/phone-sky-night keeps 0.1 s at night (night is 45 s and fast).
- Streaming (#4788, Derek OK 12:29 UTC, switch-on only after the Wed Nov 18 update): #4789 Util/StreamAround before server teleports (no-op while off); #4792 area backdrops no longer Persistent, SpawnPoints a Persistent Model, admin fish DroppedAt. Travel's own trips get StreamAround after the Harvest fold (Harvest branch rewrites those lines). Controllers list A needs no change (all on-demand or polling).
- #4793 makes Plot_<n> cafes Persistent (about 50 client Plot-tag lookups). Trade-off: all 8 cafes stay on every device; if the switch-on memory read is high, move home marker and check-in to attributes on a small Persistent stub.
- Switch-on PR #4796 (draft, ON HOLD, do not arm before the Wed Nov 18 update is live; needs its own restart): Workspace StreamingEnabled, TargetRadius 1024, MinRadius 128, IntegrityMode MinimumRadiusPause, StreamOutBehavior Opportunistic. Publish is a plain `rojo build` of default.project.json, so Workspace and Lighting props come only from that file (Lighting is not in it).
- Lights: the census 389 counts every Light, mostly WorldController night lights that are off by day and capped at 16 near at night (#4311). No lights in assets or server code. census3 result (Sync-Agent/census3-2026-11-16.md): 1 light on by day, 19 at night, no shadows; 134 billboards on by day (118 cat mood icons, 20 stud cutoff); 0 highlights. Lights and billboards are NOT the phone cost; part count is. Model-Agent is cutting town part counts (paving tiles, lamp baskets, For Rent sets) on #4783.
- Live: #4784 v755 (client_fps right from v755), #4787/#4789/#4792/#4793 in v757 (client_load right from v757; Growth told). #4795 merged 13:07 UTC.
- Sync early pass of #4796 (13:10 UTC, dev copy): landings in all 10 areas solid, tutorial fine, town client 57k parts / 217k instances vs 127k / 295k, 0 errors. One break: 296 night lights on (vs 19); fix #4801 (WorldController madeLights set, strong dayLooks with prune). Cutscenes DragonStageCut, DragonRise, ContextCut untested.
- Thread ids: Review-QA cmsg_016pRP8hSbRwRYsCUkxnF8qhDpxPYu4aQC2qLBKiX6LoDV, Sync cmsg_016pRP8hSbRwRYsCUkxnF8qh3PBczsgyov96ofP6BKCwv9.
- Still Persistent on purpose: town backdrop, town stations (markers), every cannon, Zones, night fences, cafe decor, dealer cart. Revisit cannons and decor if memory stays high after switch-on.

**Why:** the streaming switch-on is a place property in default.project.json and needs a restart update of its own.
**How to apply:** keep audit fixes safe with streaming off; see [[harvest-hollow-merge-plan]] for the Tue conflict note.
