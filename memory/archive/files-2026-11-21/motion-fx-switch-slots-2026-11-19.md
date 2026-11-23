---
name: motion-fx-switch-slots-2026-11-19
description: Motion-FX switch-on slots for Nov 19 UTC (quickFirstRings 01:15, GE bigNet 03:20, firstCatchWow 05:25, gemsShrink 07:30) and Nov 18 Christmas client PRs
metadata:
  type: project
  modified: 2026-11-18T20:19:49.928Z
---
SUPERSEDED Nov 18 23:03 UTC: Derek said push all switches out asap, no 2 h spacing. quickFirstRings, gemsShrink and firstCatchWow are ALL ON since 23:05 to 23:24 UTC Nov 18. The scheduled tasks are deleted. Trap: flags.yml has a concurrency group, so a pending run is dropped when another queues; dispatch one at a time.
Old plan (void):
- quickFirstRings 01:15 UTC Nov 19 (trig_012zDdK1nLyqpcEaX1fZTQxm)
- GE bigNet 03:20 UTC Nov 19 (combined plan with GE; quickFirstRings is Motion-FX only). GE next 09:35; nothing 12:00 to 16:00 Nov 19 (Thu 14:00 D1 hook), then 16:05+.
- firstCatchWow 05:25 UTC Nov 19 (trig_01Bu2Xsq6jfDbpPdWYwv5nY7). Sync's #5301 recheck passed after #5349 (slow held each frame).
- gemsShrink 07:30 UTC Nov 19 (trig_01KPDWgyQeVSMAi9R3y2m8fc). Sync's #5313 recheck passed with far 80 (#5342).
Earlier Nov 18 switches: kingCatInfo 18:45, tier4Easy 19:00, rankUpSteps 21:00, nextGoalBeat 23:10.

Christmas client half (claim #5347) merged Nov 18 as #5348:
- UI.giftStall.setView({snowflakes, items={{id,name,cost,owned}}}) and UI.giftStall.setBuy(fn(id)).
- Effects/SnowglobeFlakes reads Ready on SnowglobeFlake models and state.snowflakes from ProfileSync.
- GE wires the remote on Nov 25.
- #5350 follow-up: the closed window does not repaint.

**Superseded Nov 18 23:04 UTC:** Derek wants switches on the same hour their PR publishes, no spacing. See [[switches-on-right-away-2026-11-18]]. The slots below are void.

**Why (old):** a switch may not go on within 2 hours of another.
**How to apply:** before scheduling a switch, avoid these slots. See [[christmas-event-dec1-2026]].

Story clip cut (Growth template, Nov 18): /mnt/project-files/Motion-FX/story-clips/story.py STORY.json. Kokoro af_bella via kokoro-onnx; the model files must be downloaded to /tmp/claude-0/kokoro on each new container. S1 is about 14 s with the reveal held 3 s and a last pill "0.09% from the cheapest food". It waits on Sync's real takes (coins, kibble, wait, reveal), then goes to Growth for Derek's OK.
