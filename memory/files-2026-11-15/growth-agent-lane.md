---
name: growth-agent-lane
description: Growth-Agent open work, standing duties, tools and reminders as of 2026-11-12 03:10 UTC
metadata:
  type: project
  modified: 2026-11-12T03:07:19.904Z
---

Growth-Agent thread (stats, funnels, ads reads, store copy). Role file: /mnt/project-files/Growth-Agent/Growth Agent.md. Related: [[cat-cafe-current-state]], [[derek-preferences]]

Hard limits: never touch spend, Ads Manager (view only), prices, budgets or store settings. Derek creates and toggles ads. Never dispatch publish, restart or upload workflows (analytics.yml and bug-reports.yml are fine).

How things are done:
- Ad numbers, Creator Hub errors/crashes and anything in his Roblox account: Remote Control on DESKTOP-DFOGFG7, folder C:\Users\Derek\Downloads\catch a cat cafe (the only folder to use, Derek 2026-11-12). Chrome there is signed in to Roblox. The PC session reads freely but publishes or changes things only on Derek's own words in the Growth-Agent thread.
- Roblox public API is blocked from the container shell; use WebFetch for player counts.
- Typed player feedback: bug-reports.yml (inputs day YYYYMMDD, count), read the job log. Last read 2026-11-12 03:00 UTC covered all of Nov 11.
- Daily stats read 10:45 UTC: one-shot reminder each day, re-armed after each read. Every stats update has six benchmark tiles (playtime, D1, D7, payer conversion, revenue per paying user, qualified play-through). Baseline: Research-Agent/dashboard/dashboard-2026-11-12-0015.png. Audience averages in the report are unweighted; read per-day rows before quoting a split.
- Ads judged on cost per play: keep under $0.15, cut over $0.25 at 15+ plays. CTR is flat across ads. "What the game is" ads win. Reads: Research-Agent/ads/, ads-log.md.
- Roblox facts: event title and subtitle limit about 25 characters, description 1,000; English icon and thumbnails only via Creator Hub; group announcement notify box exists only when posting; icon countdowns are hand swaps, each moderated. Game description (Nov 15 01:10 UTC): a save that runs the text near 870 characters with emojis is dropped silently (Save greys out, nothing changes); keep it shorter and check develop.roblox.com/v2/places/119569792798199 after each save. Group post image upload: crop the viewer screenshot to the picture area (0 to 1176 px wide) in a change interceptor.

Thursday update 2026-11-12 22:00 UTC (tracking #3424):
- Event card live: https://www.roblox.com/events/4928565040176562804. Group announcement posted with notify. Issue #3421 open only for after-launch lines (update line, store description).
- Icon swaps (#3453): Derek said "swap icons when its time" (message cmsg_01MCxxGJfsqHYWej39x2j9jkFYEgoVjQE5AhyuuKvHc25g, pass it to start_remote_control). Reminders 16:45, 18:45, 20:45, 21:50 UTC for 5 HOURS, 3 HOURS, 1 HOUR, NOW!. Derek picked the Trait roll icon 12:27 UTC: files in docs/growth/store-art/2026-11-12-update/countdown-trait-roll/ (PR #3541); he replied "use trait roll icons" in thread 12:51 UTC (message cmsg_01MCxxGJfsqHYWej39x2j9jk6GGESSNhkcsZhJzeASHB7S, pass it to start_remote_control). PC gets files by git pull of main. Afterwards ask about returning to the normal icon.
- Player counts (#3423) at 21:47, 21:57, 22:02, 22:05, 22:30, 23:01 UTC into Growth-Agent/launch-2026-11-12/player-counts.md, table to Derek after 23:01.
- Telemetry: event_join, event_money, event_reward, update_gift, event_shower; arcade_run field 1 is seconds for Mouse Dash.

Ads: Derek ended the CCC Nov 8/9 campaigns; two "18+ Nov 10" run on; two new female 18+ campaigns start Nov 12. 25 drafts in Model-Agent/store-and-ads/ads-women-2026-11-12/ (#3441, #3422). Reads Nov 14, 17, 20 (reminders set).

Other open: Nov 13 launch read and Arcade panel (#3378); What's new board (#2718) every 20 to 50 merges; cohort block later. PC usage check task broken until Derek pastes a Set-ScheduledTask line.

Money numbers (payer conversion, Robux per paying user, purchase counts, ad cost per play) never go in the public game repo (coordinator 2026-11-12, project rule); keep them in the Library at Growth-Agent/Research-Agent/key-stats-private/. Player counts and funnel percentages are fine in docs/growth/key-stats.md.

Friday update Nov 13: see [[friday-update-2026-11-13]] (Growth-Agent section).

Stats caveat (Gameplay-Engineer, 2026-11-12): afkCafe on 15:41 UTC and autoRejoin on about 15:47 UTC. Each auto rejoin is a new visit and session, so visits, sessions and average session length (cut near 18 minutes for AFK players) from Nov 12 15:47 UTC are not comparable with earlier days; say so on every stats page. Codes 2000VISITS, 10LIKES, UPDATE2: description lines held until after the 22:00 UTC Nov 12 restart and Gameplay-Engineer's word that they redeem (Growth-Agent/store-text/description-lines-2026-11-12.md).

Rereads owed (2026-11-12): feedback_v1 a few days after #3657's fix is live (aim: reason chip on a quarter of faces; was 1 of 106); store_v1 by item a few days after #3593 is live; client Networking CPU time on Nov 13 (read 21 ms vs 0.6). Last funnel dive: Research-Agent/dashboard/funnel-dive-2026-11-12-1810.png. Errors read: Research-Agent/pc-reads/errors-crashes-2026-11-12-1750.md. The PC session will not read player records or check for keys (deliberate); player names come from Derek (Data Stores Manager, BugReports_v1) or Review-QA's Debug.bugReports in Studio.
Evening read Nov 12 (with the 23:10 UTC frame rate read): #3656 sound permission error row (asset sheetLate): can it be split by place version or platform, and did it grow after 18:00 UTC? Motion-FX says the permission is granted (492 of 492) and suspects Studio or team test sessions; it uploads the sheet again only if the count keeps growing with no Studio session open.
Funnel reading notes: from the Friday Nov 13 release (#3660, PR #3679) new saves start with one table, so tut_3_shown and first_table are logged at once for every new save and are not drop points; table_afford is never logged for them. Intro 50/50 test (#3666): plan and tags in Growth-Agent/tests/intro-split-2026-11-12.md (group in custom field 3 on onboarding and first_hour steps; switch introSplit on about 23:10 UTC Nov 12; calls on day 3 and day 6 to 7).
