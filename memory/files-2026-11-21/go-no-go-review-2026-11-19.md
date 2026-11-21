---
name: go-no-go-review-2026-11-19
description: Growth's Nov 19 go or no-go verdict: not worth continuing as run, one clean two week test, decide Thu Dec 3 on set numbers
metadata:
  type: project
---
Derek asked on Nov 19 22:14 UTC whether the game is worth continuing. Growth's review (sent Nov 19 about 22:45 UTC) is in /mnt/project-files/Growth-Agent/go-no-go-2026-11-19/ (go-no-go-review.md, five PNGs, src/charts.py). Money numbers are private, Library only.

Derek picked plan A, the clean test, Nov 20 02:17 UTC, then 02:18 UTC: "first all issues and prs then plan a". Growth owns the plan: Growth-Agent/go-no-go-2026-11-19/plan-a-clean-test.md (locked list, freeze rules, log). Verdict: not worth continuing the way it is run; worth one clean two week test; decide Thu Dec 3.
- Stop the Plays ads (at most one small steady Engagement campaign), stop the change flood (about 800 PRs merged Nov 13 to 19), no new content.
- Ship only three fixes by Sun Nov 22, after the open issues and PRs clear: fix 1 orderSplit (#5498, PR #5508, Derek said yes Nov 19 21:59 UTC, GE switches it on after Sync's walk), fix 2 touch catch #5500 with #5496 (GE), fix 3 come back tomorrow #5505 (Design spec first); advent calendar #5502 from Dec 1.
- Freeze rules: no publish that changes play, no switch flips, no restarts (crash fix only with Derek's OK); logging switches (tier3TripLog, holdout) stay as they are; if the last change lands late the freeze starts next morning, runs 7 full days and the reads move with it.
- Clean frozen week Mon Nov 23 to Sun Nov 29. Read D1 and playtime Nov 30, D7 Dec 3.
- Keep going: D1 6% or more and 12 min or more per player (also 35% at 5 min, D7 1%). Stop: D1 under 4% and under 9 min. In between: one more round only if both moved halfway.

Numbers behind it (UTC days, Nov 15 to 18): D1 2.7% (typical sim 7.9%), D7 about 0.2% (0.7%), 9.8 min per player and 7.7 on Nov 18 (12.2), Home play rate 0.4% (2.1%), payers 0.33% (0.37%), Home impressions 10,962 to 637 in five days, 88% of new players from ads, ads about $424 (269 cash plus 155 credit) against 2,313 Robux earned (about $9 at $0.0038; payout needs 30,000 Robux). Nov 11 to 13 had 18 to 21 min and D1 up to 6.5%; it halved on Nov 14 when a cheaper all ages Plays campaign and about 150 PRs landed together.

**Why:** ten day numbers from the cheapest ad traffic on a game changing 100+ times a day cannot separate a bad game from a bad test.
**How to apply:** judge every new piece of work against the three fixes and the freeze. Creator Hub analytics can be read through the analytics-query-gateway API from a create.roblox.com tab (API dates are UTC, the UI labels one day earlier). Related: [[social-video-v3-process]]

Plan A state Nov 20 04:00 UTC (log: Growth-Agent/go-no-go-2026-11-19/plan-a-clean-test.md): on are orderSplit 03:10 (fix 1), missKeepsCommon 03:17 (fix 2), hoodTrail 03:25 (#5517), rankSpotStay 03:32 (#5516), logging rankCueLog 03:08 and rankTapLog 03:58. Fix 3's promise side is live (awayPromise 01:08, dailyGifts, tomorrowBoard). returnMoment (#5528, in Holdout.KEYS; return_card third field held/milestone/next/hook/none) went on 04:52 UTC, so all three fixes are live and nothing from the plan is left to land. Freeze dates hold (Nov 23 to 29). Growth logs any later play change with its on-minute.

Ads caveat (Derek Nov 20 11:08 UTC): he paused the ads he wanted and lets the rest run until the ad credit is used up. So the ad mix may shift mid freeze; split every plan A read by source and campaign.

Nov 20 11:40 UTC: Derek DROPPED the freeze ("drop the freeze", "we need to rework the entire start", Rank Up by coin amount only, no cat gates, quick easy rank up). Plan A's frozen week no longer holds; new start work goes behind off switches. GE's launch switch retirement (#5531 tiers 8 to 10, adminEvents, secretAreas, dailyDeal; #5532 fishStore, dragonKeep, fusion, stacked) lands now instead of Nov 30.

New start v2 (Nov 20, #5533): PRs #5541 freeStart (armed), #5542 streetCats, goalChip next. freeStart/streetCats/goalChip need a server restart before going on (new telemetry fields, no version bump); asked Derek 12:30 UTC; Derek OK'd 12:49 UTC ("restart ok"): restart via restart-servers.yml once #5541-#5546 publish, then flip freeStart, streetCats, goalChip, coinsOnly together and tell Growth. Design's rule: switch coinsOnly on in the same hour as freeStart and streetCats; if freeStart is not live by 03:00 UTC Sat Nov 21, switch coinsOnly on alone and tell Design. A held (holdout) save never joins freeStart.
New start stack (Nov 20 12:50 UTC): #5541 freeStart, #5542 streetCats, #5543 goalChip, #5544 cannonGlow (Town Square cannon only until Motion-FX lights camp cannons, then widen CannonGlow.direct), #5546 onboarding_v10 (freeStart saves read "free" in field 3). Each PR stacks on the one before. #5536 coinsOnly and #5538 Device Improvements sign published 12:43 UTC; coinsOnly still off.
