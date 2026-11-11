# First five minutes funnel plan (Derek, 2026-11-10)

Goal: find out exactly why new players leave between minute 2 and minute 5 (35% still playing at 5 min, 21 of 33 reach 2 min, 11 reach 5 min) before more improvement work. Related: #2912 (table and tip stretch), #2913 (first catch).

## What exists already (read from Telemetry.luau and Onboarding.luau)
- onboarding_v6: 50 ordered steps. Minute 0-2 covers loaded, tutorial cards, first_move, first_cannon, near_stray, catch_started, first_circle_hit, first_catch, carrying_first_cat, first_checkin, first_role_assigned, first_customer_served. Minute 2-5 covers second_cat, first_window_opened, first_table, first_tip_collected, bowl_bought, first_bait, first_rescue_started/done, first_bait_resolved.
- first_hour_v2: time gates 30 s, 60 s, 2, 5, 10, 20, 30, 45, 60 min (who is still playing).
- step_time (#2774): seconds of play when each onboarding step was reached.
- quit_state (#2774): on leaving before Tier 2, furthest step, where (cafe or area), carry/empty and bait/nobait. quit_point, new_player_left, left_in_phase (day/dusk/night), stuck_nudge, tip_shown, cat_caught_area, first_bait_wait, first_bait_arrived, net_swing, screen_short, feedback_ctx.

## What is missing (the four questions we can't answer yet)
1. Was the next step even possible? A player waiting for 150 coins for the table is bored, a player with the coins who doesn't see the table is confused. Today we only see when the step was reached, not when it became available.
2. How long did someone sit stuck before leaving, and what was on screen? No stall event. A leaver with 10 s on a step and a leaver with 90 s on it look the same.
3. Did they walk away, or fight the game? No idle time at leave, no screen/window open at leave, no "could afford the next step" at leave.
4. Was it the device? No frame rate, ping or memory read (tablet: 47% at 5 min, 5% at 10 min; 0 of 10 passed first rescue).
Also: did the leaver come back minutes later (a quick return is not a loss)?

## New events (all custom events: value plus at most three low-cardinality text fields, no player data)
P1 (build first):
- `step_ready`: value seconds of account play; fields: step (table_afford, bowl_afford, second_stray_up, first_goal_card), kind (coins, stray, unlock), device. Once per step per account, accounts below Tier 2 only. Readiness minus step_time = how long the player took after it was possible.
- `step_stall`: value seconds stalled; fields: awaited step (the next unreached onboarding step), bucket (30, 60, 120), hint (ring, arrow, text, none: what guidance was on screen). Once per bucket per step per session, accounts below Tier 2, first 10 minutes of account play.
- `quit_snapshot`: value session seconds; fields: idle (0-5, 5-15, 15-60, 60+ seconds since last move or input), screen (none, store, upgrades, index, settings, other), afford (yes, no, na: whether the next step's coins are in hand). Logged beside quit_state.
P2:
- `health_check`: once at about 150 s; value average frames per second; fields: ping bucket, memory bucket, device. Server reads a client report.
- `quick_return`: on join, value minutes since the last leave if under 60; fields: furthest step, where they left before, device.
- `quit_cafe`: value session seconds; fields: cats in cafe (0, 1, 2, 3+), tables (0, 1, 2+), customers waiting (0, 1+).
Names and fields are a proposal: VFX-Agent is implementing and may adjust to fit Telemetry.luau (add each name to the custom list, once-per-key guards, rate limits, owner test mode logs nothing).

## What the dashboard / query should show (Research-Agent)
One panel, "First five minutes", for accounts joined in the window:
1. Per step from first_catch to first_bait_resolved: players reached, % of the step before, median and p90 step_time, median ready-to-done seconds (step_time minus step_ready), stall counts at 30/60/120 s, leavers whose furthest step was this one.
2. Leavers in minutes 2 to 5: count by furthest step, split by idle bucket, screen, afford, carry/bait, device, day/dusk/night.
3. Minute chart: players still playing at each 30 s gate from first_hour_v2, next to leavers per minute from quit_snapshot value.
4. Quick returns: leavers who came back in 10 / 30 / 60 min, so we count only lost players.
Cuts: phone vs tablet vs computer; ad vs organic where the join source is logged.

## Reading rule (decide where to work)
A step is a problem when any of: it holds 25% or more of the 2-5 minute leavers; median ready-to-done is over 30 s; stall at 30 s is over 20% of those who reach it; or its leavers are mostly idle 60 s+ (boredom or confusion) versus idle 0-5 s (fighting the game, check device and FPS). Afford=no on most leavers means a waiting problem (income pace); afford=yes means a guidance problem (ring, arrow, text).
Sample: need about 150 leavers in the 2-5 minute window to read each cut; at 85 new players per two days that is a week, ads speed it up. Under 100, call it direction.

## Owners
Research-Agent: panel and queries. VFX-Agent: events (asked by coordinator). Gameplay-Engineer: fixes from #2912 and #2913 after the read. Me: plan, reading rule, issue.

## Update 2026-11-10 20:05: P1 built (PR #3099, issue #3098)
Final fields differ from the proposal above: step_ready steps are table_afford, bowl_afford, second_stray_up (kind coins or stray; first_goal_card dropped, next_goal_shown covers it). step_stall hint is the last stuck_nudge kind shown (pulse, help_shown, show_me, none), not ring/arrow/text. quit_snapshot afford covers the next table or bowl buy. Table is in docs/growth/analytics-plan.md 6.4a. Research-Agent has the panel spec. P2 next.
