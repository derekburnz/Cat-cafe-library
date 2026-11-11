# Catch a Cat Cafe: project memory (coordinator)

Standing rules live in Project instructions (NEVER STOP, TOP RULE, rules 1-29). Memory holds facts, state and Derek's preferences. Both are synced to derekburnz/Cat-cafe-library by Sync-Agent (rule 29).

## Derek's preferences (2026-11-11)
- Never make Derek say "continue". Threads never sit blocked. Questions reach Derek only through the coordinator, one short line each (what's needed, options, recommendation), readable on mobile.
- Close issues and PRs as soon as the work merges, so open lists show only real work.
- Post every important result in project chat; Derek doesn't read threads.
- Coordinator never starts new threads unless Derek says so.
- Overnight OKs (e.g. "ok for everything tonight, use OWNER_KEY") last only that night.
- Whenever Derek asks for stats: always give the 2-page stats recap compared against Research-Agent's baseline (route to Research-Agent).
- GitHub throttle after the 11-11 suspension: batch API calls, no polling loops, space out pushes.
- Never upload videos/store media without Derek; send him the finished file, he uploads.
- Video uploads: refreshing or closing the page mid-upload fails it but still uses 1 of the 3 monthly uploads. Remind Derek to keep the tab open until the bar finishes.
- Ad screenshots on PC stay unpushed (Derek: "leave ads"). Derek holds ad changes until day 2-3.
- Derek drives PC/remote testing himself since 11-11 13:50 UTC. Derek OK'd Claude in Chrome for reading Creator Hub info.

## Threads (11)
Gameplay-Engineer, VFX-Agent, Animation-Engineer, Sound-Agent, Design-Agent, Review-Agent, QA-Planner, Laptop-Tester, Research-Agent, Monetization-Agent, Sync-Agent. No UI thread live: UI issues go to Gameplay-Engineer (#3307 tablet UI given to VFX-Agent).
- Animation-Engineer woken by Derek 11-11 14:42 UTC to build Mystic Pool models + animation (Sage Sorrel wizard cat, colour pool).

## State 2026-11-11 ~14:45 UTC
- AUTO_PUBLISH=true, AUTO_RESTART unset; #3280 restart guard merged; publishes skip restart.
- Home video: Derek uploaded music v2 (Library Animation-Engineer/CatCafe_HomeVideo_WithMusic_v2_27s.mp4) 11-11, in Roblox review. That was the last upload until Dec 9.
- Merged 11-11: #3291 #3279 #3288 #3284 #3283 #3275 #3290 #3266 #3268 #3274 #3282 #3286. Armed: #3253 #3294 (cannon; client #3293, #3289 armed) #3302 (/event,/shout owner fix; Derek in full owner test mode) #3304.
- In review: #3305 intro camp (#3303), #3310 funnel 3/4 min (#3308).
- 11-10 night 39 CCU peak; error spike = AnalyticsService event limit (396), fixed by #3283 (ships next publish).
- Trait station = Mystic Pool (#3314, spec #3264 PASSED): odds 55/28/12/4/1, Legendary 2-effect / Mythic 3-effect combos, 5 free rolls (traitFreeRollsUsed).
- Design decisions 11-11: Mouse Dash Arcade 1 free run/day (#3296); walking speed closed (#3297); Lucky Charm bait/crate luck perk (#3298); spec #3300.
- Roblox Ads Support ticket open re All-ages targeting on age-restricted game; Derek replying by email with screenshots.
- Open Derek decisions: fish-trade 24h block after Golden Pond pass (rec yes); away sender PR #3092; Epic/rescue bar speed.
- Stats (Nov 10 funnels): first catch 80%, 5 min 47%, Tier 2 32%. Second cat main leak (#3022). Votes 11/3. Ads: Plays 1.8% CTR, Engagement 2.0%; best Secret Cat, Carry 2 Cats. New love/ok/no card not live until next publish.
