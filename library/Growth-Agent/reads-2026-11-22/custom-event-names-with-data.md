# Which custom event names record (Creator Hub, Nov 22 20:30 UTC)

Checked all 254 names in Telemetry.luau's CustomEvent type, CustomEventCountUser per UTC day Nov 1 to 22.

**205 names have data, 49 have none.** So the game is well past 100 recorded names and new names from Nov 19 and 20 (free_start, hood_trail, auto_bait, daily_gift, first_catch_coins, holdout_group, next_goal_shown, tomorrow_board, rare_customer...) record fine. The 100 name cap does not explain the dark ones.

## No data at all (49)
admin_drop, admin_wheel, advent_board, advent_door, afk_rejoin, arcade_blocked, arcade_board_top, arcade_quit, autopress_flag, cafe_pass_bought, days_played, deal_bought, dragon_card, dragon_stage, drop_refused, event_money, fishstore_buy, gift_buy, grant_failed, harvest_buy, harvest_pie_reward, hood_welcome, index_hint_tap, lawn_drop, money_card, paid_item, pal_day_claimed, park_trail_back, picnic_cat_caught, picnic_ring_empty, purchase_source, quick_return, rank_ready_left, rank_up_spotlight_closed, return_card, save_reset, secret_caught, secret_hunt_found, secret_lost, session_feedback_ctx, snowglobe_catch, start_cannon, starter_suggest, store_guard_blocked, storm_strays, tackle_shield, ticket_buy, tier3_left, title_set

Expected dark (feature off, vaulted or not yet live): advent_*, admin_*, harvest_*, snowglobe_catch, secret_*, storm_strays, arcade extras, hood_welcome (on 17:32 UTC Nov 22, data lags), park_trail_back.
Worth a GE look (should fire on live): rank_ready_left, tier3_left, picnic_cat_caught, picnic_ring_empty (Picnic Party is live), start_cannon, rank_up_spotlight_closed, quick_return, days_played, return_card, session_feedback_ctx, and the purchase ones (paid_item, purchase_source, gift_buy, deal_bought, fishstore_buy, cafe_pass_bought, money_card, ticket_buy) unless nobody bought.

Funnels (onboarding_v10, first_five_v1, playtime_v1) are a separate metric (FunnelUserTotalCount) and are not touched by any custom event name limit.

## Fold map (GE #5672 eventFold and #5668 leaveLogFold, switch minutes pending)
After these go on, read hosts with a field filter so folded kinds don't inflate them:
- picnic_started: field 1 cat_<n> = picnic_cat_caught
- free_start: field 1 cannon_town / cannon_camp = start_cannon
- tier3_trip: field 1 welcome_shown / welcome_caught = hood_welcome; field 1 left_none / left_cannon_open / left_refused / left_picked = tier3_left (value seconds; fields device, day/night)
- daily_gift: field 1 days_<n> = days_played, return_<line> = return_card, quick_<away> = quick_return
- rank_up_spotlight_shown: field 2 closed = rank_up_spotlight_closed
- camp_extra: fields snowglobe,catch = snowglobe_catch; gift_stall,<item> = gift_buy
- session_end: tier field 1_funded / 1_short = rank_ready_left (plain 1 = other Tier 1 leavers)
Robux sales: read Creator Hub monetization pages, not robux_purchase.
Daily distinct names: 99 cap Nov 10 to 13, then 131 to 156 a day from Nov 14.
- leaveLogFold ON 21:03:41 UTC Nov 22 (publish 21:02:50, new servers only). eventFold ON 21:12:44 UTC Nov 22 (publish 21:11:36, new servers only). Always filter hosts by field 1 before summing: daily_gift mixes days, hours and minutes; tier3_trip mixes counts and seconds; free_start field 1 carries joined, first_catch, cannon_* and (after #5673) spawn_*.
