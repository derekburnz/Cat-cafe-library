---
name: design-agent-2026-11-22
description: Design-Agent Nov 22: minute five look (#5645), parkFirstEasy on 20:12:48 UTC, Derek says go with recommendations without asking
metadata:
  type: project
  modified: 2026-11-22T20:13:32.716Z
---
- Minute five look (#5645): no coin wall after Tier 3 (pace run on main: T3 5 min, T4 10, T5 17, T6 22). Players leave 20 to 30% at every step. The Park got worse after parkCatchNormal plus tier3Up (Park arrival to Tier 3 79% to 55%). File: /mnt/project-files/Design-Agent/minute-five-2026-11-22/minute-five-look.md (library copy, PR #67).
- parkFirstEasy was ON only 20:12:48 to 20:14:46 UTC Nov 22, then OFF again: Growth showed Park catch started to caught 89% on every device after parkCatchNormal, so the catch is not the leak. hoodWelcome (#5652, GE #5664) ON 17:32:39 UTC.
- Growth reads (Growth-Agent/reads-2026-11-22/design-5645-reads.md): tier3_left and rank_ready_left never log (they fire after the leave; GE asked to fix). About 2 in 3 Tier 3 players never open the cannon that session. Tablets press Rank Up 12 points less (75% and 72%); Sync asked for iPad screenshots of the RANK UP button.
- Derek Nov 22 20:11 UTC: "from now on continue with your recommended without asking."
- Live switch list: run flags.yml with action show (read only) and read the job log.
- tabletRankBig (#5669, PR #5670): on tablets the one tap RANK UP button draws 1.3x. Published 21:02:50 UTC, ON 21:04:12 UTC Nov 22 (new servers only). Sync's iPad and phone shots of the button are in Design-Agent/minute-five-2026-11-22/.
- priceRetry (#5681, PR #5682): Store Robux prices that failed to load are asked again (3, 8, 20 s, GetProductInfo fallback, re-ask on Store open). Cause found: uigate shows every shop price at iPad sizes, so the report ("cant see prices on ipad", v1101, area "street" = no named area) points to PassShop prices stuck on "...". Published 01:47:27, ON 01:50:26 UTC Nov 23. What's New rows PR #5683. Sync asked to check the Store on the iPad.
- Sync Nov 23 14:06 UTC: Store on PC Studio (main 9cb47bae, priceRetry on) shows every R$ price, no throttle lines; retry path not exercised. A real iPad in a new server is still unchecked.
- #5686 tablet drop-off (Nov 23): tablets keep 62% park_catch->tier_3 vs 83% phones; 31% of tablet sessions end at Tier 2. tabletScale (PR #5691, UI floor 0.9 on tall touch screens; 4:3 iPad was 0.8) ON 19:59:08 UTC, new joins only. GE fpsBucket ON 18:01:03 (client_fps field 3 "std:q0:30-45"); Motion-FX wowBannerFit ON 17:59:14. Next: Growth fps-by-device read decides GE build (tablet lite mode vs Tier 3 goal pointer).
- #5696 tabletView spec (Nov 24 01:35 UTC) for GE: touch screens under 16:9 get vertical FOV clamp(2*atan(tan51/aspect),70,80) (4:3 iPad 80, 16:10 ~75), so tablets see as much of the Park sideways as 16:9.
- tabletView (#5696) ON 02:04:39 UTC Nov 24 (GE); client_fps carries :v80 tag. Rift run starts at FOV 70 on tablets (cosmetic, left).
- Nov 24 03:00 UTC Growth: tabletRankBig likely small win (tablet Tier 2 press 81->86%, phone 88%); tablet Tier 3 press 79% vs phone 95% (47 players). Picnic Nov 23: cat1 38, cat2 7, cat3 1 even with picnicNet -> #5707 (Sync Studio run asked; suspect carry/check-in or no cue; fix switch picnicFlow).
- #5707 cause (GE Nov 24 03:12): parkCatchNormal made a missed picnic cat bolt off the blanket (next sits only after a catch); seat 3 is 0.7 studs inside the camp edge so check-in can miss. Fix PR #5708 picnicFlow (miss stays seated, check-in by own blanket, next-cat toast). Motion-FX asked for sign count 1/3.
- picnicFlow ON 03:40:48 UTC Nov 24 (GE, new servers). Growth to re-read picnic cat 1/2/3 counts next day.
- Nov 24 05:30 UTC: bug-reports.yml lists 0 entries in BugReports_v1 store-wide (even Nov 22, which listed reports on Nov 23). Filed #5711 (tools, qa). Until fixed, player feedback is not readable.
- Nov 24 13:55 UTC #5686 early read: tablet park_catch->tier_3 61% -> 65-67% (cells <20), fps fine (79% smooth). parkLite (#5703) and Model's Park lite builds stay off. Full read 00:30 UTC Nov 25. If tablets are still 15+ points behind phones on park_catch->tier_3, Design specs a Tier 3 coins pointer for GE.
- Nov 24 14:20 UTC: specced #5715 tier3Pointer (Tier 2 coins pointer: ready Picnic Basket, then nearest Park cat; caption on GoalCard). GE logic, Motion-FX ring and arrow, Design wires the GoalCard caption after GE's hook.
- Nov 24 14:56 UTC: #5718 (GoalCard coins caption for tier3Pointer) merged. GE turns tier3Pointer on after #5716 and #5717 publish and posts the minute on #5715.
- Nov 25 01:03 UTC: #5721 merged (tier3Pointer read state.coins; PlayerState sends money). Growth re-checks tier3_path counts in the Nov 25 read. Poster moderation check task trig_01Vpmrw27ZdEuQwScgMtyDBe fires Nov 25 15:10 UTC.
- Nov 25 15:15 UTC: Christmas poster Image 116343044670576 passed moderation (Growth: thumbnails 420x420 Completed; 768x432 always reads Pending for Images, ignore). No fallback needed.
- Nov 28 15:01 UTC: NOV 29 poster Image 133282096630236 approved (Growth). Sunday restart task step 0 passes.
