# Nov 17 12:00 UTC run sheet (Growth-Agent, written Nov 16 21:15 UTC)
Order matters: Nov 16 data fills in the Nov 17 afternoon, so run in this order and mark each "partial" if the day is missing.
## 1. Run first (analytics.yml dispatch, days=3, then days=7)
- onboarding_v8 steps by device: joined, loaded, first_move, first_cannon, alley_picked, near_stray, catch_started, first_catch, first_checkin, first_bait, first_bait_resolved, second_cat, tier_2.
- time_played buckets (moved, 1, 2, 5, 10 min) by device. first_wow_shown time (#4920). first_cat_owned vs first_catch time (K).
- Compare: Nov 14 and 15 (before) vs Nov 16 (after the tutorial and second-cat fixes), phone vs computer.
## 2. Creator Hub (browser, no analytics run needed)
- Home recommendations: impressions, plays, play rate, per-thumbnail rate; both benchmarks with percentiles.
- Play-through, first-play bounce (under 60 s, 61 to 180 s), play days, playtime, days with friends (post on #4913).
- Kids and Select: highly engaged players vs 250.
## 3. Ads (view only)
- Per-ad plays and cost per play, Nov 14 campaigns incl. WHEEE/Gotcha/Dash action ads (cannon question). Cut rule: 30+ plays and over $0.20 per play or under 7 min per play.
- Baseline for the 18+ female test: age and gender mix of Recommended For You arrivals, age-checked share shown. Log the test start time UTC when Derek says.
## 4. Funnels
- #4192 tier funnel on the post-#4320 ladder with quit_have, device split. #3951 day 1 return vs 3.55%.
## Reference numbers to beat (Nov 15 baseline, phone vs computer)
- Still in at 1 min 63 vs 73 percent; 2 min 45 vs 63; 5 min 22 vs 45. 31 percent of phone leavers never get past load or first move. Bait cat to Tier 2 loss 40 percent phone, 28 computer.
- Sync stopwatch: first move 43 to 49 s, first catch 65 s touch to 87 s PC. Target Tier 2 by about 75 s (live 115 s).
- Home: about 11,000 impressions a day, 0.37 percent play rate vs genre median 2.15 percent; play-through 0.06 percent; bounce 61 to 180 s 35.6 percent.
## Rules for the post
- Day-1 reads only for the fixes; judge them on the 7-day window from Nov 20. No claim a fix worked until its numbers are in.
- Answer first, plain words, one picture if a chart helps.
## Updates 22:53 UTC Nov 16
- Icon and 4 Home thumbnails uploaded before 22:53 UTC (log them as the "after" start for the thumbnail and icon read, each 7 days). Detail Page set in progress.
- 18+ female campaign already started: read the real start time from Ads Manager before the Nov 17 baseline, and note that Nov 17 Home numbers are partly after the start.
## Switch and publish times for the before/after (Gameplay-Engineer, 23:31 UTC Nov 16)
loadingScreen 11:20, noIntro 20:37, firstFlightQuick 21:48, padControls and deviceFixes 22:07, afkButton 22:22 (all Nov 16 UTC); instance streaming went live in the 23:01 publish (new servers only, so mixed servers for hours). Nov 16 is a mixed day: use Nov 17 full day as the first clean "after" and cut hourly if the events carry a timestamp. Tutorial flash fix #4975 and pop-up hold #4953 are not live: do not credit them yet.
## Pal Day (Design, PR #5007, 00:46 UTC Nov 17)
Built behind palDay, OFF. Logs pal_day_claimed (value 1, field 1 how the first pal linked, field 2 tier, device via Platform); analytics.sh has two new rows (by device, by link). Switch on only after a full restart AND after my days-with-friends baseline is on #4913. Read on day 1 and day 7: claims per day, share of pal sessions that claim, days with friends vs baseline.

## Added 03:25 UTC Nov 17
- Design baseline (their ask 02:43 UTC): step 14 to 15 (first_checkin to rank_up_ready_shown) churn by device for Nov 17 UTC, take at the 10:30 and after-12:00 reads with sample size. Reference 2-day read: phones 34%, PC 25%. Split before and after rankUpRightAway on the minute Design or Gameplay gives.
- Server memory chart: Creator Hub > Analytics > Performance > Server tab > Server memory usage (MB, avg, by System/Scripts/Audio/Render/Physics) and Explore "Server memory usage by age". Nov 16 read: System about 370 MB at age 0 to 715 at 12 h, Scripts flat 25 to 28. Nov 12 to 13 custom range not read yet.
- Sales read for #4436/#4438: Monetization overview lags about a day; take per-pass counts at 23:35 UTC Nov 17 (24 h) and Nov 18 (48 h).

## Server memory daily rows (Explore > Server memory usage, Days, MB; System / Scripts)
Nov 10 540/23, Nov 11 602/24, Nov 12 711/25, Nov 13 544/25, Nov 14 584/27, Nov 15 692/22, Nov 16 691/27.
leaveCleanup #5029 live in publish of main 7699d3d4f at 03:21:42 UTC Nov 17 (new servers only, no restart). Nov 17 = mixed day, Nov 18 = first mostly-on day. Add one row per day. tier3Path (#5049, off): count tier3_path per player, not per event.

## Switch to track (coordinator 04:04 UTC Nov 17)
parkTrailBack (#5047): not on yet. When it goes on, log the minute, then read park landing to first catch (issue #5034 baseline: 29% land and never catch, phones 37%) before and after, by device, with sample size.

## Switch and publish log
- 05:10 UTC Nov 17: #5051 (new player timed run, #5050) live in place v847: Bait Bowl counts first bait (no 10 m wait), carry strip and camp arrow lead until second cat, area title once per trip. Read carry and first_checkin times from 05:10 UTC as "after"; before = Nov 16 and earlier. #5027 areaOnly follows in a later publish, off, no player change.
- 03:21:42 UTC Nov 17: leaveCleanup #5029 live (new servers only).

## #5056 tier ladder (#4192), armed 05:49 UTC, Design sends go-live minute
Split before and after: Tier 3 to 4, Tier 5 to 6 and Tier 6 to 7 loss (Tier 6 to 7 is a 20x coin step now), t4_kinds and t6_coins shares. Leave the first hour after go-live out of "after" (live Tier 4 players with 10 to 12 kinds, and Tier 5 or 6 holders with enough coins, become ready at once). Send the rerun to Design before 12:30 UTC.

- 06:27 UTC Nov 17: #5056 tier ladder LIVE (publish head 066e54562, new servers only). "After" window for tier reads starts 07:27 UTC (skip first hour). Before = through 06:27.
- 06:00 UTC away-notify check: last scheduled run 03:57 UTC, 100 notes, 0 due, sent 0. Recheck after the next scheduled run; close #2768 only when sent above 0.
- 06:36 UTC Nov 17: #5057 live in place v850: after RANK UP, gold "Cannon" marker on the cannon the paws lead to. After period for the Tier 2 "rank up to Park arrival" step starts 06:36 UTC (before = earlier, includes #5051 at 05:10 as a mixed stretch 05:10 to 06:36).
- 09:30 UTC Nov 17: fxOneAdded ON in every server (flags run 44056110671), client only, live within about a minute. Park landing hitch 104.6 to 47.4 ms (Sync PC read). Mark client_fps and Park landing rows before and after 09:31.
- 12:05 UTC Nov 17 (planned): rankUpRightAway ON, after my 12:00 baseline read. Take step 14 to 15 churn by device at 12:00 and read before and after by the minute; fxOneAdded and #5056 and #5057 also overlap, so name them in the read.
- Pal Day (#4913) baseline: D1 and D7 friends vs alone, Nov 15 to 18; D7 partial; finish Nov 18 before the 20:00 UTC restart.
- 09:43 UTC Nov 17: #5058 late-game fish rewards live in v852 (Tier 8+ weekly quest prizes 2,000 coins, 600 s money, 40 golden fish, 600 pass XP; Snowy/Water Park/Castle Index fish doubled); new servers only. #4055 closed. Relevant to #4708 Fish Store by item (golden fish supply changes from here) and Tier 8+ economy reads.
