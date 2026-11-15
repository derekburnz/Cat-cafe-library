# Onboarding drops for #4097 and #4098, Nov 14 (analytics run 43702270578, read 2026-11-15 12:05 UTC)

Window: Nov 14 UTC (days=1, the run of 10:04 UTC Nov 15). This is the first whole day after the all-ages unlock (Nov 14 00:56 UTC), so treat it as a break point: the Nov 13 file is the "before", and this day is almost all "after" (only the first 56 minutes are under the old audience). Averages only, since the API gives no medians. Counts are players. "Unknown" device rows are left out below. This reuses run 61's queries instead of a new run, to spare CI runners during the freeze.

## Summary (Nov 14, with Nov 13 in brackets)
- The biggest early leave point is still the furthest step first_bait_resolved: 241 new players (223). Phone 102, Tablet 102, Computer 21, Console 14. Most left 1 to 10 minutes in (91 at 61-180 s, 121 at 3-10 m).
- New after the unlock: far more players leave right at the start. first_move 154 (56) and near_stray 119 (45), mostly phone and tablet (first_move: Phone 81, Tablet 54; near_stray: Phone 73, Tablet 40), and mostly within 3 minutes (first_move 118 of 154; near_stray 94 of 119). Younger players who never reach the first cat are the new loss. Then first_role_assigned 146 (118, Console 37), loaded 93 (86, 76 within 60 s) and joined 47 (40).
- The second cat trail is weaker. Phone: 189 shown, 10 followed (5%, was 14%), 4 caught through it. Computer: 64 shown, 6 followed (9%, was 34%), 4 caught. Tablet: 183, 21 and 11. Console: 72, 12 and 9. The second cat itself (any route) reaches 198 phone, 216 tablet, 79 computer and 60 console players, so players still get it, just not from the trail.
- served_to_second_cat is still short: 28 s on phone and tablet, 20 s on computer, but 73 s on console.
- Leavers before Tier 2: 925 not ready to rank up and 50 ready. 721 of 1,049 had under 25% of the Tier 2 cost. By kinds of cat owned: 1 kind 497, 2 kinds 167, 3 kinds 199. Above Tier 1 (#4189 field): Tier 3 short on kinds 31 against coins 2, and Tier 4 short on kinds 10 and rarity 4.
- Full cat slots at Tier 1: 273 players (509). Tablet 113, Phone 83, Computer 43, Console 34.

What it points at: the all-ages audience needs the first 3 minutes to be easier on touch (first move and finding the first stray). That is #4307 and the easier touch catches (live since the 01:00 UTC Nov 15 restart, so the Nov 15 day is the first read with them). The second cat trail is now followed by under 10% on phone and computer, so the trail is not doing its job.

#### New players leaving: by device and furthest clean step (#4097) (new_player_left, CustomEventCountUser by Platform,CustomField1)

| CustomField1 | Platform | Value |
|---|---|---:|
| bowl_bought | Computer | 1 |
| bowl_bought | Console | 1 |
| bowl_bought | Tablet | 1 |
| catch_started | Phone | 3 |
| desert_catch | Computer | 1 |
| desert_catch | Phone | 1 |
| done | Computer | 1 |
| done | Phone | 1 |
| entered_alley | Console | 1 |
| entered_alley | Phone | 25 |
| entered_alley | Tablet | 7 |
| first_bait | Tablet | 1 |
| first_bait_resolved | Computer | 21 |
| first_bait_resolved | Console | 14 |
| first_bait_resolved | Phone | 102 |
| first_bait_resolved | Tablet | 102 |
| first_cannon | Phone | 1 |
| first_cannon | Tablet | 1 |
| first_catch | Computer | 2 |
| first_catch | Phone | 11 |
| first_catch | Tablet | 8 |
| first_move | Computer | 7 |
| first_move | Console | 10 |
| first_move | Phone | 81 |
| first_move | Tablet | 54 |
| first_role_assigned | Computer | 16 |
| first_role_assigned | Console | 37 |
| first_role_assigned | Phone | 49 |
| first_role_assigned | Tablet | 43 |
| first_table | Tablet | 1 |
| joined | Console | 2 |
| joined | Phone | 25 |
| joined | Tablet | 19 |
| loaded | Computer | 7 |
| loaded | Console | 8 |
| loaded | Phone | 35 |
| loaded | Tablet | 41 |
| near_stray | Computer | 2 |
| near_stray | Console | 4 |
| near_stray | Phone | 73 |
| near_stray | Tablet | 40 |
| neighbourhood_catch | Computer | 6 |
| neighbourhood_catch | Console | 3 |
| neighbourhood_catch | Phone | 5 |
| neighbourhood_catch | Tablet | 7 |
| park_catch | Computer | 11 |
| park_catch | Console | 3 |
| park_catch | Phone | 19 |
| park_catch | Tablet | 23 |
| sewer_catch | Computer | 3 |
| sewer_catch | Phone | 2 |
| sewer_catch | Tablet | 3 |
| tier_2 | Computer | 4 |
| tier_2 | Console | 10 |
| tier_2 | Phone | 19 |
| tier_2 | Tablet | 16 |
| tier_3 | Computer | 5 |
| tier_3 | Console | 3 |
| tier_3 | Phone | 6 |
| tier_3 | Tablet | 7 |
| tier_4 | Computer | 2 |
| tier_4 | Phone | 2 |
| tier_5 | Computer | 1 |
| tier_5 | Console | 1 |
| tier_5 | Phone | 1 |
| tier_6 | Console | 1 |
| woods_catch | Computer | 5 |
| woods_catch | Console | 1 |
| woods_catch | Phone | 1 |
| woods_catch | Tablet | 2 |

#### New players leaving: average seconds in session, by device and furthest step (#4097) (new_player_left, CustomEventAvgValue by Platform,CustomField1)

| Platform | CustomField1 | Value |
|---|---|---:|
| Computer | bowl_bought | 523 |
| Computer | desert_catch | 11780 |
| Computer | done | 5773.5 |
| Computer | first_bait_resolved | 182.7 |
| Computer | first_catch | 106.5 |
| Computer | first_move | 90.7 |
| Computer | first_role_assigned | 110.1 |
| Computer | loaded | 22.9 |
| Computer | near_stray | 86 |
| Computer | neighbourhood_catch | 1767.2 |
| Computer | park_catch | 616.8 |
| Computer | sewer_catch | 5047.3 |
| Computer | tier_2 | 278.2 |
| Computer | tier_3 | 1141.6 |
| Computer | tier_4 | 2319.5 |
| Computer | tier_5 | 2639 |
| Computer | woods_catch | 3623.5 |
| Console | bowl_bought | 159 |
| Console | entered_alley | 105 |
| Console | first_bait_resolved | 268.5 |
| Console | first_move | 65.4 |
| Console | first_role_assigned | 186.7 |
| Console | joined | 19 |
| Console | loaded | 15.8 |
| Console | near_stray | 246.2 |
| Console | neighbourhood_catch | 1330.7 |
| Console | park_catch | 540.3 |
| Console | tier_2 | 544.4 |
| Console | tier_3 | 1237.7 |
| Console | tier_5 | 4838 |
| Console | tier_6 | 5840 |
| Console | woods_catch | 2623 |
| Phone | catch_started | 73 |
| Phone | desert_catch | 1442 |
| Phone | done | 8517 |
| Phone | entered_alley | 115.5 |
| Phone | first_bait_resolved | 289.1 |
| Phone | first_cannon | 65 |
| Phone | first_catch | 97.6 |
| Phone | first_move | 171.0 |
| Phone | first_role_assigned | 173.5 |
| Phone | joined | 22 |
| Phone | loaded | 52.1 |
| Phone | near_stray | 157.6 |
| Phone | neighbourhood_catch | 1744.4 |
| Phone | park_catch | 847 |
| Phone | sewer_catch | 5678 |
| Phone | tier_2 | 325.9 |
| Phone | tier_3 | 1277 |
| Phone | tier_4 | 1874 |
| Phone | tier_5 | 2722 |
| Phone | woods_catch | 557 |
| Tablet | bowl_bought | 202 |
| Tablet | entered_alley | 186.2 |
| Tablet | first_bait | 252 |
| Tablet | first_bait_resolved | 318.1 |
| Tablet | first_cannon | 7 |
| Tablet | first_catch | 165.7 |
| Tablet | first_move | 125.2 |
| Tablet | first_role_assigned | 124.6 |
| Tablet | first_table | 143 |
| Tablet | joined | 21.0 |
| Tablet | loaded | 78.8 |
| Tablet | near_stray | 115.3 |
| Tablet | neighbourhood_catch | 1182.7 |
| Tablet | park_catch | 645.0 |
| Tablet | sewer_catch | 4063.8 |
| Tablet | tier_2 | 540.2 |
| Tablet | tier_3 | 738.1 |
| Tablet | woods_catch | 3220.3 |

#### New players leaving: by furthest step and bounce window (#4097) (new_player_left, CustomEventCountUser by CustomField1,CustomField3)

| CustomField1 | CustomField3 | Value |
|---|---|---:|
| bowl_bought | 3-10m | 2 |
| bowl_bought | 61-180s | 1 |
| catch_started | 0-60s | 1 |
| catch_started | 61-180s | 2 |
| desert_catch | 0-60s | 1 |
| desert_catch | 10m+ | 2 |
| done | 10m+ | 2 |
| entered_alley | 0-60s | 15 |
| entered_alley | 10m+ | 1 |
| entered_alley | 3-10m | 4 |
| entered_alley | 61-180s | 14 |
| first_bait | 3-10m | 1 |
| first_bait_resolved | 0-60s | 15 |
| first_bait_resolved | 10m+ | 23 |
| first_bait_resolved | 3-10m | 121 |
| first_bait_resolved | 61-180s | 91 |
| first_cannon | 0-60s | 1 |
| first_cannon | 61-180s | 1 |
| first_catch | 0-60s | 7 |
| first_catch | 3-10m | 5 |
| first_catch | 61-180s | 10 |
| first_move | 0-60s | 47 |
| first_move | 10m+ | 2 |
| first_move | 3-10m | 36 |
| first_move | 61-180s | 71 |
| first_role_assigned | 0-60s | 34 |
| first_role_assigned | 10m+ | 4 |
| first_role_assigned | 3-10m | 27 |
| first_role_assigned | 61-180s | 85 |
| first_table | 61-180s | 1 |
| joined | 0-60s | 44 |
| joined | 61-180s | 3 |
| loaded | 0-60s | 76 |
| loaded | 10m+ | 1 |
| loaded | 3-10m | 5 |
| loaded | 61-180s | 11 |
| near_stray | 0-60s | 26 |
| near_stray | 10m+ | 2 |
| near_stray | 3-10m | 25 |
| near_stray | 61-180s | 68 |
| neighbourhood_catch | 10m+ | 20 |
| neighbourhood_catch | 3-10m | 1 |
| park_catch | 0-60s | 1 |
| park_catch | 10m+ | 28 |
| park_catch | 3-10m | 27 |
| sewer_catch | 10m+ | 8 |
| tier_2 | 0-60s | 1 |
| tier_2 | 10m+ | 11 |
| tier_2 | 3-10m | 33 |
| tier_2 | 61-180s | 7 |
| tier_3 | 10m+ | 19 |
| tier_3 | 3-10m | 2 |
| tier_4 | 10m+ | 4 |
| tier_5 | 10m+ | 3 |
| tier_6 | 10m+ | 1 |
| woods_catch | 10m+ | 8 |
| woods_catch | 3-10m | 1 |

#### Players per step by device (step_time, second cat trail) (#4097) (step_time, CustomEventCountUser by Platform,CustomField1)

| Platform | CustomField1 | Value |
|---|---|---:|
| Computer | bowl_bought | 34 |
| Computer | carrying_first_cat | 101 |
| Computer | catch_card_opened | 107 |
| Computer | catch_started | 106 |
| Computer | entered_alley | 101 |
| Computer | first_bait | 70 |
| Computer | first_bait_resolved | 82 |
| Computer | first_bin | 34 |
| Computer | first_camp_collect | 38 |
| Computer | first_cannon | 104 |
| Computer | first_catch | 99 |
| Computer | first_checkin | 101 |
| Computer | first_circle_hit | 107 |
| Computer | first_customer_served | 76 |
| Computer | first_equip_best | 12 |
| Computer | first_goal_done | 81 |
| Computer | first_move | 112 |
| Computer | first_offline_claim | 10 |
| Computer | first_park_catch | 45 |
| Computer | first_pass_claim | 32 |
| Computer | first_pass_xp | 46 |
| Computer | first_rescue_done | 65 |
| Computer | first_rescue_started | 65 |
| Computer | first_robux_purchase | 1 |
| Computer | first_role_assigned | 99 |
| Computer | first_store_open | 39 |
| Computer | first_stray_in_view | 106 |
| Computer | first_tip_collected | 126 |
| Computer | first_window_opened | 68 |
| Computer | first_wow_cat | 76 |
| Computer | five_cats | 50 |
| Computer | grand_opening_done | 8 |
| Computer | joined | 123 |
| Computer | loaded | 124 |
| Computer | near_stray | 110 |
| Computer | new_kind_trail_followed | 20 |
| Computer | new_kind_trail_shown | 30 |
| Computer | next_goal_shown | 101 |
| Computer | pass_level_5 | 21 |
| Computer | rank_up_card_seen | 47 |
| Computer | rank_up_ready | 53 |
| Computer | rescue_trail_followed | 34 |
| Computer | rescue_trail_shown | 56 |
| Computer | returned_next_day | 11 |
| Computer | second_cat | 79 |
| Computer | second_cat_caught | 4 |
| Computer | second_cat_trail_followed | 6 |
| Computer | second_cat_trail_shown | 64 |
| Computer | starter_cat | 9 |
| Computer | tier_2 | 45 |
| Computer | tier_3 | 33 |
| Computer | tier_4 | 19 |
| Computer | tut_0_shown | 124 |
| Computer | tut_1_shown | 105 |
| Computer | tut_4_shown | 85 |
| Console | bowl_bought | 34 |
| Console | carrying_first_cat | 94 |
| Console | catch_card_opened | 104 |
| Console | catch_started | 99 |
| Console | entered_alley | 101 |
| Console | first_bait | 59 |
| Console | first_bait_resolved | 57 |
| Console | first_bin | 22 |
| Console | first_camp_collect | 20 |
| Console | first_cannon | 102 |
| Console | first_catch | 96 |
| Console | first_checkin | 97 |
| Console | first_circle_hit | 98 |
| Console | first_customer_served | 72 |
| Console | first_equip_best | 7 |
| Console | first_goal_done | 83 |
| Console | first_move | 116 |
| Console | first_offline_claim | 3 |
| Console | first_park_catch | 26 |
| Console | first_pass_claim | 12 |
| Console | first_pass_xp | 26 |
| Console | first_rescue_done | 51 |
| Console | first_rescue_started | 49 |
| Console | first_role_assigned | 92 |
| Console | first_store_open | 37 |
| Console | first_stray_in_view | 103 |
| Console | first_tip_collected | 124 |
| Console | first_window_opened | 64 |
| Console | first_wow_cat | 60 |
| Console | five_cats | 36 |
| Console | grand_opening_done | 6 |
| Console | joined | 124 |
| Console | loaded | 120 |
| Console | near_stray | 106 |
| Console | new_kind_trail_followed | 21 |
| Console | new_kind_trail_shown | 24 |
| Console | next_goal_shown | 94 |
| Console | pass_level_5 | 9 |
| Console | rank_up_card_seen | 35 |
| Console | rank_up_ready | 42 |
| Console | rescue_trail_followed | 35 |
| Console | rescue_trail_shown | 45 |
| Console | returned_next_day | 8 |
| Console | second_cat | 60 |
| Console | second_cat_caught | 9 |
| Console | second_cat_trail_followed | 12 |
| Console | second_cat_trail_shown | 72 |
| Console | starter_cat | 5 |
| Console | tier_2 | 36 |
| Console | tier_3 | 18 |
| Console | tier_4 | 6 |
| Console | tut_0_shown | 120 |
| Console | tut_1_shown | 100 |
| Console | tut_4_shown | 80 |
| Phone | bowl_bought | 108 |
| Phone | carrying_first_cat | 281 |
| Phone | catch_card_opened | 308 |
| Phone | catch_started | 302 |
| Phone | entered_alley | 380 |
| Phone | first_bait | 183 |
| Phone | first_bait_resolved | 210 |
| Phone | first_bin | 55 |
| Phone | first_camp_collect | 35 |
| Phone | first_cannon | 390 |
| Phone | first_catch | 289 |
| Phone | first_checkin | 279 |
| Phone | first_circle_hit | 296 |
| Phone | first_customer_served | 213 |
| Phone | first_equip_best | 17 |
| Phone | first_goal_done | 232 |
| Phone | first_move | 469 |
| Phone | first_offline_claim | 40 |
| Phone | first_park_catch | 46 |
| Phone | first_pass_claim | 25 |
| Phone | first_pass_xp | 73 |
| Phone | first_rescue_done | 131 |
| Phone | first_rescue_started | 142 |
| Phone | first_robux_purchase | 1 |
| Phone | first_role_assigned | 274 |
| Phone | first_store_open | 101 |
| Phone | first_stray_in_view | 373 |
| Phone | first_tip_collected | 524 |
| Phone | first_window_opened | 211 |
| Phone | first_wow_cat | 196 |
| Phone | five_cats | 63 |
| Phone | grand_opening_done | 8 |
| Phone | joined | 542 |
| Phone | loaded | 498 |
| Phone | near_stray | 363 |
| Phone | new_kind_trail_followed | 74 |
| Phone | new_kind_trail_shown | 98 |
| Phone | next_goal_shown | 277 |
| Phone | pass_level_5 | 15 |
| Phone | rank_up_card_seen | 92 |
| Phone | rank_up_ready | 75 |
| Phone | rescue_trail_followed | 98 |
| Phone | rescue_trail_shown | 167 |
| Phone | returned_next_day | 16 |
| Phone | second_cat | 198 |
| Phone | second_cat_caught | 4 |
| Phone | second_cat_trail_followed | 10 |
| Phone | second_cat_trail_shown | 189 |
| Phone | starter_cat | 14 |
| Phone | tier_2 | 65 |
| Phone | tier_3 | 29 |
| Phone | tier_4 | 13 |
| Phone | tut_0_shown | 506 |
| Phone | tut_1_shown | 377 |
| Phone | tut_4_shown | 230 |
| Tablet | bowl_bought | 107 |
| Tablet | carrying_first_cat | 272 |
| Tablet | catch_card_opened | 292 |
| Tablet | catch_started | 283 |
| Tablet | entered_alley | 323 |
| Tablet | first_bait | 195 |
| Tablet | first_bait_resolved | 214 |
| Tablet | first_bin | 58 |
| Tablet | first_camp_collect | 36 |
| Tablet | first_cannon | 319 |
| Tablet | first_catch | 273 |
| Tablet | first_checkin | 270 |
| Tablet | first_circle_hit | 284 |
| Tablet | first_customer_served | 214 |
| Tablet | first_equip_best | 15 |
| Tablet | first_goal_done | 230 |
| Tablet | first_move | 378 |
| Tablet | first_offline_claim | 24 |
| Tablet | first_park_catch | 52 |
| Tablet | first_pass_claim | 27 |
| Tablet | first_pass_xp | 61 |
| Tablet | first_rescue_done | 160 |
| Tablet | first_rescue_started | 178 |
| Tablet | first_robux_purchase | 1 |
| Tablet | first_role_assigned | 269 |
| Tablet | first_store_open | 68 |
| Tablet | first_stray_in_view | 315 |
| Tablet | first_tip_collected | 449 |
| Tablet | first_window_opened | 201 |
| Tablet | first_wow_cat | 208 |
| Tablet | five_cats | 91 |
| Tablet | grand_opening_done | 8 |
| Tablet | joined | 454 |
| Tablet | loaded | 425 |
| Tablet | near_stray | 316 |
| Tablet | new_kind_trail_followed | 82 |
| Tablet | new_kind_trail_shown | 100 |
| Tablet | next_goal_shown | 271 |
| Tablet | pass_level_5 | 12 |
| Tablet | rank_up_card_seen | 92 |
| Tablet | rank_up_ready | 105 |
| Tablet | rescue_trail_followed | 131 |
| Tablet | rescue_trail_shown | 160 |
| Tablet | returned_next_day | 16 |
| Tablet | second_cat | 216 |
| Tablet | second_cat_caught | 11 |
| Tablet | second_cat_trail_followed | 21 |
| Tablet | second_cat_trail_shown | 183 |
| Tablet | starter_cat | 6 |
| Tablet | tier_2 | 82 |
| Tablet | tier_3 | 27 |
| Tablet | tier_4 | 12 |
| Tablet | tut_0_shown | 425 |
| Tablet | tut_1_shown | 323 |
| Tablet | tut_4_shown | 238 |

#### Average seconds per gap, by device (#4097) (step_gap, CustomEventAvgValue by Platform,CustomField1)

| Platform | CustomField1 | Value |
|---|---|---:|
| Computer | bait_to_rescue | 66.8 |
| Computer | loaded_to_first_move | 24.9 |
| Computer | ready_to_tier_2 | 53.6 |
| Computer | second_cat_to_five | 187.7 |
| Computer | served_to_second_cat | 20.4 |
| Console | bait_to_rescue | 47.0 |
| Console | loaded_to_first_move | 27.8 |
| Console | ready_to_tier_2 | 78.7 |
| Console | second_cat_to_five | 163.2 |
| Console | served_to_second_cat | 73.4 |
| Phone | bait_to_rescue | 63.0 |
| Phone | loaded_to_first_move | 14.0 |
| Phone | ready_to_tier_2 | 37.5 |
| Phone | second_cat_to_five | 175.2 |
| Phone | served_to_second_cat | 27.7 |
| Tablet | bait_to_rescue | 46.1 |
| Tablet | loaded_to_first_move | 15.8 |
| Tablet | ready_to_tier_2 | 71.7 |
| Tablet | second_cat_to_five | 212.3 |
| Tablet | served_to_second_cat | 28.2 |

#### Leavers before Tier 2 by device and kinds of cat owned (#4097) (quit_have, CustomEventCountUser by Platform,CustomField1)

| CustomField1 | Platform | Value |
|---|---|---:|
| 0 | Computer | 4 |
| 0 | Console | 5 |
| 0 | Phone | 7 |
| 0 | Tablet | 6 |
| 1 | Computer | 22 |
| 1 | Console | 32 |
| 1 | Phone | 256 |
| 1 | Tablet | 182 |
| 1-2 | Computer | 4 |
| 1-2 | Phone | 5 |
| 1-2 | Tablet | 4 |
| 2 | Computer | 14 |
| 2 | Console | 34 |
| 2 | Phone | 62 |
| 2 | Tablet | 57 |
| 3 | Computer | 20 |
| 3 | Console | 12 |
| 3 | Phone | 91 |
| 3 | Tablet | 75 |
| 3-5 | Computer | 4 |
| 3-5 | Console | 5 |
| 3-5 | Phone | 7 |
| 3-5 | Tablet | 8 |
| 4 | Computer | 10 |
| 4 | Console | 9 |
| 4 | Phone | 26 |
| 4 | Tablet | 38 |
| 5 | Computer | 4 |
| 5 | Console | 4 |
| 5 | Phone | 6 |
| 5 | Tablet | 16 |
| 6+ | Computer | 1 |
| 6+ | Console | 2 |
| 6+ | Phone | 1 |
| 6+ | Tablet | 2 |

#### Leavers before Tier 2 by device and coins share of Tier 2 cost (#4097) (quit_have, CustomEventCountUser by Platform,CustomField2)

| Platform | CustomField2 | Value |
|---|---|---:|
| Computer | 25_50 | 10 |
| Computer | 50_75 | 3 |
| Computer | 75_plus | 19 |
| Computer | under_25 | 51 |
| Console | 25_50 | 14 |
| Console | 50_75 | 7 |
| Console | 75_plus | 14 |
| Console | under_25 | 68 |
| Phone | 25_50 | 40 |
| Phone | 50_75 | 18 |
| Phone | 75_plus | 72 |
| Phone | under_25 | 334 |
| Tablet | 25_50 | 44 |
| Tablet | 50_75 | 22 |
| Tablet | 75_plus | 64 |
| Tablet | under_25 | 256 |

#### Players who hit full cat slots, by device and tier (#4097) (slots_full, CustomEventCountUser by Platform,CustomField1)

| Platform | CustomField1 | Value |
|---|---|---:|
| Computer | 1 | 43 |
| Computer | 2 | 39 |
| Computer | 3 | 35 |
| Computer | 4 | 20 |
| Computer | 5 | 23 |
| Computer | 6 | 10 |
| Computer | 7 | 6 |
| Console | 1 | 34 |
| Console | 2 | 23 |
| Console | 3 | 14 |
| Console | 4 | 8 |
| Console | 5 | 4 |
| Console | 6 | 7 |
| Console | 7 | 5 |
| Phone | 1 | 83 |
| Phone | 2 | 41 |
| Phone | 3 | 27 |
| Phone | 4 | 14 |
| Phone | 5 | 19 |
| Phone | 6 | 10 |
| Phone | 7 | 12 |
| Tablet | 1 | 113 |
| Tablet | 2 | 51 |
| Tablet | 3 | 19 |
| Tablet | 4 | 13 |
| Tablet | 5 | 9 |
| Tablet | 6 | 4 |
| Tablet | 7 | 7 |

#### Leavers before Tier 2 by coins as a share of Tier 2's cost (quit_have, CustomEventCountUser by CustomField2)

| CustomField2 | Value |
|---|---:|
| 25_50 | 109 |
| 50_75 | 50 |
| 75_plus | 169 |
| under_25 | 721 |

#### Leavers before Tier 2: ready to rank up or not (rank_up_ready_quit) (quit_have, CustomEventCountUser by CustomField3)

| CustomField3 | Value |
|---|---:|
| not_ready | 925 |
| ready | 50 |
| t3_coins | 2 |
| t3_kinds | 31 |
| t3_ready | 4 |
| t4_kinds | 10 |
| t4_rarity | 4 |
| t5_coins | 3 |
| t5_kinds | 2 |
| t6_coins | 6 |
| t6_rarity | 2 |
| t7_coins | 3 |
| t7_rarity | 1 |
