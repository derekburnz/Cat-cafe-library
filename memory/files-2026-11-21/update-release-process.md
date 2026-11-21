---
name: update-release-process
description: Derek's standing process for every update release (Nov 14 2026): @everyone, icon countdown, next-update asks, live check, admin events
metadata:
  type: feedback
  modified: 2026-11-14T16:28:17.911Z
---

Derek 2026-11-14 16:23 UTC, standing rule for every update:
- @everyone group announcement at release, only after the live check passes (Growth-Agent).
- Icon countdown with hourglass badges from 24 h out for whichever update is next (TOMORROW/24H, 12H, 6H, 3H, 1H, 30 MIN, NOW!), NOW! kept 1 h after release (Growth-Agent).
- From 10 min after an update until the next one starts, prompt players to mark the next update interested: Config.UpdateEvents lists every upcoming Roblox Event; EventRsvp.QUIET_AFTER_SECONDS = 600 holds the ask 10 min after any listed start (#4229). Add each new Event to UpdateEvents well ahead.
- Confirm the update actually went live every time (publish green, new place version, merged PRs in it, switches on), ready well in advance so scheduled restarts are never delayed. Gameplay-Engineer arms 90 min before and posts the live check in its thread by T-30.
- Restart warnings say ADMIN EVENTS come next (RestartNotice.ADMIN_LAUNCHES / ADMIN_WORDS), and admin events run after every restart.

**Why:** Derek wants every update to hit peak players with no missed steps.
**How to apply:** run sheet at Growth-Agent/copy-2026-11-14/update-run-sheet.md; see [[tier-ladder-and-sunday-areas-2026-11-14]] for the current dates (Nov 14 22:00, Nov 15 20:00, Nov 18 20:00, Nov 21 20:00 UTC). SCHEDULE CHANGE Derek 17:59/18:02 UTC Nov 14: Rift Run moved to Sun Nov 15 01:00 UTC (Sat 8 PM ET, busier than 10:30 PM per Growth's player counts), event 3176510604057903700, flip riftRun + secretTrait at that restart. Golden Fish Store not done, moved to Sun Nov 15 22:00 UTC (5 PM ET), event 8042541751075996433; its save v49 rides the Sun 20:00 chain, fishStore flips at the 22:00 restart. Both in RestartNotice (#4223) and UpdateEvents (#4229). Sunday's Notify Me ask uses the 3 NEW WORLDS event 8139939288161845916. 10 SECRET CATS moved to Mon Nov 16 03:30 UTC (Sun 10:30 PM ET, Derek 17:40 UTC Nov 14, "I will just delay it if we dont make it"); go/delay call by Sun 03:00 UTC to Growth.
