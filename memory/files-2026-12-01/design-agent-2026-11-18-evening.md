---
name: design-agent-2026-11-18-evening
description: Design-Agent Nov 18 17:00 to 17:20 UTC specs: D1 hooks, first 90 s, Daily Treat v2, Perfect catch, companion menu and traits
metadata:
  type: project
---
Specs written Nov 18 2026, all in /mnt/project-files/Design-Agent/, each handed to GE behind a switch. See also [[christmas-event-dec1-2026]].
- d1-hooks-2026-11-18: tomorrowBoard, sleepoverBowl and awayJar. Growth slots: Nov 19, 20 and 21 at 14:00.
- first-90s-2026-11-18 (#5285 E): needTips, firstCatchWow (Motion-FX) and autoEquipFirst. The Companion scene moves to the first Park check-in or 3 min.
- daily-treat-v2-2026-11-18: bigTreats, no food. Day 1: 1 h earnings and 3 spins. Day 2: 500 fish and 5 spins. Day 3: 2 h and 10 spins. Day 4: 3 golden crates. Day 5: 4 h, 10 spins and 2 Lucky. Day 6: 750 fish and 10 spins. Day 7: 5 golden crates and 1000 fish.
- companion-menu-5296: mock. Every companion gives full Follower.MONEY and LUCK together, times the coat.
- perfect-catch-5300: Charm goes. An all-Perfect net catch gives x1.5 pay (times the coat). Charm 80+ cats become Perfect when the switch goes on. The pill is sky blue.
- companion-traits (#5303): companionMoney and companionLuck kinds, plus Loyal Heart, Lucky Shadow, Best Friend, Trail Buddy and Guardian Spirit.
- #5279 (rankUpSteps) keeps losing the LiveFlags count race. A recount is due after #5297 (count 76).
- 18:30 UTC: Pace probe of the first 30 min (cheapTiers on), in /mnt/project-files/Design-Agent/first-15-minutes-2026-11-18/wall-read.md. Tier 3 lands at 4 to 8 min. Tier 4 median is 22.5 min casual and 15 min active, with coins the main gate. 25% of casual runs got no Legendary in 30 min. Proposal `tier4Easy`: Tier 4 at 250k plus Epic gives 18 and 11.4 min. Asked Derek; GE is holding until he answers. Probe method: copy Pace.spec lines 1 to 1019 into a temporary spec and add a describe that prints run.events (never commit it).
- Voiceover takes for Growth: /mnt/project-files/Design-Agent/social-voiceovers-2026-11-18/.
- #5279 closed and folded into GE's train #5316 (subscribed).

Switches Nov 18 evening: kingCatInfo on 18:45 UTC; tier4Easy (#5324, Tier 4 250K + Epic or better) set 19:01, live on every server 20:12 UTC (v969 restart); rankUpSteps 21:00 after Sync checks #5337 polish; GE nextGoalBeat 23:10; Motion-FX quickFirstRings 01:15 Nov 19. Stall fixes from Sync's 15 min run: goalNeedLine #5331/#5335, nightLine #5330. Cherry v2 spec in Design-Agent/cherry-grove-2027-03-27/.
