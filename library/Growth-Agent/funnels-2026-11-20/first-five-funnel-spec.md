# Detail funnel for the new start: first_five_v1

Growth, Nov 20 2026. Derek 13:04 UTC: "make me 2 new funnels 1 for onboarding 10 overall and one for intricate details of everything in first 5 minute". Steps from Design's list (Design-Agent/new-start-2026-11-20/first-five-minutes-steps.md). Only for saves on the new start (freeStart), which read "free" in custom field 3.

## Funnel 1, overall: onboarding_v10 (already built, #5546)

joined, loaded, first_catch, first_home, catches_3, rank_ready, tier_2, park_arrived, park_catch, tier_3. No change asked.

## Funnel 2, detail: first_five_v1 (new)

A funnel has to be one ordered line, so the main line goes in the funnel and the optional things go in side events. Each step is logged once per save, in this order, and a later step also fills any earlier one that was missed (as v9 does).

| # | Step name | When | Logged today? |
|---|---|---|---|
| 1 | loaded | Loaded at the Alleyway landing | v10 |
| 2 | first_move | First move | yes (first_move) |
| 3 | catch_started | First swing of the net | yes in v9, needs carrying over |
| 4 | ring_try | First ring press | new |
| 5 | first_catch | First catch landed | v10 |
| 6 | chip_catch_paid | Chip 1 paid, "Catch a cat +100" | new |
| 7 | camp_ring | Walked onto the camp ring with the cat | new |
| 8 | first_home | Camp check-in, chip 2 paid | v10 |
| 9 | catch_2 | Second catch | new |
| 10 | catches_3 | Third catch | v10 |
| 11 | coin_chip_shown | Coin bar chip shown (to 1,500) | new |
| 12 | rank_ready | Gold RANK UP button shown | v10 |
| 13 | rank_tapped | RANK UP tapped | rankTap event, needs a funnel step |
| 14 | tier_2 | Tier 2 | v10 |
| 15 | cannon_glow_shown | Cannon glow shown | new |
| 16 | park_flight | Walked into a lit cannon, or picked the Park at an unlit one | new |
| 17 | park_arrived | Landed in the Park | v10 |
| 18 | park_catch_started | First Park swing | yes in v9 |
| 19 | park_catch | First Park catch | v10 |
| 20 | park_home | Park camp check-in | new |
| 21 | rank_ready_3 | Rank Up ready for Tier 3 | yes in v9 (tier_3_ready) |
| 22 | rank_tapped_3 | RANK UP tapped for Tier 3 | new |
| 23 | tier_3 | Tier 3 | v10 |

Custom fields on every step, same as v10: field 3 "free". The device comes from Roblox (Platform filter).

## Side events (custom events, each once per save unless noted, value = seconds of play since load)

| Event | Field 1 | Field 2 | Notes |
|---|---|---|---|
| start_time | first_catch, first_home, catches_3, rank_ready, tier_2, park_arrived, park_catch, tier_3 | | Seconds from load to each milestone, so averages read per step. Targets: first catch under 15 s, rank_ready about 55 s. free_start already carries first_catch. |
| start_side | home_tapped, bowl_walked, bowl_food, bait_scene_shown, bait_scene_none, bowl_cat_tamed, upgrades_opened, store_opened | | Only in the first 5 minutes of play. |
| start_stall | cat or camp | progress_yes or progress_no (progress within 10 s of the glow) | Each time the stall glow shows, up to 4 a save. |
| start_miss | alley_1, alley_2, alley_3, park_1, park_2, park_3 | | One per miss on the first three catches in each place, up to 6 a catch. Value 1. |
| start_cannon | town or camp (which cannon lit) | lit_walk or picker (how they went) | With step 16. |
| start_window | window name | | Any window that opens in the first 3 minutes of play. By plan there are none, so each row is a bug or the player's own tap. |
| rankTap | (as today) goal or strip | | Keep as is. |

## Alive marks

playtime_v1 already has moved, 30 s, 1, 2, 3, 4 and 5 minutes. Ask: make sure its steps carry field 3 "free" for new start saves, so it filters the same way.

## Also

- Add onboarding_v10, first_five_v1 and the side events to tools/opencloud/analytics.sh so the daily read lists them.
- No A/B arms on any of this (Derek ended all tests Nov 20).
