---
name: gameplay-engineer-2026-11-22
description: GE's Nov 22 PRs, switches and minutes for baseline 2, and the Christmas event row state
metadata:
  type: project
  modified: 2026-11-22T16:20:11.032Z
---

Gameplay-Engineer, Nov 22 2026 (new project).

Baseline 2 PRs from Derek's list (see [motion-fx-2026-11-22](motion-fx-2026-11-22.md) for Motion-FX's):
- #5659 rankChain (Rank Up chain, no 1.5 s rest; server RankUp limiter 2 per 1 s). Published 16:13:05 UTC, switch ON 16:14:39 UTC (flags run 45042607999).
- #5661 picnicFromCannon (Park Picnic Party starts from the cannon menu). Published 16:50:29 UTC, switch ON 16:51:34 UTC (run 45046103642). Last of GE's three baseline 2 items.
- #5662 richOnTable (rich bags move back onto tables as the cafe grows). Published 16:41:41 UTC, switch ON 16:43:08 UTC (run 45045269222).
- #5664 hoodWelcome (#5652, one stray of a missing kind on a Tier 3+ Neighbourhood landing, once per save; existing Tier 3+ saves also get it once). Published 17:31:16 UTC, switch ON 17:32:39 UTC (run 45049908336).
- #5644 Gift Stall buy (behind christmasEvent). Merged 16:31 UTC.

Christmas event row (#5665 claim, closed 16:58 UTC, both merged): #5666 part 1, 8 Snowglobe cats in Catalog plus Catalog.isEventArea (passed review, armed 16:18 UTC). #5667 part 2, SnowglobeSave rules, SnowglobeService row (strays, 12 flake patch, +40 a day, catch Snowflakes), TravelService "snowglobe" and the globe walk-in, profile.snowglobe.visitDay (no version bump). Everything is behind christmasEvent, which stays off until the Nov 29 plan, after every server runs this code (Review-QA: older servers may drop unknown cat ids).

Before handing a PR over, run the real luau-lsp: [local-ci-gate](local-ci-gate.md).

Evening: #5668 leaveLogFold published 21:02:50 UTC (run 45069708031), switch ON 21:03:41 UTC (flags run 45069841700). #5671 (Snowglobe Index page built via IndexBook.sections everyPage; Gift Stall prompt on its own SnowglobeStallFront part; giftStall false while off) merged 20:59 UTC, behind christmasEvent. #5672 eventFold (shared/EventFold, 9 dark events onto names that record) passed review 20:46, switch on at publish. See [[analytics-event-name-cap]]. eventFold ON 21:12:44 UTC (flags run 45070720106, #5672 published 21:11:36). #5673 spawnRetry (fresh start logs free_start spawn_alley or spawn_<why>; a missed Alleyway landing retries 5 s) armed 21:09 UTC, for Sync's Town Square spawn. spawnRetry ON 21:52:46 UTC (flags run 45074480428, #5673 published 21:51:57); Growth reads free_start spawn_* split by device Nov 23. MONEY PASSES HALVED (Derek 23:45 UTC Nov 22, #5674): 2x/3x/4x Money now R$5/10/15 on Roblox since 23:47 UTC (game-passes run 45085065053); repo copy PR #5675 merged 00:13 UTC Nov 23. VIP stays R$15. #5679 picnicNet (#5676: the net works within 12 studs of your own Picnic blanket inside the Park camp) published 00:26:59 UTC, switch ON 00:28:13 UTC Nov 23 (flags run 45088887732); Sync to re-test.

Nov 23: #5685 spawn_gone (17 of 181 fresh starts, all device unknown, likely leavers). #5687 spawnFollow ON 17:43:47 UTC Nov 23 (published 17:43:09): a replaced first character keeps the Alleyway start (CannonService firstOpen), free_start logs spawn_left / spawn_new_char / spawn_gone. #5690 clears firstOpen on a missing root. #5686 tablets: Design owns tabletScale; GE's part is #5689 fpsBucket (client_fps field 3 "std:q0:30-45"; read 45-60 and 60+ together). Next GE build for tablets waits on Growth's fps read (tablet lite mode or Tier 3 goal pointer).

Nov 24 minutes moved to [[gameplay-engineer-2026-11-24]].
