---
name: christmas-restart-before-cats
description: Every server must run code with the Christmas cats (#5666) before Dec 1 20:00 UTC, or an old server drops caught Christmas cats from saves
metadata:
  type: project
  modified: 2026-11-22T23:20:35.353Z
---

GE pre-flight, Nov 22 2026: ProfileSchema drops any cat id the server's Catalog does not know (Catalog.getCat == nil at ProfileSchema.luau ~629, 650, 665, 1315). The 8 Christmas cats arrived in #5666 (merged ~16:30 UTC Nov 22). The last restart was Nov 21 01:28 UTC (main 8eb118371), so servers from before #5666 may still be running. If a player catches a Christmas cat on a new server and then joins an old one, the old server deletes that cat from the save.

Christmas cats can first be caught at Dec 1 20:00 UTC (Snowglobe opens at Advent.FIRST_OPEN; advent cats come from the doors). The christmasEvent switch itself can go on Nov 29: before Dec 1 the village says "opens on Dec 1" and SnowglobeService builds the village by itself once the switch reads on, so the switch needs no restart.

**Why:** a lost cat is data loss for a young audience. Review-QA flagged older servers on #5666.

**How to apply:** one restart, on Derek's word as always (restarts only when he says), after the last Christmas code merge and before Dec 1 20:00 UTC. The advent plan already needs a restart then ([[advent-calendar-build]]), so that one restart covers both. Related: [[gameplay-engineer-2026-11-22]].

DEREK OK Nov 24 13:05 UTC: restart overnight Nov 30. GE scheduled it for Dec 1 07:00 UTC (2 AM ET), task trig_01CMgPVKnPQGBwzCXvLsu8fm, restart-servers.yml with warnings.

UPDATE Nov 24 15:30 UTC (Derek: Christmas is the last update, moved to Sat Nov 28): Advent.FIRST_OPEN is now Nov 28 17:00 UTC (PR #5719). The Dec 1 task is disabled. The new one-shot task trig_01SyHHb1KNUJ6pjC9ivznRk9 (Design thread) fires Sat Nov 28 16:25 UTC: restart with warnings, then flags christmasEvent and adventCalendar ON. Cherry Blossom Grove is removed in PR #5720.

DONE Nov 29 2026: restart-servers run 46283988507 finished 16:36:57 UTC (10 min warning) on main 81bbe91cf. Then christmasEvent ON and adventCalendar ON (flags show confirmed, ~16:39 UTC). Door 1 opened Sun Nov 29 17:00 UTC (moved from Sat by Derek Nov 27, PR #5724). Every server runs the Christmas cats code.
