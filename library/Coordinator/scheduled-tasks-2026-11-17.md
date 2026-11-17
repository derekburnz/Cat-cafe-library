# Scheduled jobs to recreate in the remade project (written 2026-11-17 11:55 UTC)

The old project's scheduled reminders and triggers die with it. Every row: time (UTC), owner role, exact action, prompt text to reuse as the reminder (send_later or a scheduled task). Sources: setup/coordinator-handover-2026-11-17.md, the GE, Growth, Model, Design, Motion-FX and Review-QA mds in this library, and the Sync queue. Times already past when you read this are marked DONE-CHECK: confirm in GitHub, the flags workflow "show" and the game before skipping.

Common rules for every row: never restart or force-restart servers (only Derek starts a restart; publish is silent); library PRs auto-merge; tell Growth the live minute of every switch or fix; switch-ons are a UTC day apart, only 12:05 UTC slots, off by default until then; never wait for Derek (park and take another issue).

## Tuesday 2026-11-17
| Time (UTC) | Owner | Action | Prompt text to reuse |
|---|---|---|---|
| 12:00 | Growth | Early read: Nov 16 D1 (Roblox fills it late), step 14 to 15 churn by device, Tier 6 to 7 read (ladder #5056 live 06:27, after-window from 07:27). | "12:00 UTC read: Nov 16 D1 and D7, rank-up churn by device, Tier 6 to 7 coin-step loss. Send Design (#3951 build only if D1 under 6 percent, else close) and GE (rankUpRightAway go or hold)." |
| 12:05 | Gameplay-Engineer | `flags set rankUpRightAway true` (after Growth's 12:00 read). Tell Growth and Design the minute. | "12:05 UTC: turn rankUpRightAway on with the flags workflow, then message Growth and Design the exact minute." |
| 12:30 | Growth | Second D1 read for #3951 if the 12:00 read had no Nov 16 D1. | "12:30 UTC: re-run the D1 read for #3951 and tell Design." |
| 14:00 | Gameplay-Engineer | `flags set storeRework true`; tell Model and Growth; ask Sync for a Deal and Potions look (not testable in Studio, so ask for a data look only). Then Model retires the storeRework switch and closes #3572 after the Wed Harvest fold. | "14:00 UTC: storeRework on, message Model and Growth, ask Sync for a Store look." |
| 18:00 | Coordinator | Publish check: latest main publish green, new place version, #5066 (Water Park rides) in. Any FPS-driven cut must have merged by now. | "18:00 UTC check: publish run green, new place version, all armed PRs for tonight merged. Tell Derek one line." |
| 19:00 | Coordinator | Second publish check before the restart; never restart onto an old build. | "19:00 UTC check: confirm tonight's build is live (publish green, place version, switches on) before the 20:00 restart." |
| 19:55 | Growth | Confirm live, then the @everyone Roblox group post (copy: library/Growth-Agent/copy-2026-11-16/better-on-every-device-drop-in-copy.md). Derek's own account posts: wait for his OK in the PC Chrome session. | "19:55 UTC: confirm Better on Every Device is live, then post the @everyone group copy." |
| 20:00 | Derek, GE | Better on Every Device restart (Derek starts it). Admin events (Cat Storm then Bowl Frenzy) run right after the restart. CCU count before and after (games.roblox.com/v1/games?universeIds=10773193456, field playing). GE tells Growth which parts shipped. | "20:00 UTC: record CCU before, restart, admin events, CCU 30 to 60 s after; tell Growth which Better on Every Device parts shipped." |
| 20:05 | Growth | Description stage for the update (description edit after live). | "20:05 UTC: update the Roblox description for Better on Every Device." |
| 10:17 daily | analytics workflow | analytics.yml runs daily by itself at 10:17 UTC (Roblox fills a day about a day late). Dispatch by hand with `days` if it missed. | n/a (workflow) |
| (any, as data comes) | Growth | Ads read on Nov 17: cut ads over $0.20 per play or under 7 min per play once 30+ plays. Derek handles budgets. | "Nov 17 ads read: list ads over 0.20 per play or under 7 min per play with 30 or more plays." |

## Wednesday 2026-11-18
| Time (UTC) | Owner | Action | Prompt text to reuse |
|---|---|---|---|
| 12:05 | Gameplay-Engineer | `flags set cafeGrows true`; tell Growth, Design and Model; close #4543. Motion-FX's "Your cafe grew!" line rides it. | "12:05 UTC: cafeGrows on, tell Growth, Design, Model, close #4543." |
| 13:00 | Gameplay-Engineer | Harvest Hollow fold: stack #4382 to #4439 merged as one (save version 51, LiveFlags grows with harvestPieLow; plan on #4251 and memory harvest-hollow-merge-plan). Review-QA SAME_CODE the folded stack against #4439 at 2af256e4a and #4435 at 6deb671d1. Sync reruns Studio on the final head if GE asks. | "13:00 UTC: fold the Harvest stack, ask Review-QA for SAME_CODE, ask Sync for a Studio run on the final head." |
| 18:00 | Gameplay-Engineer, coordinator | Harvest must be live by 18:30 UTC; then the 19:49 player count, restart publish, switches, admin events. | "18:00 UTC: confirm Harvest is live by 18:30, record CCU at 19:49, restart plan from #4251." |
| 19:49 to 20:00 | Derek, GE | Harvest fold restart (Derek starts it). palDay (Pal Day, #4913) goes ON right after this restart, after Growth takes the friend vs alone D1 and D7 baseline. | "After the Wed restart: flags set palDay true and tell Growth." |
| Any time (read PASSED 2026-11-17 11:55 UTC) | Gameplay-Engineer | fxAfterLoad: Studio read already PASSED (see library/Coordinator/handover-results-2026-11-17.md; needs #5073, which is in main). Turn it on with `flags set fxAfterLoad true` at the next 12:05 UTC slot that is free, tell Growth the minute, close #5068. Also check bug #5074 (first bait cutscene, frozen camera). | "12:05 UTC: fxAfterLoad on, tell Growth, close #5068; look at #5074." |
| (old row, done) Mon-Wed | Motion-FX, Sync | fxAfterLoad: Sync runs the phone-layout on vs off read in the dev copy (result goes to Motion-FX); only after a good read does anyone turn fxAfterLoad on live, then tell Growth the minute and close #5068. | "fxAfterLoad read: ask Sync for the phone on vs off read (loading screen gone, first bait card, Cats, CafeWalk, first bait cutscene, Pal Day gift under the loading screen), fresh join after each flip." |

## Thursday 2026-11-19 to Monday 2026-11-23 (switch dates per Design-Agent/reads-2026-11-17/park-switches-read-plan.md)
| Time (UTC) | Owner | Action | Prompt text to reuse |
|---|---|---|---|
| Thu about 06:00 | Model-Agent | Arm #4763 (tables spread, branch claude/tables-spread, review SAME_CODE at c3d14e8eb). Not before. Merge main in if it moved (only Catalog.spec conflicted last time: keep main's costs and kinds, this PR's table counts) and ask Review-QA for SAME_CODE again. Tell Growth the live minute. | "Thu 06:00 UTC: arm #4763 if Review-QA SAME_CODE still holds, tell Growth the minute." |
| On as soon as review passes (Derek 2026-11-17: all first-5-minute and tutorial switches on ASAP, no stagger; GE fills in the live minute) | Gameplay-Engineer | `flags set parkRingEarly true`; tell Growth and Design. LIVE 15:05 UTC Nov 17 (done) | "parkRingEarly on, tell Growth and Design the minute." |
| On as soon as review passes (Derek 2026-11-17: all first-5-minute and tutorial switches on ASAP, no stagger; GE fills in the live minute) | Gameplay-Engineer | `flags set tier3Path true`; tell Growth and Design. LIVE 15:07 UTC Nov 17 (done) | "tier3Path on, tell Growth and Design the minute." |
| On as soon as review passes (Derek 2026-11-17: all first-5-minute and tutorial switches on ASAP, no stagger; GE fills in the live minute) | Gameplay-Engineer | `flags set tomorrowCard true` (#5079); tell Growth and Design. LIVE 15:07 UTC Nov 17 (done) | "tomorrowCard on, tell Growth and Design the minute." |
| On as soon as review passes (Derek 2026-11-17: all first-5-minute and tutorial switches on ASAP, no stagger; GE fills in the live minute) | Gameplay-Engineer | `flags set parkGateTrail true` and `parkTrailBack true` (trail needs both). LIVE parkGateTrail 15:06, parkTrailBack 15:06 UTC Nov 17 (done) | "parkGateTrail and parkTrailBack on, tell Growth the minute." |
| Fri Nov 20 | Growth | Second ads read (same rule as Nov 17). | "Nov 20 ads read." |

## Standing and recurring
| When | Owner | Action | Prompt text to reuse |
|---|---|---|---|
| Every 20 min | Coordinator | Idle push: list_threads and push any idle thread to an open issue or PR in any lane (self-rescheduling send_later "Push idle threads"; re-create after every handoff). | "Push idle threads: list_threads, message every idle thread with an open unclaimed issue or PR." |
| Daily | Sync-Agent | Library sync (shared folder to library main, newer file wins, secret scan, one commit), rebuild memory/project-memory.md word for word from the memory folder, copy memory/project-instructions.md from setup/project-instructions-current.txt and cmp. | "Daily sync: shared folder to library, memory rebuild, instructions cmp." |
| Continuous | Sync-Agent | PC Remote Control queue: Studio tests as data checks while the PC screen is black (do not wake it, Derek's rule). Route each result to the owner and Review-QA; arm any PR Review-QA passes. | see Sync Agent.md top section |
| After every update | Growth | From 10 minutes after an update ends, prompt players to tap Notify Me for the NEXT update until it starts. Icon countdown hourglasses are OFF (Derek 2026-11-15 21:49 UTC). | "10 min after the update: push Notify Me for the next update (banner, card line, in-game strip)." |
| After every restart | GE | Admin events right after every forced restart; restart banners announce them. | n/a |
| Nov 25 to Dec 6 | all | Harvest Hollow limited area (#4251) event window, event page https://www.roblox.com/events/2956295611862876771. | n/a |

## Open PC queue (Sync, may be mid-run)
1. fxAfterLoad on vs off phone read plus #5070 AFTER re-run (queued 11:40 UTC).
2. Recheck of Model-Agent's #5060 store fixes (Fish header, Winter Pack line, Cats header).
3. Harvest fold run on the final merged head if GE asks.
4. Picture jobs wait until Derek wakes the PC display: #5024 look, #5042 vents and grout, #5041 phone strip, #5052 and #5053 looks, Store Winter Pack clip, fxOneAdded bunting and glint look.
5. Parked for Derek: #5027 2-player areaOnly test (DONE 15:22 UTC Nov 17 by Sync in Studio: PASS), Stall Buy click, real rejoin test, a pass-owned account read for #5070.

## Switch-on dates (copied 15:53 UTC Nov 17 from Design-Agent/reads-2026-11-17/switch-timeline.md)
Live already (Derek's ASAP override): rankUpRightAway 12:22, storeRework and fxAfterLoad 14:01, parkRingEarly 15:05, parkGateTrail 15:06, parkTrailBack 15:06, tier3Path 15:07, tomorrowCard 15:07, cannonCue 15:43 UTC Nov 17 (takes effect on servers running #5109's build). Strip RANK UP button removed in #5108 (minute on publish). Read them together: 14:00 to 15:00 before, from 16:00 after.

| When (UTC) | Switch or change | Condition |
|---|---|---|
| Wed Nov 18 about 12:05 | cafeGrows (#4543) | after Model-Agent's wall fit at four sizes and Sync's look |
| Wed Nov 18 20:00 | Harvest fold, Better on Every Device restart | Derek starts the restart |
| Wed Nov 18 after the 20:00 restart | palDay (#4913) | after Growth's friend vs alone baseline |
| Thu Nov 19 about 06:00 | tables spread (#3867, PR #4763) | if it merges behind a switch |
| When review passes | stationCut (#5112) | after Review-QA passes #5116 and GE's trigger |
| When review passes | goalToAlley | after Review-QA passes |
| Wed Nov 25 20:00 | Harvest Hollow opens | event window to Dec 6 |
