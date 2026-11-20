---
name: new-player-flow-live-2026-11-16
description: Bowl-first new player flow (#4674) went live 2026-11-16 01:43 UTC (place v713), catchFirst false; join-at-home and friend-join changes
metadata:
  type: project
  modified: 2026-11-16T01:45:14.975Z
---

New player flow (#4674) LIVE 2026-11-16: place version 713 published 01:43 UTC (hand publish, no restart); catchFirst set false 01:44 UTC (flags run 43787992424).
Flow: bowl cat, moved to Town cannon, Alleyway, 1 alley cat (Tabby + bowl cat + alley cat = 3 kinds), Rank Up (StartCoins $1,000 plus #4681 top-up), moved into the Park (#4675), then free play.
PRs: #4696 ($1,000 start, one alley cat), #4681 (top-up), #4675 (park move), #4678 (Alleyway Launch ring), #4523 (strip and goal card), #4694 (funnel v8), #4700 (paw prints). #4468 closed as done through #4681.
Pace.spec Tier 2 floors are 0.5 min since #4696 (Tier 2 about 0.9 min); the coins-last check became "rank up not before the cats".

Friends (#4702, PR #4706 merged): no friend location bubble; a friend join spawns like everyone (home), PalArrived still fired with no area for the wave and #3995 notes.
Join at home (#4716, PR #4717): every join waits 120 s for the save then moves to own front door; bowl-first new players go to their bowl after the first intro. Status at 01:45 UTC: code PASS, waiting Sync Studio re-run before arming.

**Why:** Derek's ASAP asks 2026-11-15/16 (flow; AFK rejoins landing in town).
**How to apply:** catchFirst false is the live order now; never flip it back without Derek. Old servers before v713 run older bowl-first code until the 03:30 UTC restart. See [[gameplay-engineer-lane]].
