# onboarding_v9: step list (Growth-Agent, Nov 17 15:20 UTC)

Derek 15:18 UTC Nov 17: "make onboarding v9 funnel with even more in depth especially for first 5 minutes tutorial steps and tier1/2 that way we can really track down what the issues are".

Rules (same as v8): a later step proves the earlier ones; `event` steps log at the moment; one funnel per order. v9 replaces v8 on its publish, so the baseline restarts there (tell Growth the minute). Steps marked NEW need a new moment or field; the rest exist as ledger steps or events today.

## Join and intro (0 to about 30 s)
1. joined
2. loaded (save ready, client_boot)
3. world_ready (client_load fires) NEW as a step
4. intro_started NEW (first intro shot, first_scene)
5. intro_done (finished or skipped; intro_cutscene) NEW as a step
6. first_move

## Bowl cat (about 30 to 60 s)
7. bowl_hint_seen NEW (the tutorial strip or ring on the bowl shown)
8. bowl_opened
9. first_bowl (food in)
10. bowl_cat_here
11. tame_card_shown NEW (the Tame card on screen)
12. bowl_cat_tamed NEW split: tamed only. Let go becomes its own custom event, not a funnel step, so it shows as a drop
13. starter_cats_2 NEW (2 cats owned: starter cat plus bowl cat; proves the starter cat was given)

## To the Alleyway (about 1 to 2 min)
14. cannon_hint_seen NEW (ring or strip pointing to the cannon)
15. in_cannon (Cannon window open)
16. alley_picked (launch)
17. alley_arrived

## First hand catch (about 2 to 3 min)
18. stray_marked NEW (the waiting stray's marker shown)
19. near_stray
20. catch_prompt_shown NEW as a step (catch_prompt_shown_first)
21. catch_started
22. first_catch
23. carry_started NEW (cat carried, "Carry it to camp" strip)
24. first_checkin

## Rank Up (about 3 to 4 min)
25. rank_up_ready NEW as a step (RankUpReady turns 1; rank_up_ready_first)
26. rank_up_cue_seen NEW (the dim and arrow to the Rank menu shown, PR #5108)
27. rank_up_ready_shown (the Rank Up window open)
28. rank_up_pressed
29. tier_2
30. rank_up_cut_done NEW (the unlock cutscene finished or skipped)

## Park (second priority, after Tier 2)
31. park_arrived
32. park_ring_seen NEW (parkRingEarly ring shown)
33. park_near_stray NEW
34. park_catch_started NEW
35. park_catch
36. park_checkin NEW
37. tier_3_ready NEW
38. tier_3
Then per area as v8: <area>_arrived, <area>_catch, tier_n.

## Side events to log next to the funnel (not steps)
- bowl_let_go (device), so the "1 cat short" case is counted.
- first_catch_miss (device, tries), so misses before the win show.
- rank_up_window_closed (how: X, tap away; seconds open), the rank_up_window event already does part of this.
- stall_<step> with seconds (step_stall exists), for every step above at 30, 60 and 120 s.

## Reads
Growth reads v9 by device every noon UTC, step completion and median seconds per step (step_time), and flags any step under 90% completion.

## As built (GE PR #5123, 56 steps)
First 33: joined, loaded, world_ready, intro_started, intro_done, first_move, bowl_hint_seen, bowl_opened, first_bowl, bowl_cat_here, tame_ask_shown, bowl_cat_tamed, starter_cats_2, in_cannon, alley_picked, alley_arrived, stray_marked, near_stray, catch_prompt_shown, catch_started, first_catch, first_checkin, rank_up_ready, rank_up_cue_seen, rank_up_ready_shown, rank_up_pressed, tier_2, park_arrived, park_ring_seen, park_catch_started, park_catch, tier_3_ready, tier_3; then per area as v8. Dropped (no clean moment): cannon_hint_seen, carry_started, rank_up_cut_done, park_near_stray, park_checkin. Let go on the first bowl cat is now refused by the server (#5115), so no bowl_let_go event. v8 baseline ends at the v9 live minute.
