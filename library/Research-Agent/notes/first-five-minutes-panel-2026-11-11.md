# First five minutes panel, v1 (Nov 10, 186 new players)

Built from step_time (players and average account seconds per step) and quit_state (leavers whose furthest step was that step). Stalls come from step_stall, which only has about 30 players so far (events from #3099 live since about 00:03 Nov 11), so the stall column is direction only. Averages and counts only: the Analytics API has no median or p90.

| Step | Players reached | Of previous | Average step_time | Leavers whose furthest step this was | Average seconds those leavers played | Stalls (30 s or more) |
|---|---:|---:|---:|---:|---:|---:|
| first_catch | 149 |  | 104 s |  |  |  |
| first_checkin | 149 | 100% | 115 s |  |  |  |
| first_customer_served | 139 | 93% | 121 s | 35 | 208 s |  |
| second_cat | 105 | 76% | 196 s | 10 | 182 s | 8 |
| first_table | 93 | 89% | 213 s |  |  |  |
| first_tip_collected | 93 | 100% | 214 s | 2 | 274 s |  |
| bowl_bought | 90 | 97% | 218 s | 2 | 305 s |  |
| first_bait | 88 | 98% | 230 s | 10 | 254 s | 4 |
| first_bait_resolved | 68 | 77% | 378 s |  |  |  |
Reading:
- The 2 to 5 minute leak is the second cat. 35 leavers quit after the first customer at about 208 s, and the next 10 after the second cat itself. That is 45 of 131 leavers before Tier 2.
- Time to the second cat averages 196 s, against 121 s for the first customer. About 75 s of wait or searching, which is what the trail (#3042) and the night text (#3256) are meant to cut.
- The bait step is the second wait: the first bait lands at 230 s and resolves at 378 s (148 s). 10 leavers stopped at first_bait.
- From the first table to the first bait the steps lose under 5% each, so the early money loop is not where players leave.
- Open: quit_snapshot (idle, screen, afford) has 11 leavers; read it again at 100 leavers (around Nov 12).
