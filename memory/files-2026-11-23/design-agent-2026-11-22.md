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
