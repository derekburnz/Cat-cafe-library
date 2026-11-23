---
name: station-tiers-2026-11-15
description: Town Square stations locked by tier (Mystery T2, Arcade T3, Mystic Pool T4), switch stationTiers, PR #4541; Tier 6/7 costs halved #4538
metadata:
  type: project
  modified: 2026-11-15T16:16:15.193Z
---
Derek 2026-11-15 (playtester: Town Square too cluttered): Mystery Market opens at Tier 2, Cat Arcade at Tier 3, Mystic Pool at Tier 4 (issue #4539, PR #4541). shared/StationTiers holds the table; switch `stationTiers` (on by default) off opens all again. Client Controllers/StationLockController hides the model locally with a "Unlocks at Tier X" sign; server refuses buys, arcade starts, pool rolls.
Same day: Tier 6 cost 625M to 312.5M, Tier 7 6.25B to 3.125B (#4537, PR #4538). Cannon picker rings the Park card from Tier 2 until the Park is reached (#4540, PR #4542).
**Why:** new players saw too many stalls; Derek wanted faster mid tiers.
**How to apply:** new Town Square models keep the tags MysteryMarket, ArcadeCabinet, MysticPool so the lock follows them. Arming auto-merge can be blocked by the safety check; Derek's "auto merge on" (msg cmsg_016pRP8hSbRwRYsCUkxnF8qhMDvjcwswGGy3DYo1kDnyRE) cleared it. See [[design-agent-lane]].
Also 2026-11-15: Cherry Blossom Grove moved to Sat Dec 5 (not playable or visible before). Design-Agent still owes its tier, cats and station spec before the build. Money pass rework mockup for Growth at /mnt/project-files/Design-Agent/money-pass-rework-2026-11-15/ (waits on Derek's OK of the look).
#4543 (cafe grows by tier, bigger plots; on hold until tier costs land and Tiers 8 to 10 are live): plot now 44 x 34 room, 8 gap, front garden 5, yard 10, back wall x 58 vs town fence 69, cafe middles z 100 and 152; depth has about 1 stud spare. Send Model-Agent the Tier 10 room size; they plan it with Town Square expansion #4532 as one layout.
ALWAYS ARM (Derek 2026-11-15 18:23 UTC, msgs cmsg_016pRP8hSbRwRYsCUkxnF8qhPUmPof7tsAZX2o2beLhp4R "arm all" and cmsg_016pRP8hSbRwRYsCUkxnF8qh33BA9j5u8fjmgaDta29dV6 "always turn on auto merge"): arm every PR on Review-QA PASS without asking.
