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

## Threads (11)
Gameplay-Engineer, VFX-Agent, Animation-Engineer, Sound-Agent, Design-Agent, Review-Agent, QA-Planner, Laptop-Tester, Research-Agent, Monetization-Agent, Sync-Agent.

## State 2026-11-11 ~12:55 UTC
- Build 499 live. AUTO_PUBLISH=true (Derek set it); AUTO_RESTART must stay unset. Merge freeze until #3280 (restart guard) merges, then all threads re-arm.
- Passed and waiting on #3280: #3283 (analytics events), #3284 (decor unlocked), #3288 (tutorial line + dim/arrow off after food), #3282, #3286, #3021, #3269, #3273.
- #3272 dislike tracking: reuse the faces card on menu-open after 5+ minutes, once a day; no age data available.
- Open Derek decisions: fish-trade 24h block after Golden Pond pass (rec yes); Trait station #3196/#3264 build as written (rec yes); away sender PR #3092 merge; /event all servers; Epic/rescue bar speed.
- Derek to-dos: Home video upload (#3232); Golden Pond pass text; morning tests list.
- Stats: Nov 10 first catch 80%, 5 min 47%, Tier 2 32%. Second cat is the main leak (#3022). Votes 10 up / 3 down.
