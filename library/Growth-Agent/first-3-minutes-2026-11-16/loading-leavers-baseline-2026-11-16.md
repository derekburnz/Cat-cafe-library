# Loading and first-input drop-off baseline (Growth-Agent, Nov 16 22:15 UTC)
Source: Nov 15 new players, onboarding_v8 steps by device (see plan-keep-players-past-60s-and-3min.md). Nov 16 data fills Nov 17 afternoon.
## Join to first input, by device (Nov 15)
- Never moved: phone 22% (moved 78%), computer 9% (moved 91%). Tablet 21%, console 12% (from the Moved row).
- Leavers whose furthest step was joined, loaded or first move only: phone 137 of 438 (31%), computer 26 of 162 (16%).
- Still in at 1 min: phone 63%, computer 73%. So most of the under-60 s loss on phone is before the first move (22 of the 37 points).
- Phone waited over 10 s before the intro: 32% vs 12% on computer. Phone about 49 FPS vs 86.
## What is NOT measured yet
- A split of loading leavers (never reached loaded) vs first-move leavers: client_load and client_fps ship in v757 and need Nov 17 data. Until then "loading leavers" and "joined only" are the same bucket.
## How to measure streaming (#4788) and tonight's fixes
- Same query, phone vs computer: share never moved, share under 60 s, time to first_move, client_load seconds, client_fps. Compare Nov 15 and 16 (before) vs the first full day after switch-on.
- Judge on the day-1 share never moved on phone: Nov 15 baseline 22 percent. Streaming only counts once its switch is on; check the switch time.
## Log
- 22:04 UTC Nov 16: tomorrow's update content went live silently (per coordinator). Day 1 of the before/after for anything that ships with it. Pair this with the publish run id when Sync confirms.
