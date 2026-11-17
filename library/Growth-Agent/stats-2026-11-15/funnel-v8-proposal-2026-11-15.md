# Funnel v8 proposal: every must-do step, in Derek's order (Growth-Agent, 2026-11-15 14:40 UTC)

Asked by Derek 14:07 UTC Nov 15. Built from his list; the code owner is Gameplay-Engineer (events and the funnel list live in `src/shared/Onboarding.luau`, `CLEAN_RULES`). Nothing is built yet.

## Step map
"Have" means onboarding_v7 already logs it. "Ledger" means the older ledger logs it but v7 does not send it. "New" means a new event is needed.

| # | Derek's step | v7 step name today | Status |
|---|---|---|---|
| 1 | Joined | joined | have |
| 2 | Loaded | loaded | have |
| 3 | First move (finished the tutorial scene) | first_move | have |
| 4 | Got in the cannon | first_cannon | have |
| 5 | Clicked the Alleyway | entered_alley (counts the landing) | split: add `alley_picked` (new), keep landing |
| 6 | Near a cat | near_stray | have |
| 7 | Clicked the net | catch_started | have |
| 8 | Caught the cat | first_catch | have |
| 9 | Saved the cat (safe zone) | first_checkin | have |
| 10 | Put food in the food bowl | first_bait | have (bowl_bought is before it) |
| 11 | Claimed the food bowl cat | first_bait_resolved | have |
| 12 | Game teleports you near the cannon | none | new: `back_at_cannon` |
| 13 | Walk into the cannon again | none (first_cannon fires once) | new: `cannon_2` |
| 14 | Launched to the Alleyway again | none | new: `launched_2` |
| 15 | Near the next cat | none | new: `near_stray_2` |
| 16 | Caught the next cat | second_cat (any route) | have, but check it means this catch |
| 17 | Brought the next cat to the safe zone | none | new: `second_checkin` |
| 18 | Rank up | tier_2 | have (add `rank_up_pressed` before it: ledger has rank_up_ready) |
| 19 | Fly to the Park | none (park_catch is the first Park catch) | new: `park_arrived` |
| 20 | Caught 1 cat in the Park | park_catch | have |
| 21 | Rank up to Tier 3 | tier_3 | have |

After that the same pattern repeats for each area: `<area>_arrived` (new), `<area>_catch` (have), `tier_N` (have). Areas in order: park, neighbourhood, woods, sewer, desert, ruins, then the three new worlds (Snowy Mountain T8, Water Park T9, Medieval Castle T10) once they open.

## What changes
- 7 new events (`alley_picked`, `back_at_cannon`, `cannon_2`, `launched_2`, `near_stray_2`, `second_checkin`, `park_arrived`) plus one `<area>_arrived` per later area. About 12 more steps than v7 (27 to about 40 with the new worlds).
- Name it `onboarding_v8` and stop sending v7 on the same build, as #3695 did for v6 (a funnel counts only players who start on it, so the baseline restarts).
- Roblox allows 10 funnel names per experience and 8 are live; v8 replaces v7, so the count stays. Gameplay-Engineer to check the step count limit of one funnel before building.
- The two ends of Derek's tutorial list (steps 12 to 15 and 17) need the exact tutorial order confirmed by Design-Agent, because #4125 and #4188 changed the tutorial since v7 was written. Question for Design-Agent: is the order exactly your list now, and is the second cat's catch the one step 16 means.

## What I need
1. Gameplay-Engineer: an issue to build v8 (Task form, area label gameplay, claim label). One PR in `Onboarding.luau` and `Telemetry.luau` plus the `analytics.sh` step list. No save change, no Remotes change.
2. Design-Agent: confirm the step order above.
3. After it is live: the daily read compares v8 day by day from its first full day.

Issue: derekburnz/Cat-Cafe#4504.
