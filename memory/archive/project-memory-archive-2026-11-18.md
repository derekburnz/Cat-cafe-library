# Catch a Cat Cafe: project memory (Derek's project, remade 2026-11-17)

Word-for-word copy of the project memory files (rule 29), as of 2026-11-17 13:23 UTC. MEMORY.md first, then every other .md sorted. Files over the 4 KB recall limit are copied in full.

## MEMORY.md

# Catch a Cat Cafe (Roblox) project memory
Project remade 2026-11-17 (old project deleted). Seeded from START-HERE handoff; full old memory imported 2026-11-17 12:20 UTC by Sync-Agent from Cat-cafe-library `memory/project-memory.md` (121 topic files below, word for word). Project instructions word for word: library `memory/project-instructions.md`.

- Repos: derekburnz/Cat-Cafe (game, source of truth), derekburnz/Cat-cafe-library (library, memory, setup).
- Derek: impatient, answer first, plain words, no emojis, no dashes, no Oxford commas. No decision cards in project chat: ask in plain text with options and a recommended pick. Never name the friend collaborator in public repo. No secrets anywhere.
- Derek's rule: no new threads unless he says so in his own words. Plan: 7 role threads (Gameplay-Engineer, Design-Agent, Review-QA-Agent, Motion-FX-Agent, Model-Agent, Growth-Agent, Sync-Agent) on Opus 5.5, each reads `library/<Thread>/<Name>.md` then `library/Setup/3-working-rules.md`.
- Standing: always continue, never wait for Derek; 20 min idle check pushing idle threads; auto-merge OK after Review-QA passes; library PRs merge directly.
- Derek Nov 17 20:17 UTC (standing): full permission, go with our recommendations and make assumptions where needed. For all future updates and restarts, do NOT wait for Derek; the team runs them itself and keeps them on time. CCU before/after still recorded.
- Derek Nov 17 20:12 UTC: first Rank Up cannot be closed without ranking up; dim screen and point at Rank Up button (GE, behind switch).
- Today Nov 17 UTC: 12:05 rankUpRightAway on, 14:00 storeRework on, 19:55 group post, 20:00 Better on Every Device restart (Derek did not start it; team proceeding on v896), CCU before/after. Schedule table: `library/Coordinator/scheduled-tasks-2026-11-17.md`.
- Old thread ids (cmsg_016pRP8h..., cmsg_01MCxx...) in imported files are dead; use list_threads.

## Imported index from the old project (as of 2026-11-17 11:45 UTC)
- Derek's live Roblox game. Repos: derekburnz/Cat-Cafe (public, source of truth), derekburnz/Cat-cafe-library (private library + memory).
- Started 2026-11-15 from the new-project coordinator guide Derek uploaded. Project instructions = guide section 10. Full old memory lives in library memory/files-2026-11-15/ (Sync-Agent loads it).
- Derek: plain short replies, answer first, no emojis, no em/en dashes, no Oxford commas, no decision cards (ask as plain text). Knows networking/Linux, not Luau/Studio.
- Roles (7 threads): Gameplay-Engineer, Design-Agent, Review-QA-Agent, Motion-FX-Agent, Model-Agent, Growth-Agent, Sync-Agent. No other new threads without Derek saying so.
- Tonight 2026-11-15: 3 New Worlds restart 20:00 UTC, must be live by 18:30 UTC. Main publish broken since 11:35 UTC (CatService >200 locals); fix PR #4449. Fish Store 22:00 UTC, Secret Cats Mon 03:30 UTC.
## Loaded 2026-11-15 from library memory/files-2026-11-15 (index of the topic files above)
- ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jkYSa64Akbn7CXP4ei4gEgXn, after the 6th idle episode, "dont let it happen again"): every thread always works issues and PRs; stuck on anything = park in one line and take a different open unclaimed issue or PR in any lane; never wait for Derek. Rule is at the top of all 8 thread mds and library/Setup/3-working-rules.md (library main 926a21e). Coordinator runs a self-rescheduling 20-minute idle check (send_later "Push idle threads") and must re-create it after every handoff; first thing on any handoff: list_threads and push every idle thread.
- SLEEP MODE (Derek 2026-11-15 01:38 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jkKL4431no1fBzpJaX56D1Yz, standing: applies EVERY time he says he is going to sleep): all threads keep working through issues and PRs. Never stop for anything stuck on Derek or anything else: park it and take another issue. No waiting for his approval: he approves all of our recommendations for now; make assumptions when needed. Attach that message when a safety check wants his OK.
- TOP RULE, NEVER STOP (Derek 2026-11-14 11:42 UTC, "DONT STOP IF STUCK park it and continue on others"): no thread ever stops or idles while any issue or PR is open. Stuck, waiting on Studio or the PC, or waiting on Derek = park it with the coordinator and take the next open item in ANY lane. The coordinator pushes every idle thread on every wake.
- AUTO-MERGE STANDING OK (Derek 2026-11-14 17:50 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jkL6NVb6pvzm2TERqQ4dDnEM: "turn on auto merge for everything needed for the future"; restated 19:44 UTC msg cmsg_01MCxxGJfsqHYWej39x2j9jk1Agnrzd3ffaZUsgqZqR9ze "arm all of the ones needed from now on"): threads arm auto-merge on every needed PR once Review-QA passes it, without asking. Attach that message when a safety check wants his OK. Controller A/d-pad test: Derek does it after the Studio work is done.
- AUTO PUBLISH (Derek 2026-11-14 20:33 UTC): AUTO_PUBLISH Actions variable set to true. Silent publishes only, NEVER a forced restart or shutdown of running servers.
- QoL CHECKLIST (Derek 2026-11-14 19:08 UTC): Review-QA runs a 5-point QoL checklist (phone sizing/scroll, instant response, pop-up noise, next-step cues and grey states, clear wording) on every UI or gameplay review; saved in library Review QA Agent.md (library PR #23).
- UPDATE RELEASE PROCESS (Derek 2026-11-14 16:23 UTC, standing, every update): (1) @everyone post in the Roblox group for every update release. (2) Icon countdown hourglasses start 24 h before whichever update is next, and stay on for 1 h after it goes out. (3) From 10 min after an update ends, prompt players to tap Notify Me / get interested in the NEXT update, all the way until it starts (every event teases the next one: banner, poster, card line, in-game strip). (4) Confirm every update actually went live (publish green, new place version, PRs in, switches on). (5) Never delay a scheduled restart: have the build ready well in advance. (6) Banners before every restart say admin abuse events are coming, and admin abuse events run after every restart.
- RIFT RUN LIVE 2026-11-15 01:00 UTC restart (Rift Run + Mythic trait on 01:02, Cat Storm then Bowl Frenzy via remote admin events #4350). Notify Me prompts for 3 New Worlds live from 01:10 UTC. Reset my save back for all players (#4360). Open fixes: map tip bubble removal #4318, trait cutscene no black bars on phone #4366, all locked areas on every cannon #4367 (area card renders pending from Model-Agent).
- HALF PRICE (Derek 2026-11-15 02:00 UTC): everything 50% of base, live 02:39 UTC. Money passes 2x R$12, 3x R$29, 4x R$49; VIP R$12; outfit packs R$49; Starter Bundle R$49. Cherry Blossom Grove concept made by Model-Agent; Derek: timing decided later (08:56 UTC).
- SCHEDULE (as of 2026-11-14 17:41 UTC): Sun Nov 15 20:00 UTC 3 New Worlds (Snowy T8, Water Park T9, Castle T10, tier gated) plus Rift Run, separate event cards, both Sunday (Derek). Rift Run: yellow cat-outline bubbles removed (#4233). 10 Secret Cats (#4221) MOVED to Sun Nov 15 10:30 PM ET = Mon Nov 16 03:30 UTC (Derek 17:40 UTC: "move it anyways, I will delay it if we don't make it"); behind secretAreas switch, must not risk the 3 PM release. Wed Nov 18 20:00 UTC Better on Every Device (controller #4224/#4226, phone and iPad). Harvest Hollow limited area Wed Nov 25 to Sun Dec 6 (#4251); event page live https://www.roblox.com/events/2956295611862876771 (created 19:18 UTC Nov 14 on Derek's OK). Easier Tier 2 + new-kind first bait cat (#4199) live 17:19 UTC Nov 14; clean playtime "after" from 22:00 UTC restart. Shoe/backpack @everyone group post at 22:00 UTC Nov 14 by Growth with multi-colour picture (Derek OK 19:10 UTC). Outfit packs: featured big Store card; drop to R$49 if none sell by Nov 15 20:30 UTC (Derek OK).
- Pending Derek asks (Nov 14 afternoon): VIP +50% money and head tag (#4236, priority, tag fix pending); Today's Deal no potion packs (#4246, better item pictures asked); new areas solid + lower Snowy hills (#4240); codes 5000VISITS, 30LIKES, UPDATE3, UPDATE4, playtest code removed (#4243 armed; Growth edits description after live); What's New refresh (#4247); CI speed-up (Sync-Agent, #4241, merges after 22:00 UTC window); Starter Bundle Store card wording (#4234); full stats update with A/B, ads, monetization PNGs (Growth).
- LAPTOP MOVE (Derek 2026-11-14): PC fully synced to the library incl. final 53 QA pictures (library main fc8233f); PC can be off. Derek on laptop; Review-QA tests there in C:\Users\Derek\Documents\cat-cafe (main synced 16:53 UTC), laptop is the default device. Test only through the Studio MCP. Never say a test works until its result is in.
- NO DECISION CARDS IN PROJECT CHAT (Derek 2026-11-14 02:42 UTC): ask questions as plain text (question, options, recommended pick) and relay his typed answer.
- Ads (updated Nov 14 17:30 UTC): both campaigns all ages, all genders (New Players is 18+ only). "Female" campaign 10 credits/day with 12 cute ads; "All" campaign 21 CAD/day with 12 action ads. Read on Nov 17 (cut ads over $0.20/play or under 7 min/play with 30+ plays). 8 more new-update ads drafted (Growth-Agent/ads-2026-11-14/New-updates-8-ads.zip). Derek handles budgets. Today's Deal live 15:18 UTC Nov 14; starter pack card once after 10 to 15 min, X visible at once.
- ATTACHMENTS RULE (Derek 2026-11-14 00:33 UTC): every post that says "here is" a picture or video carries the file in attached_outputs (path under /mnt/project-files), verified first. No GitHub links needed.
- Models: all threads Opus 5.5 unless Derek says otherwise. Coordinator on claude-opus-5-5.
- #1 RULE (Derek 2026-11-12 00:24 UTC): the coordinator makes NO new thread unless Derek says in his own words to make one. All 7 role threads exist.
- #2 RULE, NEVER STOP (Derek 2026-11-12 09:04 UTC): (a) a thread that finishes a batch takes the next open issue at once in any lane; (b) items that need Derek's OK are parked with the coordinator as one line with a picture; (c) under his global OK, pending OKs on pictures, prices and design choices are settled at the recommended pick; only what truly needs him waits (on device tests, posts under his Roblox account, ad budgets, restarts); (d) the coordinator sends a pick-up to any idle thread while issues remain.
- RESTART RULE 2 (Derek 2026-11-14 13:17 UTC): every update restart warning announces the admin events coming right after; before any restart verify the update is live. Never restart onto an old build. See [[admin-events-2026-11-14]].
- RESTART RULE (Derek 2026-11-12): every forced restart is followed by an in-game event and players are told it is coming. Publishes do not force restarts (restart is hand-started).
- Player credits (keep names out of the public repo): BionicPhoenie (console controls feedback, #4224), Luciddreamer02 (spawn pop-ups one at a time plus area Mythic/Secret bubbles, #4227/#4228; Cherry Blossom Grove future area idea), mangilay (Theme Park area). See [idea-credits-players](idea-credits-players.md).
- Future area ideas: Theme Park (mangilay); Cherry Blossom Grove (Luciddreamer02, 2026-11-14): zen garden, waterfalls, cherry trees, oriental decor. Noted at Design-Agent/notes/next-area-ideas.md.
- [derek-preferences](derek-preferences.md): Derek's standing preferences and how to talk to him
- Talking to Derek: write as if he is impatient. Answer first, shortest plain wording. "Waiting on me" items: what he must do, options, recommended pick, with a picture. When he asks what waits on his OK, send a numbered list plus ONE png (Model-Agent/for-derek-2026-11-12/waiting-on-derek.py).
- Library repo PRs (derekburnz/Cat-cafe-library) always auto merge, do not ask. Asset moderation checks: Claude checks itself.
- Lane and state files: [cat-cafe-current-state](cat-cafe-current-state.md), [cat-cafe-setup-2026-11-11](cat-cafe-setup-2026-11-11.md), [design-agent-lane](design-agent-lane.md), [design-agent-asks-2026-11-12](design-agent-asks-2026-11-12.md), [growth-agent-lane](growth-agent-lane.md), [motion-fx-agent-lane](motion-fx-agent-lane.md).
- OWNER_KEY: threads may use the public game repo's OWNER_KEY secret through Actions only, never printed or copied.
- Project instructions: current word-for-word copy at setup/project-instructions-current.txt (TOP RULE added 2026-11-14; SLEEP MODE added 2026-11-15; ALWAYS CONTINUE added 2026-11-15 09:05 UTC).
- Mouse Dash (#3296) replaced Circle Streak (vaulted); daily prizes, leaderboard and Arcade Legend title must keep working.
- Stats: every stats update includes six benchmark tiles (average playtime, D1, D7, payer conversion, revenue per paying user, qualified play-through) with value, percentile, change and genre 50th/90th, plus the funnels. Baseline Growth-Agent/Research-Agent/dashboard/dashboard-2026-11-12-0015.png.
- The local code checker is dropped. Threads rely on GitHub checks. Do not raise it again.
- PUBLISHING FACT: main publishes itself after every passing merge when AUTO_PUBLISH is true (new servers only, no restart, about 20 minutes). Features sit behind switches. Tell Derek one line each time a fix goes live.
- PC sessions: Review-QA-Agent Remote Control on DESKTOP-DFOGFG7 (Downloads\catch a cat cafe); Growth-Agent PC session is Chrome only and changes his Roblox account only on his own OK. PC session cannot git push or open Google Drive in auto mode. Never drive a Studio window he might be playing in.
- Badges: only the 5 free badges a day, never pay. Cafe Party Guest badge removed (Derek 19:17 UTC Nov 14, #4285).
- Branch cleanup: run the repo's own branch-cleanup job (dry run first) when the list grows (Sync-Agent).
- CI: never cancel Sync-Agent's CI speed-up PR #4341 during mass cancels of queued checks.
- [derek-decisions-2026-11-12-afternoon](derek-decisions-2026-11-12-afternoon.md), [derek-decisions-2026-11-12-evening](derek-decisions-2026-11-12-evening.md), [derek-ok-2026-11-12-1903](derek-ok-2026-11-12-1903.md), [facts-2026-11-12-coordinator](facts-2026-11-12-coordinator.md), [facts-2026-11-12-evening](facts-2026-11-12-evening.md), [facts-2026-11-12-before-launch](facts-2026-11-12-before-launch.md), [launch-notes-2026-11-12-issues-and-answers](launch-notes-2026-11-12-issues-and-answers.md), [launch-notes-2026-11-12-icon-ads-friday](launch-notes-2026-11-12-icon-ads-friday.md), [rummage-bin-and-yard-sale-2026-11-12](rummage-bin-and-yard-sale-2026-11-12.md)
- More files: [ci-and-actions-traps](ci-and-actions-traps.md), [design-agent-overnight-2026-11-12](design-agent-overnight-2026-11-12.md), [gameplay-engineer-lane](gameplay-engineer-lane.md), [half-price-sale-2026-11-12](half-price-sale-2026-11-12.md), [model-agent-lane](model-agent-lane.md), [model-agent-open-work-2026-11-12](model-agent-open-work-2026-11-12.md), [review-qa-agent-notes](review-qa-agent-notes.md), [secret-cats-dark-shape-rule](secret-cats-dark-shape-rule.md), [store-and-afk-2026-11-12](store-and-afk-2026-11-12.md), [funnel-tracking-changes](funnel-tracking-changes.md)
- [funnel-changes-2026-11-13](funnel-changes-2026-11-13.md), [funnel-changes-2026-11-14](funnel-changes-2026-11-14.md), [funnel-changes-2026-11-15](funnel-changes-2026-11-15.md)
- [menu-theme-black](menu-theme-black.md): menus are old cocoa brown (#3965), no violet; use MenuFamily tokens
- [next-areas-plan-2026-11-13](next-areas-plan-2026-11-13.md): 3 new areas plan, 10 cats per area
- [model-agent-store-packs-2026-11-13](model-agent-store-packs-2026-11-13.md), [late-stations-and-fish-store-2026-11-13](late-stations-and-fish-store-2026-11-13.md), [new-areas-model-prs-2026-11-14](new-areas-model-prs-2026-11-14.md), [model-agent-2026-11-14-afternoon](model-agent-2026-11-14-afternoon.md), [model-agent-poster-queue](model-agent-poster-queue.md)
- [design-specs-2026-11-14](design-specs-2026-11-14.md), [design-agent-2026-11-14-afternoon](design-agent-2026-11-14-afternoon.md)
- [admin-events-2026-11-14](admin-events-2026-11-14.md): all 10 admin events OK'd; [admin-events-lane](admin-events-lane.md): how they are wired
- [area-scenery-2026-11-14](area-scenery-2026-11-14.md): moving scenery for the 3 new areas
- [model-agent-countdown-icons](model-agent-countdown-icons.md): hourglass countdown icon sets per update (standing process Nov 14), folder, steps, script
- [model-agent-2026-11-14-evening](model-agent-2026-11-14-evening.md): Model-Agent from 16:45 UTC Nov 14: solid new areas fix #4240 (export collide prefixes), lower Snowy ridges, #4204 notes
- [mailbox-2026-11-14](mailbox-2026-11-14.md): Mailbox design OK'd by Derek, Feedback into the Menu list (#4249)
- [auto-bowl-pass-2026-11-14](auto-bowl-pass-2026-11-14.md): Auto Bowl pass (#4266) R$19 pick, switches, client contract with GE
- [touch-and-loading-ab-2026-11-14](touch-and-loading-ab-2026-11-14.md): touch leave read #4307 and loading screen A/B #4314 plan
- [admin-flash-2026-11-14](admin-flash-2026-11-14.md): louder admin events (#4325/#4332), Derek's event UI rules (big intro, then one small strip, money only in money events), Money Storm 4x
- [model-agent-2026-11-15-night](model-agent-2026-11-15-night.md): new worlds stack merged, Tier 8 to 10 costs, goal card gate (GoalLines.nextTier), dim countdown icons
- [design-agent-2026-11-15-dropoff](design-agent-2026-11-15-dropoff.md): second cat and Tier 2 drop-off research Nov 15, fixes #4388 (rankFirst) and #4389/#4385 (checkInCalm), the Nov 16 read to run- [ticket-booth-models-2026-11-15](ticket-booth-models-2026-11-15.md): Ticket Booth (#4061) prize models and card pictures, PRs #4404 #4407 #4409, picture ids, what is left to wire
- [harvest-hollow-motion-fx](harvest-hollow-motion-fx.md): Motion-FX's Harvest Hollow effects and sound PRs (#4408, #4410, #4411, #4413), server names they read, what is left
- [design-agent-late-station-pictures](design-agent-late-station-pictures.md): late station picture ids for ShopIcons, booth and keep way in
- [cherry-blossom-grove-area](cherry-blossom-grove-area.md): future area #4386, concept folder, on-hold blockout PR #4423 (do not arm), what waits on Derek
- [analytics-custom-event-cap](analytics-custom-event-cap.md): no hard 100 custom event cap in practice (145 names logged); robux_purchase empty from pass race #4442 plus website buys (#4438)
- [motion-fx-open-prs-2026-11-15](motion-fx-open-prs-2026-11-15.md): Motion-FX PRs from the morning of Nov 15 (gates #4441, booth #4432, rumble #4445 needs device check, cherry rows #4446 on hold) and what each waits on
- [motion-fx-evening-2026-11-15](motion-fx-evening-2026-11-15.md): Motion-FX evening Nov 15: Fusion swirl and dome, Dragon Keep cutscene and set looks, Fire Trail, tutorial Tier 2 fix, steady admin strip; what shipped in publish 697 and follow-ups; Nov 16 night PRs and the swiftPaws10 switch rule (on only after a restart)
- [new-worlds-polish-2026-11-15](new-worlds-polish-2026-11-15.md): Nov 15 look pass on Snowy, Water Park, Castle; local-only Water Park paint commit to push after 18:30 UTC
- [ci-stuck-required-checks](ci-stuck-required-checks.md): green PR blocked with required checks "expected" (re-arm auto-merge), StyLua --respect-ignores
- [ci-queue-and-publish-2026-11-15](ci-queue-and-publish-2026-11-15.md): no merge-main pushes without a conflict, no cancels; check the publish run before saying a fix is live
- [dragon-keep-rework-2026-11-15](dragon-keep-rework-2026-11-15.md): Guard.id camelCase bug (#4565), every Keep card a real bonus (#4570), 3/3 and 5/5 sets (#4575), Derek card rules, Tier 9/10 +25% (#4573)
- [icons-and-ads-2026-11-15](icons-and-ads-2026-11-15.md): NO hourglass countdown icons for now (Derek 21:49 UTC Nov 15, overrides release process step 2); ad budget stays about 25/day total
- [secret-cats-restart-2026-11-16](secret-cats-restart-2026-11-16.md): 03:30 UTC Nov 16 restart onto v718, switches, storm then bowl, CCU; clean PRs cannot be armed after a freeze (merge directly or via Sync)
- [ticket-booth-toys-client](ticket-booth-toys-client.md): Ticket Booth toys REMOVED by Derek 10:42 UTC Nov 16 (revert #4768); never rebuild player toys; Harvest cat cues #4758 stay
- [harvest-hollow-merge-plan](harvest-hollow-merge-plan.md): Harvest stack #4382 to #4439 merges right before the Wed Nov 18 20:00 UTC restart (save 51, LiveFlags 35), fold plan on #4251
- [instance-streaming-plan](instance-streaming-plan.md): load only the areas a player is in (#4788, Derek OK Nov 16); audit now, switch-on only after the Wed Nov 18 update
- [tutorial-fixes-2026-11-16](tutorial-fixes-2026-11-16.md): Derek's Nov 16 tutorial asks #4807 to #4815, PRs #4811 #4812 #4817 #4818 #4819, calm_miss telemetry, tell Growth when live
- [home-thumbs-2026-11-16](home-thumbs-2026-11-16.md): Home thumbnail set A to E and cat and net icon (Derek OK Nov 16), folder, rules, rebuild; thread attachment cap of 24
- [banned-wooden-crate-icon](banned-wooden-crate-icon.md): NEVER the wooden crate with gold cat coin picture (Derek banned twice, Nov 16); use Classic Crate
- [home-thumbs-2026-11-17](home-thumbs-2026-11-17.md): Nov 16 evening redo of icon, thumbnails and ads with the real bacon avatar and trending look; Secrets in full colour allowed in store art (Derek 17:45 UTC); draft folder, rebuild, waits on his OK
- [bacon-3d-files](bacon-3d-files.md): real bacon avatar 3D files and default boy outfit in project files (Nov 16)
- [detail-page-2026-11-16](detail-page-2026-11-16.md): 5 Experience Detail Page drafts (how to play, 110+ cats, cannon, arcade, secrets; no fusion picture, Derek removed it), folder and rules; waits on Derek's OK
- [stylua-vendor-trap](stylua-vendor-trap.md): run StyLua from games/cat-cafe, never the repo root (it reformats the vendored ProfileStore)
- [park-landing-stall-models](park-landing-stall-models.md): #4857 Park landing stall model side: Park set counts, light-build switches, PR #5011, why cats are not a win
- [load-time-and-streaming-2026-11-17](load-time-and-streaming-2026-11-17.md): Effects start-up and Park streaming burst numbers, fxOneAdded (shared added queue, off until a Park read), admin events checked with streaming on
- [checkin-to-rankup-2026-11-17](checkin-to-rankup-2026-11-17.md): v8 first_checkin to Rank Up drop, cause, switch rankUpRightAway (GE), tell Growth the minute it goes on
- [area-only-and-funnel-switches-2026-11-17](area-only-and-funnel-switches-2026-11-17.md): areaOnly (#5027), rankUpRightAway (#5039/#5044), tier3Path (#5038), leaveCleanup (#5029): state and what each needs before switch-on
- [tables-spread-4763](tables-spread-4763.md): #4763 tables spread hold lifted; arm Thu Nov 19 about 06:00 UTC, then tell Growth the live minute
- [cafe-grows-4543](cafe-grows-4543.md): #4543 cafe grows on rank up, server PR #5063 behind cafeGrows (off), client line #5062, checks before switch-on
- [cafe-grows-model-side](cafe-grows-model-side.md): #4543 sized _WxD cafe models, placing rule, Layout point rules, wall_fit --sizes, what is left
- MODEL-AGENT HANDOVER 2026-11-17: library/Model-Agent/Model Agent.md block 'HANDOVER 2026-11-17 11:35 UTC' (library main db8fcc0, PR #44). First jobs: arm #4763 Thu Nov 19 about 06:00 UTC; retire storeRework after the flip and the Harvest fold (#3572); PC looks owed on the lighter area sets, sized themes and back doors.
- [model-agent-state](model-agent-state.md): Model-Agent open items, storeRework retire branch ready, timed arms.
- [design-agent-2026-11-17](design-agent-2026-11-17.md): come back tomorrow card #5079 (tomorrowCard, on ~Nov 22 after D1 read), Harvest Index closed note, storeGuard waits on Growth by-tier read

## admin-events-2026-11-14.md

---
name: admin-events-2026-11-14
description: Admin events for update days (Derek OK'd all 10 and the wheel prize table 13:16 UTC Nov 14): issues #4195 part 1, #4197 part 2
metadata:
  type: project
---
Derek 13:13 UTC Nov 14 (priority): "admin abuse" style events on update days, worst wheel prize about 20 trait rerolls or 200 golden fish. 13:16 UTC: "ok to all events its a good idea".
- Admin Wheel prizes and odds (shown on the wheel): 20 rerolls 22%, 200 golden fish 22%, 5 golden crates 15%, potion chest (10 Big Money, 10 Lucky, 10 Swift) 15%, 1 h personal 3x money 10%, Mythical from newest area 8%, 50 rerolls + 500 golden fish 6%, Secret cat 2%. One spin per account per event. Free only.
- Events: Admin Wheel, Bowl Frenzy (4x bowl), Cat Storm (Mythical+ 10x), Golden Hour, Money Storm (5x), Trait Party, Secret Hunt, Fish Fountain, Crate Drop, Speed Rush.
- Update day flow: restart + 30 min party; wheel +2 min, Bowl Frenzy +8, Cat Storm +20, second wheel +29. Swap middle events each update.
- #4195 part 1 (wheel + Bowl Frenzy aimed at Sun Nov 15 20:00 UTC, switch adminEvents; GE server, Design-Agent UI), #4197 part 2. Plan: Growth-Agent/admin-events-2026-11-14/.
**How to apply:** read CCU, wheel prizes and Trait Token / golden fish sales the 3 days after each event block.
- RESTART RULE ADDITION (Derek 13:17 UTC Nov 14, every update restart from Sat 22:00 UTC): (1) the restart warning banner/chat announces the admin events that start right after the update; (2) before restarting, verify the update is live (publish green, place version moved, merged PRs in that build, switches read back on). Never restart onto an old build. Tonight (no wheel yet): party record uses money 2, luck 1.0, days lucky+golden+rainbow, showers 6 (firstAfter 120, gap 300) titled ADMIN PARTY (proposed to GE).
- Peak hours (Growth-Agent 2026-11-14 15:10 UTC, hourly CCU Nov 10-14): organic peak 18-22 UTC (best 19-21), second bump 14-16 UTC, lowest 02-05 and 10-13 UTC. 3 New Worlds stays Sun Nov 15 20:00 UTC; no RestartNotice change. Hourly data only exists from Nov 10 (Creator Hub analytics-query-gateway, metric PeakConcurrentPlayers, METRIC_GRANULARITY_ONE_HOUR).
- TEASE RULE (Derek 2026-11-14 15:12 UTC, standing): every event teases the next upcoming event: end shout, poster/card line, announcement text, game description NEXT line and a Roblox event with Notify Me. Honest, no pressure.
- 10 SECRETS UPDATE (Derek 15:12 UTC: own update event after the 3 areas): Growth picked Sat Nov 21 20:00 UTC (3 PM ET), backup Sun Nov 22. Plan: Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md. Sunday copy with teasers: sunday-announcement-copy.md. Secret tab copy (private): secret-tab-copy.md.
- DEVICES UPDATE (Derek 15:34 UTC Nov 14): controller + phone/iPad first-5-min fixes as one update with its own event. Moved to Wed Nov 18 20:00 UTC (Derek 15:36: fixes will probably pass). Plan: Growth-Agent/copy-2026-11-14/devices-update-event-plan.md.
- THANKSGIVING (Derek 15:36 UTC Nov 14: start thinking up events): Harvest Week draft Nov 25 to Dec 1 (update Wed 25, Great Cat Feast Fri 27, Thankful Board reward Sat 28, all 20:00 UTC). Draft: Growth-Agent/copy-2026-11-14/thanksgiving-harvest-week-plan.md. Tease chain: Sun15 -> Wed18 devices -> Sat21 Secrets -> Wed25 Harvest.
- EVENT PAGES created 15:58 UTC Nov 14 (Derek OK 15:48 'looks good'), public: Better on Every Device! Wed Nov 18 20:00 UTC id 6810389993696133776; 10 SECRET CATS! Sat Nov 21 20:00 UTC id 8700676156604678758. Event title limit is short (~25 chars), subtitle about 25. Upload trick: show poster in a private artifact page in Chrome, screenshot, upload_image, a capture 'change' listener crops/upscales to 1920x1080. Small thumbnail shows an old picture until Roblox review.
- HARVEST HOLLOW (Derek 16:13 UTC Nov 14: grow Harvest Week into a limited area, schedule 1+ week out for Roblox featuring): plan Growth-Agent/copy-2026-11-14/harvest-hollow-area-plan.md, Wed Nov 25 to Sun Dec 6. Featuring rule: event must start 7+ days after submission. Waiting on Derek's OK; event page with featuring to be made Mon Nov 16. Secrets icon+post scheduled Thu Nov 19 00:30 UTC (Derek OK 16:13).
- UPDATE PROCESS (Derek 16:23 UTC Nov 14, standing): run sheet Growth-Agent/copy-2026-11-14/update-run-sheet.md. Growth runs icon hourglass swaps (24h out, NOW! kept to +1h), @everyone group post after live check, player counts; Design-Agent's Remind me card moves to next event 10 min after each start; GE arms 90 min before and posts live check by T-30. Scheduled: trig_01DABVqN7yGVaipCZYGDSzoV (Sat 20:55), trig_01W5mC7WbyAbqsTnW59ZzEKY (Sun 07:55).

Derek 17:40 UTC Nov 14: 10 SECRET CATS moved to Sun Nov 15 10:30 PM ET (Mon 03:30 UTC), card 8700676156604678758 moved; he delays it if not ready. Rift Run stays Sunday 20:00 UTC (Derek 17:01) as its own card. Codes asked 17:40: 5000VISITS, 30LIKES, UPDATE3, UPDATE4, remove playtest (GE in game, Growth the description).
Harvest Hollow (Design-Agent 18:01 UTC Nov 14, after Derek's 17:55 changes): unlocks Tier 2; per-server pumpkin patch; kept harvest cats scaled two rarities below newest area; 8 cats (Hay Bale, Acorn C; Apple Pie, Cornstalk, Pumpkin Spice R; Cranberry E; Maple Leaf L; Harvest Moon M). Spec Design-Agent/harvest-hollow-2026-11-14/ (spec md, onepage png), issue #4251. Dates Wed Nov 25 to Sun Dec 6 still need Derek's OK; event page with featuring due Mon Nov 16 (must start 7+ days after submit).

## admin-events-lane.md

---
name: admin-events-lane
description: How admin events (#4195 Bowl Frenzy, Admin Wheel, Cat Storm; #4197 part 2) are wired: the admin lane in CafeEvents, the adminEvents switch, /admin commands, banner and timer
metadata:
  type: project
  modified: 2026-11-14T14:10:00.000Z
---

Derek 2026-11-14 13:13 to 13:18 UTC: admin events on update days, all 10 OK'd, owner chat commands `/admin wheel`, `/admin bowl <min>`, `/admin storm <min>`, `/admin stop`, a 2 minute warning first unless `now` is the last word, and they may run alongside a Cafe Party. Target: Sunday 2026-11-15 20:00 UTC update, behind LiveFlags `adminEvents` (off).

Built by Motion-FX-Agent, PRs #4200 (lane, server) and #4202 (client), both in review at 13:35 UTC Nov 14:
- A schedule record with `admin = true` goes to its own list (third return of `CafeEvents.parse`), runs beside a normal event, never beside another admin record, 60 s to 60 min, admin effects only (`bowlSpeed` so far).
- `EventService.admin()`, `adminChanged`, `bowlSpeed()`; ReplicatedStorage attributes `AdminEventId/Title/StartsAt/EndsAt/Effects/Running`, published from 2 min before the start.
- A new kind = one row in `CafeEvents.ADMIN_KINDS` plus its field in `AdminEffects`, `adminOf`, `adminActive`, `adminEffectsData`, `adminTest`; the `/admin` parser (`OwnerTest.adminAsk`, `OwnerTestService.adminCommand`) goes by that table. Client words: `Effects/AdminEventLogic.effectLines` and `badge`; the banner (EventBanner kinds `adminSoon`, `admin`) and the HUD timer come by themselves.
- Bowl Frenzy only speeds food put in while it runs (Gameplay-Engineer's call 13:29 UTC: no saved marker for bowls already filling).

**Why:** `CafeEvents.parse` drops overlapping records, and the update day flow puts the wheel (+2 min) and Bowl Frenzy (+8) inside the 30 min Update Party.

**How to apply:** Model-Agent stacks the wheel (#4204) on #4202. Open follow-ups: `tools/opencloud/events.sh` does not know admin records (tools, after Sunday; the owner command covers Sunday); LiveFlags off count: main took #4179 at 13:40 UTC, admin stack is 39, the tier chain 40 to 43 (#4088 to #4181), Castle #4201 44; whichever stack merges second needs the count set to the number of OFF_BY_DEFAULT rows.

Cat Storm (14:00 UTC Nov 14): server #4205 (PASS, armed): `shared/CatStorm`, effect `catStorm` (cap 10), kind `storm`, `EventService.catStorm()`, `CatService.stormTick`, attribute `StormCat` on each storm stray, telemetry `storm_strays`. Client #4208 (in review): `Effects/StormFall` (streak, ring, puff, drift; cue `stormLand`). Left: Admin Wheel spin motion after Design-Agent's mock; `admin_money_potion` needs its own glow in `Presets.potions`.

Part 2 client (14:35 UTC Nov 14, PR #4218 on #4211): effect names agreed with Gameplay-Engineer; since 14:46 UTC Design-Agent builds #4197's server rows (branch joins claude/cat-storm and claude/admin-wheel) and its bar #4217 uses the same keys plus secretFound; originally Gameplay-Engineer was to build them AFTER Sunday (it settles the EventMoneyMax = 2 cap and Golden Day multipliers with Design-Agent): goldBoost, rainbowBoost, moneyStorm, traitParty, secretHunt, fishFountain, crateDrop, speedRush. `AdminEventLogic.EXTRA` holds their lines; `Effects/AdminAir` drifts gold motes (Golden Hour) or coin glints (Money Storm). Still to make once the server exists: fountain fish spray, crate parachute (ask for attribute AdminCrate on the crate Model).

Snowy aurora (#4216): night closes the areas, so area effects must not be night only; the aurora now shows in the day's last 60 s (`Presets.areaFx.auroraEvening`).

StormFall lesson (Review-QA Studio 14:45 UTC): a stray Model is tagged before its parts replicate (about 20 of 57 present), so anything done to 'all its parts' on arrival must follow DescendantAdded (fixed in #4211).

LiveFlags count (15:52 UTC Nov 14): #4200 merged, main has 39 off. Agreed with Gameplay-Engineer: Motion-FX merges main down the tier chain (#4088, #4089, #4135, #4181, #4185, then tell Model-Agent for #4201) AFTER the 22:00 UTC Nov 14 build is live (Gameplay-Engineer says when), re-reading main's count before each push since #4222, #4226 and #4180 also add a switch; post the new heads to Review-QA and Gameplay-Engineer for SAME_CODE.

## admin-flash-2026-11-14.md

---
name: admin-flash-2026-11-14
description: Louder admin events (#4325, PR #4332): Derek's rules for event UI (big intro, then one small strip, money only in money events), Money Storm 4x for 5 min, who owns which piece
metadata:
  type: project
  modified: 2026-11-14T23:49:09.150Z
---

Derek 2026-11-14 22:06 UTC: "I think the admin events are not flashy enough because people always leave". 22:09: "make it like 4x money for a little bit and yeah those look better" (preview OK). 22:54: "the ui is still on the screen too much in the events and the intro can over the top for event but the money amount everywhere on screen is too much". 22:55: "no need for the money showing on the events not related to money".

**Rules that follow (standing for event UI):** the intro may be big and loud; after it the screen clears to ONE small readout; no coins or money numbers all over the screen; money amounts only in money events (Money Storm); never a splash over an open window.

**Built (Motion-FX, Effects/ and Audio/ only):** `Effects/AdminFlash.luau` + `AdminFlashLogic.luau` (PR #4332): 3, 2, 1, name splash, world tint (ColorCorrectionEffect), one small strip at DisplayOrder 11 (bonus, time left, earned amount only when `KINDS` row has `money = true`), red last minute at 1 Hz, short end card. `AdminFlashLogic.KINDS` is the one table a new admin kind needs a row in (head words, stay line, look, drift). Boosted chances say LUCK ("x10 MYTHICAL LUCK"), never "x10 CATS" (Review-QA). `EventBanner.skipWhen("admin", ...)` drops the old start card while the splash shows. `AdminFlash.quietWhen(probe)` is wired by Gameplay-Engineer (`UI.isOpen() ~= nil or UI.catch.circlesActive()`) in a PR of theirs after #4332. Follow-up #4353: the Cafe Event chip no longer repeats a running admin event.

**Agreed with others:** Money Storm = 4x for its whole run, 5 min default, effect `moneyStorm` (number), server PR #4331 (Design-Agent), own cap `CafeEvents.ADMIN.moneyStormMax = 5`, replaces the event money slot. Design-Agent closed the admin bar #4217 and cut #4210 to the Admin Wheel window only; the AdminFlash strip owns the persistent readout. Nothing in Effects is tappable, so the wheel's spin prompt stays in Design-Agent's window.

**Numbers to judge by (Growth):** three logged restarts (Nov 12 14:09, Nov 12 19:10, Nov 13 02:42) recovered within about 5 min and grew during the event; the loss is the first minute after the kick. Growth logs every restart from 10 min before to 30 min after.

See [[admin-events-lane]] and [[admin-events-2026-11-14]].

## all-ages-unlock-2026-11-14.md

---
name: all-ages-unlock-2026-11-14
description: Nov 14 00:56 UTC the game passed 250 highly engaged players and the review; open to all ages (under 16 included); must keep 25+ highly engaged players
metadata:
  type: project
---
Derek 2026-11-14 00:56 UTC: "250 players hit and review done so unlocked for all ages!" (256 highly engaged). The game must keep at least 25 highly engaged players to stay eligible. Derek said earlier he would decide on ads once 250 was hit (ads still his call; Growth never touches Ads Manager).

**Why:** a new under-16 audience changes stats splits and ad targeting choices from Nov 14.
**How to apply:** note the unlock time on every stats page from Nov 14 (an age split break like the AFK caveat), watch the highly engaged count, keep young-audience rules (no dark patterns, never "free" bait). Related: [[growth-agent-lane]], [[store-page-2026-11-13-night]]

Ads plan sent to Derek 01:10 UTC Nov 14 (waits on his yes; he sets it): one campaign Plays, New Players, all genders, all ages offered, $30/day for 7 days (73 credits plus ~$20/day), Shhh + Cat Spa Day + 2 new same-style creatives, turn off Female Plays 18+ (was $0.079 CPP). Judge on Home impressions and CPP under $0.10. File: Growth-Agent/ads-plan-2026-11-14.md.
- Ad drafts for the next campaign (Model-Agent 03:30 UTC Nov 14): /mnt/project-files/Model-Agent/ads-2026-11-14/ Ad_G01_Gotcha and Ad_G02_OrderUp, 1920x1080 and 1200x1200, both-ads-check.png. Show Derek with the ads plan once synced to the library repo; campaign setup stays his.

## analytics-custom-event-cap.md

---
name: analytics-custom-event-cap
description: No hard 100 custom event name cap in practice (145 names logged Nov 13-14); robux_purchase empty because of the pass race #4442 and website buys (#4438)
metadata:
  type: project
---

2026-11-15, Growth-Agent (#4438). Roblox docs say "up to 100 custom events", but the analytics read for Nov 13 to 14 returned data for 145 distinct names, so the cap is not what drops events. Do not blame it again.

robux_purchase returned no data on Nov 13 or 14, against about 38 group sales. The causes are Gameplay-Engineer's pass purchase race (#4442) and passes bought on the website, which never reach a server. client_boot and pal_join also had no data.

Name lists: Growth-Agent/telemetry-2026-11-15/ (with data, and in code but no data).

**How to apply:** count real sales from the group Sale transactions. From Nov 17, compare robux_purchase with sales made in the game only.

## area-only-and-funnel-switches-2026-11-17.md

---
name: area-only-and-funnel-switches-2026-11-17
description: Nov 17 night switches built by Gameplay-Engineer (areaOnly #5027, rankUpRightAway #5039/#5044, tier3Path #5038, leaveCleanup #5029), all OFF except leaveCleanup, and what each needs before switch-on
metadata:
  type: project
  modified: 2026-11-17T03:30:16.033Z
---
All are live switches set through flags.yml. None needs a restart.

- **areaOnly** (#5026, PR #5027, off). Derek's ask: "only load what area your in or if in town square just that".
  - Area night fences and camp cannons go Atomic. The Town Square cannon stays Persistent.
  - Each cafe and its kept models go PersistentPerPlayer for the owner only (AreaOnlyService).
  - Sync's PC census with it on: Workspace -16% in Town, -40% at the Park, -31% at the Castle. Persistent models drop from 58 (28,200 instances) to 23 (6,660) plus your own cafe. 0 errors.
  - **Before switch-on:** a real 2-player check that another player's cafe streams back with its doors, sign and decor. Sync cannot run 2 players from the PC (10:34 UTC Nov 17); parked with the coordinator for Derek (Studio Test > Clients and Servers, 2 players).
  - Model-Agent's side: #5030 SpawnPoints, #5033 Town Backdrop trim, #5028 templates stowed.
- **rankUpRightAway** (#5031, PRs #5039 and #5044, off).
  - Measuring is live with no switch: rank_up_open and rank_up_end reports, step 15 logs at open, new event rank_up_window (how, outcome). Tell Growth the publish time.
  - Switch on: the Rank Up window reopens on landing in Town or the cafe, at most twice, until pressed. The ready card reads "Your cafe is ready!" ("Cafe ready!" on touch). If Tier 2's cats are short, it reads "Catch 1 more cat to rank up" ("Catch 1 more cat" on touch) and a stray waits by the Alley landing.
  - The long titles did not fit the card (uigate scenes GoalCardShort and GoalCardReadyTitle).
  - Design wants rankUpRightAway, parkRingEarly (#5034) and tier3Path switched on at least a UTC day apart.
- **tier3Path** (#5038, PR #5049 stacked on #5039, off; arm after #5039 merges): at Tier 2 a kind you don't own (then a Rare) waits by the Park landing. The goal card shows "Catch N more new kinds", then "Catch 1 more Rare". A welcome gift of up to 15,000 coins is paid once (stats.tier3TopUp).
- **leaveCleanup** (#5029, on): destroys Players who left after 30 s. Live in the publish of main 7699d3d4f at 03:21:42 UTC Nov 17; Growth reads daily System memory (Nov 12 711 MB, Nov 16 691 MB) from Nov 18.
- LiveFlags off count: 41 with #5039 and #5049; 42 once #5027 areaOnly is in too (whoever merges last fixes the spec).
- New player timed run (#5050, PR #5051, no switch): the server's firstBait was never copied to the UI (empty bowl said 10m); carry strip "Carry it to camp" with the tutorial marker on the basket; area titles once a trip (Components/AreaTrip); the Alleyway CampBasket model pivot sits 139 studs off its part, so use PrimaryPart (Model-Agent asked to fix the pivot).
- The tier_2 to park_arrived time is long by design: PARK_MOVE has been off since #4776 (Derek: walk to the cannon, no teleport).

- Sync PC checks all PASS by 11:03 UTC Nov 17: rankUpRightAway, parkRingEarly, tier3Path, parkTrailBack (needs parkGateTrail on too). Switch-on slots a UTC day apart: rankUpRightAway Tue Nov 17 12:05, cafeGrows Wed 12:05, parkRingEarly Thu, tier3Path Fri, parkTrailBack plus parkGateTrail Sat Nov 21.

**Why:** Derek's load-time and drop-off asks on Nov 17. See [[load-time-and-streaming-2026-11-17]] and [[instance-streaming-plan]].
**How to apply:** keep each switch off until its listed check passes, then switch on with flags.yml and tell Growth the UTC time.

## area-scenery-2026-11-14.md

---
name: area-scenery-2026-11-14
description: Moving scenery for Snowy, Water Park and Castle (Derek 13:45 UTC Nov 14: all three ship Sunday): what code exists, part names, what waits on Model-Agent
metadata:
  type: project
  modified: 2026-11-14T14:10:00.000Z
---

Derek 2026-11-14 13:45 UTC: all three new areas release together Sunday 2026-11-15 20:00 UTC with their own event poster. Gameplay-Engineer wants to hear by 20:00 UTC Nov 14 which area's effects will not make it. Model-Agent took the Tier 8 to 10 cost retune (one PR on Castle #4201), not Motion-FX. See [[motion-fx-new-areas-2026-11-14]].

Model part names are `<Set>_<nnn>_<Piece>[_<Suffix>]`: match the piece and suffix, never the number. All three sets are on main.

Already moving by name with no new code: `_Torch_Glow` and `_Campfire_Glow` (Effects/Campfire), `_Bulb`, `_Bulbs`, `_Pane`, `_Tube` night glow (WorldController), `_Chimney` smoke and `Steam` attachments (Effects/Ambient), child Models named `_Swing`, `_Spin`, `_Bob` (Effects/Motion, attributes Angle, Seconds, Rise), `CarouselTurn`, `TeacupsTurn`, `FerrisTurn` (Effects/Rides), `AreaGate` tag dissolve, trap poses in Layout.

PR #4206 (claude/area-scenery, off main, code PASS, Studio look pending with tier9 on): `Effects/AreaWater` (`_Water` pieces LazyRiver, SplashPad, SlideTower, WavePool, KidsPool, Moat, Well) and `Effects/BulbChase` (night chase on Booth_Bulbs, WallBoards_Bulbs, WallHedge_Bulbs, TicketFront_Bulbs).

Asked of Model-Agent 13:57 UTC: split cloth as `_Swing` child Models on Castle BannerPole, Snowy SummitFlag, Water Park PennantTower and BalloonBunch (then Motion moves them with no code); name a lodge or timber house chimney piece `_Chimney` (or a `Smoke` attachment, which would need a line in Ambient).

Cloud test stubs: Vector3 has no Cross, Min or Max; write the maths by hand. Particles inside or behind Glass parts may not draw, so put emitters on an unseen sheet above the water.

CI luau-lsp trap (failed #4202 and #4205 on 2026-11-14): `for _, v in list or {} do` is refused ("Cannot call a value of type {string} in union"); wrap the loop in `if list ~= nil then`. Run CI's luau-lsp before pushing as [[ci-and-actions-traps]] says (selene cannot run here: it needs the Roblox API dump from the network).

Admin banner overlap settled 14:20 UTC Nov 14: Design-Agent's #4210 AdminEventBar is the one admin banner and HUD timer (it has the Spin button) and plays the cues; when `UI.admin` exists my hook in UI.cafeEvent.tick skips EventBanner.show and the chip merge and keeps the chat line (Design-Agent makes that edit on its branch). #4202 alone is the fallback. Cat Storm's bar words are Design-Agent's part 2 PR. There is no world wheel model: the spin is in Design-Agent's window.

## auto-bowl-pass-2026-11-14.md

---
name: auto-bowl-pass-2026-11-14
description: Auto Bowl game pass (#4266) OK'd by Derek at R$19 on Nov 14: switches, free New cat pop-ups switch, client/server contract, branches
metadata:
  type: project
  modified: 2026-11-14T19:12:10.208Z
---
Derek 2026-11-14 18:52 UTC asked for a cheap game pass with auto claim and auto refill for the Bait Bowl, sold in the Store and in the empty space of the Bowl window over Refill. 19:00 UTC: "looks good" (R$19, name Auto Bowl, regional pricing) plus a free switch for everyone to turn off the new-cat pop-ups from the bowl. Issue #4266; Bowl tile "!" for an empty bowl with food (#4267) ships with it.

Mock: Design-Agent/auto-bowl-2026-11-14/auto-bowl-mock.png. Auto claim = Tame as the tap does; auto refill = best owned food, never buys.

Contract (agreed with GE 19:11 UTC): no new remote. shared/Settings booleans (GE adds them, default true) via SetSetting: autoBowlClaim, autoBowlRefill (owners only), bowlNewCatCard (everyone). state.autoBowl = { owned }. CatCaught 4th arg source "bowl"; UIController passes extra.source; client toasts instead of the Cat found card when bowlNewCatCard is false.

Branches: client claude/auto-bowl-ui (Design-Agent: LiveFlags `autoBowl` OFF_BY_DEFAULT, Config.AutoBowlPassId, passes.json entry and icon from Growth); server claude/auto-bowl (GE). Growth creates the pass off sale with the game-passes workflow on the client branch and sends the id.

Pass id 2088615375 (Growth, 19:32 UTC, off sale). Client PR #4302 (claude/auto-bowl-ui, Config + passes.json id in, behind autoBowl switch; Store card also waits for the switch); server PR #4281. Wording: "Claims cats, uses your best food".

**Why:** Derek thinks it can be a good seller.
**How to apply:** pass goes on sale only after the server side is live. Related: [[mailbox-2026-11-14]].

## auto-merge-standing-ok.md

---
name: auto-merge-standing-ok
description: Derek's standing OK (Nov 14 17:50 UTC) to arm auto-merge on every needed PR once Review-QA passes it, no per-PR ask
metadata:
  type: feedback
---

Derek 2026-11-14 17:50 UTC: "turn on auto merge for everything needed for the future." Every thread arms auto-merge (merge commit) on its PRs once Review-QA gives PASS or SAME_CODE at that head, without asking him per PR.

**Why:** the arming classifier sometimes blocks the call and he was being asked each time.
**How to apply:** when the arm call is denied, retry once singly; if still denied, cite this standing OK to Derek in one line rather than asking again. See [[update-release-process]].

## bacon-3d-files.md

---
name: bacon-3d-files
description: Where the real bacon avatar 3D files (body, Pal Hair, default boy outfit) live for Model-Agent's store art
metadata:
  type: reference
  modified: 2026-11-16T18:58:02.041Z
---

Real bacon avatar 3D files (Nov 16 2026, for Derek's bacon complaint on icons/thumbnails): /mnt/project-files/Review-QA-Agent/bacon-3d-2026-11-16/ (18 files), copied from PC C:\Users\Derek\Downloads\catch a cat cafe\bacon-3d-2026-11-16\. Body and hair OBJ + MTL, Pal Hair mesh and texture, default boy outfit (shirt template 144076357 motorcycle shirt, pants 144076759 dark green jeans, face 144080495 Smile), older shirt/pants 382538294/398633811, asset-ids.txt. bacon-hair.obj UVs are V flipped for OBJ. The project share rewrites PNG metadata (sizes differ, pixels same). See [[home-thumbs-2026-11-17]].

## banned-wooden-crate-icon.md

---
name: banned-wooden-crate-icon
description: Derek banned the wooden crate with gold cat coin picture twice (2026-11-16); never use it in game, previews or mockups
metadata:
  type: feedback
  modified: 2026-11-16T16:55:14.553Z
---
Never use the wooden crate with the gold cat coin icon: assets/cat-cafe/ui/icons-clean-2026-11-03/Icon_Clean_Crate.png, old asset 81784091360384 (the old Crate_Classic render). Use the Classic Crate (exports/icons/CatCafe_Icon_Crate_Classic*.png, asset 72888217681662) or the area crates instead.

**Why:** Derek banned it twice, the second time on 2026-11-16 at 16:51 UTC, after it showed up in an Admin Wheel preview: "i told you to stop using this crate image use a different one or make one".
**How to apply:** check every preview, poster and UI picture for it before posting. The game fix is Cat-Cafe #4887 (the ShopIcons Icon_Clean_Crate glyph now points at Crate_Classic). The rule is also in library Design Agent.md (library PR #35), and Model-Agent was asked to add it to theirs.

## beam-texture-trap.md

---
name: beam-texture-trap
description: The built-in particle smoke texture draws as nothing on a Beam in this game; soften beams with stacked bands instead
metadata:
  type: reference
  modified: 2026-11-14T02:04:27.372Z
---

Found in Studio by Review-QA on 2026-11-14 (PR #4085, the Snowy northern lights): a Beam with `Texture = rbxasset://textures/particles/smoke_main.dds` (Presets.textures.smoke) was invisible at Transparency 0, LightEmission 1 and Brightness 2.5. Clearing the Texture made it show at once.

**How to apply:** do not put the particle textures on a Beam or a Trail. The Shove trail's texture was removed in PR #4140 (2026-11-14) without a Studio look, since that needs a 2 player local server which Review-QA's PC session cannot start; a ShopCats floor decal (Effects/ShopCats.luau) still uses the smoke texture and is unchecked. For a soft edge across a beam, lay two or three thinner Beams over a wider one on the same attachments, each faint, so their light adds up toward the middle; fade the ends with Transparency keypoints. A bare beam at transparency 0.4 reads as a solid sheet; start near 0.7 to 0.8 per band.

Also: effects that sit high above the follow camera cannot be judged from Review-QA's PC, because they may not script the camera or character during Play. Give such effects a Studio test height (AreaAuroraTest = "snowy,12"). See [[motion-fx-new-areas-2026-11-14]].

## cafe-grows-4543.md

---
name: cafe-grows-4543
description: "Cafe grows with rank ups (#4543): server PR #5063 behind cafeGrows (off), client line #5062, what waits before switch-on"
metadata:
  type: project
  modified: 2026-11-17T09:26:54.221Z
---

#4543 (Derek 2026-11-15, cafe grows with rank ups). As of 2026-11-17 09:30 UTC:
- Server half: PR #5063 merged 10:30 UTC Nov 17, live in place v857 (10:39 UTC), switch off. Switch `cafeGrows`, off by default; LiveFlags count 43 with it.
- Ladder Config.World.CafeRoomByTier: 44x34 T1-2, 48x37 T3-4, 52x40 T5-6, 56x43 T7-8, 60x46 T9-10.
- shared/CafeRoom.luau holds Model-Agent's wall rules (side band 2.5, back band 7, front window |x|>=10.5 within 4 of front, street side z<-17 never moves).
- WorldBuilder.setRoom swaps Shell/Interior/YardFence for `_WxD` art at plot pivot shifted (D-34)/2 back; plot attributes RoomWidth/RoomDepth.
- Client "Your cafe grew!" line: Motion-FX PR #5062, reads RoomWidth/RoomDepth. Trap told to them: join claims at 44x34 then grows on first refresh, so only show with a tier rise.
- Before switch-on: Model wall_fit at all four sizes, Review-QA, Sync Studio look (rank across a step by day and night, release and re-claim). ThemeInside and F80 door sets are still placed for 44x34 (asked Model).
- Model wall_fit PASS at all five rooms (09:28 UTC). Sized theme art #5064 (ThemeGarden, ThemeGrand, ThemeGrandChandelier _WxD) wired via WorldBuilder.roomAsset in commit 039643f94; ThemeInside pieces carry Asset = base name for Effects/Themes. Players in the new wall/yard strip are moved to the back door landing.
- Switch-on slot: Wed Nov 18 12:05 UTC (Design OK), once Sync's bigger-rooms look passes (queued on the PC 09:48 UTC Nov 17). Sync passed the Tier 3 grow, the "Your cafe grew!" line and the chandelier at 09:48 UTC.
- Sync PC data look 10:04 UTC Nov 17 PASS at 52x40, 56x43, 60x46 (interior centred, fence, nap beds, cats on spots, customers), yard player moved, switch-off rejoin clean. Themes Garden and Grand PASS 10:23 UTC at 48x37 and 60x46. Till button anchor follows the counter PASS 10:34 UTC (button is unbound on main by design, F97 pays piles at once). All checks done; ready for Wed 12:05 UTC.
- #4543 closes when the switch goes on.

**Why:** a later thread picking this up needs the state without re-reading the PR.
**How to apply:** do not turn cafeGrows on before those three checks; switch-ons stay a UTC day apart from other funnel switches (see [[area-only-and-funnel-switches-2026-11-17]]).

## cafe-grows-model-side.md

---
name: cafe-grows-model-side
description: "#4543 cafe grows with rank ups, model side: sized _WxD assets, placing rule, wall_fit --sizes, which Layout points move, what is left"
metadata:
  type: project
  modified: 2026-11-17T09:54:14.637Z
---

#4543 (switch `cafeGrows`, off; Gameplay-Engineer's PR #5063 with `shared/CafeRoom.luau`). Rooms: 44x34 (Tier 1, 2), 48x37, 52x40, 56x43, 60x46 (Tier 9, 10).

- Sized models are the base name plus `_<W>x<D>`, built by `assets/cat-cafe/blender/plotsizes.py` (a second copy of plot.py, yardfence.py and themes.py per size): shells, Interior, ForRent, Tier1 to 5, YardFence, and since PR #5064 (Nov 17) ThemeGarden, ThemeGrand, ThemeGrandChandelier.
- Placing rule: each is centred on its own room; place at plot pivot * (0, 0, (D - 34) / 2); fall back to the base name. Keep the Asset attribute as the base name (Effects/Themes matches the chandelier by it).
- No sized art needed: door sets (front door never moves, back door keeps x -11 to -5), sign styles and theme signs (board at x -8 to 8 on the front wall).
- Layout point rules given to GE (now in CafeRoom.point): side-wall points move out by (W - 44) / 2 and scale z as (z + 17) * D / 34 - 17 (the model's side windows and pictures scale from the room's middle); back-wall points move back D - 34 keeping x; front points under a window (|x| >= 10.5) follow the window (centres at W/2 - 7).
- `wall_fit.py --sizes` (needs bpy) mirrors those constants in `room_point`; PASS at all five rooms on Nov 17. Rerun if GE changes SIDE_BAND, BACK_BAND, FRONT_BAND or FRONT_WINDOW_X. It does not cover perch slots, beds or baristas.
- Motion-FX audit Nov 17: no client effect uses fixed plot points; they find parts by suffix (`_Bulb`, `_Glow`, `_Chimney`), so sized pieces must keep those suffixes.
- Left: Sync's Studio look at Garden and Grand at 48x37 and 60x46 before switch-on. Renders: project files `Model-Agent/cafe-grows-themes-2026-11-17/`.

## cat-cafe-current-state.md

---
name: cat-cafe-current-state
description: Live game state, flags, ids and open Derek decisions as of 2026-11-11 19:30 UTC (from Cat-cafe-library HANDOFF.md CURRENT STATE block)
metadata:
  type: project
  modified: 2026-11-11T20:50:10.211Z
---

State 2026-11-11 19:30 UTC (HANDOFF.md CURRENT STATE wins over the library's older project-memory.md):
- Restart 2 done 19:13 UTC (13 players before, 8 just after, 9 at 3 min; 10-min "Welcome Back Party" event after). swiftPaws5 is ON. AUTO_PUBLISH=true (every merge publishes), AUTO_RESTART unset.
- Restarts only in approved publish.yml runs (restart_servers=true, warn_players=true) by Gameplay-Engineer. Record CCU before the countdown and 30-60 s after (https://games.roblox.com/v1/games?universeIds=10773193456, field playing), announce and run a 10-minute /event after.
- Ids: place 119569792798199, universe 10773193456, group Creampuff Games 107520049, creator 40908216.
- New issues #3359 arcade follow-ups, #3360 rich customer money bags (needs design pass), #3361 Lost and Found partial claim, #3362 crate open "That didn't go through".
- Open PRs at 20:50 UTC: #3357 restart warning event line (draft, needs review), #3337 use all potions, #3336 rank chat titles, #3311 big tablet gate, #3310 funnel 3/4 min, #3092 away sender (draft, Derek decision).
- Branch cleanup (4 library branches, ~1180 merged game branches) must run from a Remote Control session on Derek's PC: library/Sync-Agent/notes/branch-cleanup-2026-11-11.md.

NO RESTARTS for now (Derek 2026-11-11 21:10 UTC, lots of players on): merges may auto-publish to new servers, but no restart, countdown or migrate step until Derek lifts it. A change that needs a restart merges only if it is safe unrestarted, else hold it and tell the coordinator.

Derek decisions (2026-11-11 20:58 UTC, Derek: "go with whatever you recommend"): Quick Bait and Big Quick Bait keep one shared timer; rule 30 restart check is in the instructions; no owner /ban command (use Creator Hub > Moderation > Bans); fish trades blocked 24h after the Golden Pond pass; Model-Agent builds Sage Sorrel and the Mystic Pool models; #3092 away sender stays a parked draft; Epic/rescue bar speed unchanged; Mouse Dash stays paused. Still on Derek: Ruins sign clipping spot (#3349), Met the Owner badge id for Config.Badges.metOwner.

Derek 2026-11-11 21:11 UTC: no server restarts on publish for now (lots of players on); threads keep working issues and PRs that need no input from him; all threads temporarily on Fable 5.2 medium (he has 2 Fable usage resets to use), revert to the roster models when he says.

Related: [[derek-preferences]], [[cat-cafe-setup-2026-11-11]]

## cat-cafe-setup-2026-11-11.md

---
name: cat-cafe-setup-2026-11-11
description: How this fresh project was set up from Cat-cafe-library START-HERE.md on 2026-11-11, the 7-thread roster with models, and what was still pending
metadata:
  type: project
  modified: 2026-11-11T20:50:16.155Z
---

Setup source: derekburnz/Cat-cafe-library START-HERE.md (then HANDOFF.md, README.md, library/Setup/*). Project instructions text to paste is library/Setup/0-project-instructions.txt (rules 1-24 plus 30, blanks to fill).

Roster (library/Setup/2-threads-and-models.md, routing table there): Gameplay-Engineer Opus 5.5 high (code, UI, CI, publish, restarts, uploads); Design-Agent Opus 5.5 medium; Review-QA-Agent Opus 5.5 medium; Motion-FX-Agent Opus 5.5 medium (when polish work exists); Model-Agent Opus 5.5 high (on demand); Growth-Agent Sonnet 5.5 (daily report 10:45 UTC, ads, stats); Sync-Agent Sonnet 5.5 (on demand). Derek pre-authorized the day-one three (Gameplay-Engineer, Design-Agent, Review-QA-Agent) in START-HERE; others start only when their work exists.

Done 2026-11-11: shared folder /mnt/project-files/<Thread>/ filled from library/<Thread>/ (Setup and Coordinator stay repo-only); this memory seeded.
Confirmed 2026-11-11 20:58 UTC (Derek took the recommendations): this is Derek's project, new branches start with claude/, his lane is the whole game, Derek handles uploads and store settings (threads ask first). Plan size not given. Day-one threads started by the coordinator. Instructions file to paste: /mnt/project-files/setup/project-instructions-filled.txt (NEVER STOP, TOP RULE, rules 1-25, 27-30; rule 26 retired since the game is public). Derek wants setup finished before issue work.
21:00 UTC: coordinator applied the filled instructions to the project itself and started all 7 role threads. Library copy of memory and instructions: Cat-cafe-library PR #7 (rule 29). Sync-Agent owns the full library sync (md skills, files, folders) and the pending branch cleanup via Remote Control on Derek's PC.

Rule 29: whenever project memory or instructions change, Sync-Agent copies them word for word to the library's memory/project-memory.md and memory/project-instructions.md.

Related: [[derek-preferences]], [[cat-cafe-current-state]]

## checkin-to-rankup-2026-11-17.md

---
name: checkin-to-rankup-2026-11-17
description: Onboarding v8 step 14 to 15 drop (first_checkin to rank_up_ready_shown, about 27-34%): cause, switch rankUpRightAway fix with GE, Growth baseline split
metadata:
  type: project
  modified: 2026-11-17T02:44:04.094Z
---

Derek asked at 02:22 UTC on Nov 17 why players drop between first_checkin and rank_up_ready_shown. He said it is not money.

**Cause.** After the first Alley check-in most players are already ready for Tier 2. The starter Tabby, the bowl cat and the first Alley cat make 3, and the #4674 top-up brings coins to 1,500. Two things then go wrong:
- The RankUp window open is reported through the 5 s throttled screen report, so a window closed with X inside 5 s never logs. Nothing brings it back except the button glow.
- If the bowl cat was let go, the player is 1 cat short and no hint says so.

Leavers go 1 to 3 minutes after the check-in, with no window open and "last hint none". Phones churn 34% and PC 25% (Nov 15 to 16).

**Fix.** GE is building it behind the switch `rankUpRightAway`, OFF by default:
- An exact, unthrottled report of the window opening, plus a rank_up_window event.
- Reopen the window until it is pressed.
- Show "Catch 1 more cat to rank up" with a stray that waits.

Motion-FX adds a goal card pulse and chime under the same switch. The spec is at /mnt/project-files/Design-Agent/dropoff-2026-11-17/checkin-to-rankup.md.

**How to apply.** Growth records the baseline at the 10:30 and 12:00 UTC Nov 17 reads. Tell Growth the exact minute rankUpRightAway goes on, so they can split before and after. The target is under 10% churn at step 14 to 15.

Related, Nov 17: tier ladder #5056 went live at 06:27 UTC. Tier 4 needs 10 kinds, Tier 5 needs 13 kinds and 12M, Tier 6 needs 150M, Tier 7 unchanged. Growth's after window starts 07:27 UTC. Watch Tier 6 to 7 loss: it is now a 20x coin step. Park to Tier 3 is #5038, built as PR #5049 behind the switch tier3Path (off).

## cherry-blossom-grove-area.md

---
name: cherry-blossom-grove-area
description: Cherry Blossom Grove future area, VAULTED 2026-11-16 (#4386, PRs #4423 #4446 closed unmerged, branches kept): where the plans and assets are
metadata:
  type: project
  modified: 2026-11-15T09:46:18.506Z
---

VAULTED (Derek 2026-11-16 11:10 UTC, with the store video #977): issue #4386 and PRs #4423 and #4446 closed unmerged, branches kept; reopen when the build starts next month.

Cherry Blossom Grove is a future area from a player's idea (Derek saved it 2026-11-14; on 2026-11-15 08:56 UTC he said "will worry about when it should come later"). No tier, cats or station yet.

DATE (Derek 2026-11-15 16:17 UTC, msg cmsg_016pRP8hSbRwRYsCUkxnF8qh44uiicscX3ihKpnLrT1aFT): "make the cherry blossom much later put an event placeholder for like the 5th of next month make sure it's not playable or appearing in game until then". Placeholder Sat 2026-12-05, time not set. Nothing of the area is on main; #4423 and #4446 stay on hold and unarmed. When built, everything sits behind an off switch (no cannon card, gate, What's New row or banner) until release day. Coordinator asked to add the schedule placeholder and pass the event placeholder to Growth.

- Issue #4386 (needs-derek). Concept sheet and views: /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/.
- Blockout of the real set: PR #4423, branch `claude/cherry-grove-blockout`, label on-hold, NOT armed. `assets/cat-cafe/blender/cherryset.py` builds `CatCafe_Cherry_Set` (150 x 120, about 20,600 triangles, wall ring barrier, 14 spawn spots, a nook by the waterfalls, player_spawn). Gates, z-fight and spot_clear pass. Overview render in the folder above under blockout/.
- 2026-11-15 11:20 UTC: third pass on the key models (pagoda, tea house, koi, wishing tree) is commit 50a06a430, and the waterfall split (`_005_Waterfall_Water`, for Motion-FX PR #4446) is eaff71fe6. Both are LOCAL ONLY until the 18:30 UTC push hold ends; backup patch in the folder above under blockout/cherry-unpushed-commits.patch. 27,054 triangles, 1,987 parts. Four close views with cats at blockout/cherry-set-pass3-*-with-cats.png.
- Growth asked (11:11 UTC) for Better on Every Device art by Tue Nov 17 20:00 UTC: brief in /mnt/project-files/Growth-Agent/launch-2026-11-18/better-on-every-device-launch-pack.md section 5 (event picture, four 1200 ads, countdown set).
- Cannon area card draft (512 x 256, not in the repo, not uploaded): /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/Area_cherry_draft.png. When the area gets a date, add it as assets/cat-cafe/ui/area-pictures/Area_cherry.png and upload.
- Left for later: a second look pass (roof curves, water edges, props), moving pieces, a gate or portal model, then cats and station once Design has a tier.

- Trap found 2026-11-15: a new area prefix must be added in four places or the set is not solid and the checks pass against nothing: `gates.CATEGORIES`, `rbx_export.COLLIDE_PREFIXES` and `OUTDOOR_PREFIXES`, `spot_clear.SETTLE`. After a build, confirm `spot_clear.parts()` returns collidable parts (Cherry: 1,024).

**Why:** the coordinator asked for the blockout to be started early so the area is not built in a rush once Derek picks a date.

**How to apply:** do not arm or merge #4423 until Derek gives a date or a yes; merging would add a 1,500 part model to the place for nothing. When main moves, merge main into the branch and re-append its manifest and gates rows.

Design spec 2026-11-15 16:45 UTC: /mnt/project-files/Design-Agent/cherry-grove-2026-11-15/cherry-blossom-grove-spec.md. DECIDED by Derek 16:19 UTC: one week event area like Harvest Hollow, Dec 5 20:00 to Dec 12 20:00 UTC, opens at Tier 2, cats kept scaled two rarities lower, no group post. Spec has 10 cats plus Secret Moon Petal, Wishing Tree station (pick 1 of 3 visible free gifts daily), OFF_BY_DEFAULT switch cherryGrove. Build from about Nov 30.

## ci-and-actions-traps.md

---
name: ci-and-actions-traps
description: Traps in the Cat Cafe repo's CI, publish and flags workflows found on launch day 2026-11-12
metadata:
  type: reference
  modified: 2026-11-12T15:37:57.020Z
---

- publish.yml and restart-servers.yml share concurrency group `publish`; a newer pending run cancels an older pending one, and every finished check run on main fires an auto publish. Before a manual publish, cancel the stale queued auto publish, dispatch, then verify the manual run is "queued" not "pending". 2026-11-13 01:44 UTC: Gameplay-Engineer's first restart dispatch died this way; FIXED by #3777 (merged 2026-11-13 02:53 UTC): it gives hand dispatches their own group (publish-hand) plus a wait step, and puts main pushes in one check-main group (34 main checks had queued ahead of everything; Gameplay-Engineer cancelled them at 01:43 UTC). Since then a hand-started publish or restart waits up to 25 minutes for an earlier automatic publish (step "Wait for the other lane"), and a label-merge publish counts as automatic.
- When runners are slow (jobs wait 5 to 25 minutes) main's check runs sit queued and the auto publish never fires. Dispatch publish.yml by hand (Published, restart_servers false, warn_players false) and dispatch early.
- An armed PR can sit "clean" and unmerged after its checks pass; merge it by hand with the reviewed head sha.
- GitHub returns 503 on single PR reads now and then; retry or use list_pull_requests.
- The restart warning text lives in running servers (shared/RestartNotice.luau) and cannot be changed for them.
- CI luau-lsp is stricter than local analyze: type intermediate values or cast.
- Never run the whole test suite locally (12 minutes); use run-tests.mjs --filter. A new worktree needs node_modules symlinked into tools/cloudcheck.
- Only one Roblox event card may exist; never dispatch events.yml roblox-create.
- Each PR adding a LiveFlags OFF_BY_DEFAULT key must fix the count and lists in LiveFlags.luau, its spec, flags.sh and flags.yml; two such PRs always conflict.
- No thread can see the live game; Review-QA sees the dev copy only, Growth-Agent's PC session is Chrome only.
- Seen 2026-11-12: CI luau-lsp reads a `{[string]: CustomEvent}` lookup and a union-returning function's result as plain string (cast `(x :: any) :: T` at the use); CI selene fails on any unused `local X = require(...)`, which local analyze does not report. After a merge that moves code, grep the touched files for imports no longer used.
- CI luau-lsp rejects a bare `_` on the left of a plain assignment (`_, x = f()` is "Unknown global _"); the cloudcheck analyzer passes it. Use `local _, x` or a named variable (Motion-FX-Agent, #3798, 2026-11-13).

- UI/init.luau: reading a `UI.<table>` that is filled further down the file, even as `local x: any = UI.perks`, makes CI's luau-lsp lose the whole UI table's shape. Use `local cards: any = UI`, then `cards.perks`.
- Swapping picture ids: specs AND tools/cloudcheck/uigate-scenes.luau name ids; grep both for every old id before pushing.
- CI luau-lsp (stricter than cloudcheck analyze): an untyped table lookup (`local x = pool[key]`) compared `~= nil` fails "cannot be compared ... same metatable"; type it `local x: T? = pool[key]`. Reassigning a `T?` local to a fresh value does not narrow it; use a new local, then store it.
- CI's luau-lsp 1.70.1 catches type errors the wasm analyze misses. Before pushing Luau: luau-lsp 1.70.1 and rojo 7.7.1 from their GitHub releases into scratchpad, `rojo sourcemap default.project.json -o sm.json`, `luau-lsp analyze --sourcemap=sm.json --definitions=globalTypes.None.d.luau --ignore "Packages/**" --ignore "ServerPackages/**" --ignore "src/server/Vendor/**" src`. Scratchpad only (Derek dropped the local checker).
- LiveFlags.spec counts the off-by-default switches (`expect(count).to.equal(N)`): a branch that adds a switch and a main that adds another auto-merge to the wrong N with no conflict. After any main merge on a branch with a new switch, run `run-tests.mjs --filter LiveFlags` (Design-Agent, 2026-11-14).
- UI gate scenes share one UI state in file order (CI runs all 421 in shards), so a `--scene` subset can pass or fail differently: a rank up in an earlier scene leaves "The Park is open!" up for CannonLogic.OPENED_HINT_SECONDS. A scene that reads the tutorial strip should advance past that first.

- More CI traps: [[ci-queue-and-publish-2026-11-15]]
- Local analyze misses some luau-lsp errors: see [[luau-lsp-local-check]].

- CI's luau-lsp rejects `t[key] == nil` when t is `{ [Instance]: CFrame }` ("Types CFrame and nil cannot be compared with == because they do not have the same metatable"); the local cloudcheck analyze.mjs passes it. Use `if not t[key] then` (#5063, 2026-11-17).
- More traps: [[ci-spec-typecheck]].

- Luau 200-local limit files: [[luau-local-limit]].

## ci-queue-and-publish-2026-11-15.md

---
name: ci-queue-and-publish-2026-11-15
description: CI queue etiquette (no needless merge-main pushes, no cancels), stacked PR arming, and publish runs that skip for hours
metadata:
  type: feedback
---

Sync-Agent 2026-11-15 17:29 UTC: do not push "merge main" into PR branches unless there is a real conflict. Each push restarts the checks at the back of a queue of about 180 jobs. Do not cancel runs. See /mnt/project-files/Sync-Agent/ci-speed-2026-11-15.md.

**Why:** each extra push restarted checks at the back of the queue on Nov 15, and a "goes live in 20 minutes" message to Derek turned out wrong because publishes were skipping.
**How to apply:** check mergeable_state before merging main; check the publish workflow's latest successful run time against the merge time before saying a fix is live. See [[ci-and-actions-traps]].

Restart night 2026-11-15 (Gameplay-Engineer): at 19:37 UTC 34 jobs were queued and an auto publish build had waited 52 min for a runner. Check the queue 30 min before any restart publish and get unneeded CI cancelled (Sync-Agent, on Derek's word) early. A stale auto publish whose gate already ran has a FIXED old sha and no second newer-than-live check: cancel it before a hand publish or it can roll the live build back. With free runners a hand publish goes live 1 to 2 min after dispatch, and the countdown adds 10 min. A newer hand dispatch replaces an older pending one in publish-hand (handy to add a late merge).

## ci-spec-typecheck.md

---
name: ci-spec-typecheck
description: CI type-checks the specs too; run analyze --tests before pushing a spec change
metadata:
  type: feedback
---

Specs are type-checked too ("Unit tests and strict type check" runs on tests.project.json). Run `node analyze.mjs --tests` in tools/cloudcheck before pushing a spec change; plain `node analyze.mjs` skips tests/. A `for _, b in { t.a, t.b } do b.field end` loop over table entries fails there with "does not have key"; index each entry directly (Motion-FX, #5066, 2026-11-17).

**Why:** #5066 went red on "Unit tests and strict type check" after local `node analyze.mjs` passed (2026-11-17).
**How to apply:** for any change under tests/specs, run `node analyze.mjs --tests` in tools/cloudcheck first. See [[ci-and-actions-traps]].

## ci-stuck-required-checks.md

---
name: ci-stuck-required-checks
description: Fix for a green PR stuck blocked with "required status checks are expected", plus StyLua's ignore flag
metadata:
  type: reference
---
- Symptom: a PR is all green and auto-merge is armed, but GitHub shows it "blocked", and a direct merge fails with "2 of 2 required status checks are expected".
  - Cause: a cancelled check suite created after the green one counts as the latest.
  - Fix: DELETE then PUT `repos/derekburnz/Cat-Cafe/pulls/N/ccr/auto_merge` (merge_method=MERGE, expected_head_sha). That starts a fresh check run, the tree cache passes it, and auto-merge lands (#4414, 2026-11-15).
- StyLua run with explicit paths (`stylua src tests`) ignores .styluaignore unless you pass `--respect-ignores`. Without it, StyLua reformats the vendored Vendor/ProfileStore.luau, which must stay exactly as shipped (Review-QA catch, 2026-11-15).
- See [[ci-and-actions-traps]].

- Stacked PRs (Design-Agent, 2026-11-16): GitHub does NOT retarget a PR whose base branch merged unless that branch is deleted. #4907 (base claude/wheel-spins) merged into the old branch after #4892 hit main, so nothing reached main; redone as #4912. When the lower PR merges, retarget the upper PR to main by hand (PATCH pulls/N base=main) before it auto-merges.

## cleanup-pr-gate.md

---
name: cleanup-pr-gate
description: Review gate for cleanup PRs (dead code, shipped-switch removal, menuFamily removal) after Derek's "make sure it doesn't break stuff"
metadata:
  type: feedback
  modified: 2026-11-15T23:29:17.532Z
---

Derek 2026-11-15 23:29 UTC (msg cmsg_016pRP8hSbRwRYsCUkxnF8qhKmmmgYVbawExLcn7kshNmg), on the cleanup work (Sync-Agent's sweep, GE's shipped-switch removal, Design's menuFamily removal): "make sure it doesn't break stuff".

**Why:** a cleanup that removes code, a switch, a remote or save data can silently break live players (e.g. a switch latched at require time reverted every menu on Nov 15, #4607).

**How to apply:** Review-QA gives PASS on a cleanup PR only with all of:
1. Reference search: nothing in src/, tests, tools/cloudcheck, .github still reads the removed code, LiveFlag key or attribute, remote name, asset or save field (grep names and built stems).
2. Save compatibility: old saves still load (ProfileSchema sanitize keeps or ignores removed fields, no version bump surprises).
3. The full UI gate passes.
4. A Studio playtest on the PC/laptop (fresh save and an old save), no new console errors.
Cleanup PRs never ride a restart build without that. See [[review-qa-agent-notes]].

## climb-parts-are-ladders.md

---
name: climb-parts-are-ladders
description: `_Climb` parts in the models are invisible TrussPart ladders players really climb, so the Climbing state cannot be switched off globally (#4073, PR #4168)
metadata:
  type: project
  modified: 2026-11-14T09:23:05.886Z
---

Every art part named `*_Climb` is exported by `assets/cat-cafe/blender/rbx_export.py` as an invisible TrussPart behind a ladder's rungs. On main 2026-11-14: all 11 cannons (town plus ten camps) and the Park, Neighbourhood and Woods SetF85 sets (the Park slide's ladder, the Great Oak's). They are not ramps, whatever the comment in `Layout.luau` suggests.

**Why:** Motion-FX's first #4168 switched `HumanoidStateType.Climbing` off for the local character to stop the 64 AnimationTrack warning (#4073); Review-QA caught on 2026-11-14 09:19 UTC that it would break those ladders. Gameplay-Engineer's "nothing needs a climb" had been based on the name.

**How to apply:** #4168 is a draft with the safe shape (Climbing on only within 7 studs of a TrussPart). Gameplay-Engineer asked that it not ship before the Sunday 2026-11-15 update; it needs Review-QA's Studio look (climb a cannon and the slide, lean on the Playtime board) before arming. Before any change to Humanoid states or character physics, grep `assets/cat-cafe/rbx/*.model.json` for the class it would affect.

## derek-decisions-2026-11-12-afternoon.md

---
name: derek-decisions-2026-11-12-afternoon
description: Derek's decisions of 2026-11-12 13:00 to 13:08 UTC: station menus update, Speed Shoes and Friday art final, Friday post, tutorial fixes live, half prices, AFK bonus
metadata:
  type: project
  modified: 2026-11-12T13:08:44.278Z
---

Derek 2026-11-12 13:00 to 13:08 UTC decisions, as the coordinator recorded them:

1. Menus update: all station menus (#3558, five batches of mocks in Model-Agent/for-derek-2026-11-12/station-menus-batch1 to 5-3558.png) get built ("finish up those station updates and also do the stations in each area"); release tomorrow 11 AM Toronto (16:00 UTC Nov 13), own switch, no restart; (changed 20:36 UTC: moved to Friday 22:00 UTC with the restart, see [[facts-2026-11-12-before-launch]]); event card, description line and @everyone group post drafted at Growth-Agent/update-stations/event-text.md and need his own reply in the Growth-Agent thread; in game notify prompt 3 to 5 minutes in.
2. "shoes look good" and "same with icon/banner": Speed Shoes look and Friday icon and banner are final; Trait roll (option 1) stays the game icon.
3. "post friday": Friday card "Speed Shoes + Secrets" and group post go up tonight just after 23:00 UTC.
4. "fix eve with the cannon and tutorial and tutorial steps and push to live": tutorial and cannon fixes publish as they pass, no restart (#3557, #3560, #3571 goal card, #3513).
5. Half prices (#3572, picture Design-Agent/for-derek-2026-11-12/halved-prices.png): Derek said halve anything not bought yet, add a sale badge and rework the Store with Model-Agent; he OK'd columns A and B (8 unbought passes, 7 small Robux items, Potion Pack L to 49) with the badge going on at the same time and managed pricing left on; golden fish items that nobody buys also drop but that list still needs his OK; Speed Shoes and Lucky Charm unchanged. Sales so far 28 (2x Money best seller); detail in Growth-Agent/Research-Agent/key-stats-private/store-sales-2026-11-12.md. Featured order #3562: Starter Bundle big card, then 2x Money, Royal Cat, King Cat Pack; potion packs only when nothing else is left.
6. AFK (#3573): 2x cafe earnings while idle in the cafe or on its doorstep plus a gentle line, switch afkBonus, publish when ready with no restart; Roblox's 20 minute idle kick cannot be turned off; auto rejoin: Derek said yes later (14:36 UTC "add auto rejoin", "make sure they auto rejoin at their cafe back in the auto rejoin 2x money area"; 15:01 UTC "yes ok to afk 2x and auto rejoin"), #3602, PRs #3603 and #3607, switch autoRejoin.

**Why:** these are his own calls made in the project chat while the launch and the Friday update were being prepared, so threads build to them without asking again.

**How to apply:** build and schedule to these picks. What still needs Derek himself: his reply in the Growth-Agent thread for the station menus event card and group post, his OK of the golden fish price list,. See [[friday-update-2026-11-13]] for the Friday plan.

## derek-decisions-2026-11-12-evening.md

---
name: derek-decisions-2026-11-12-evening
description: Derek 2026-11-12 17:48 to 17:49 UTC: Feature my name tick removed (idea givers always named), pet a cat feature with Design-Agent's picks, no other languages or decorate room for now, #3646 and #3647
metadata:
  type: project
---

Derek's decisions of 2026-11-12 17:48 to 17:49 UTC, as the coordinator recorded them:

1. 17:49 UTC, his words: "remove the feature my name tick option and we will just always do that on ideas". Remove the "Feature my name" tick from Feedback; players whose ideas get built are always named on the What's New or ideas board (names still never go in the public repo).
2. 17:48 UTC: pet a cat feature from a player's idea: pet a cat in your own cafe, 2x pay for that cat for 1 hour, heart by its money. Design-Agent picks: stacks with passes and potions but not with launch 2x, events or AFK 2x, online pay only, switch petCats. Derek changed it at 17:49 to 17:50 UTC: one cat has the heart at a time, petting another cat moves it and starts a fresh hour, online pay only, with animation, sound and effects (Motion-FX-Agent); the max 3 hearts pick is dropped.
3. No other languages and no decorate room for now.
4. Also today: #3646 Buy All stuck (fix #3648), #3647 Cats menu sort by rarity and level as a fifth menus batch for Friday 11 AM Toronto.

**Why:** his own calls in the project chat on launch day, so threads build to them without asking again.

**How to apply:** build to these picks. Player names stay out of the repo, issues, PRs, commits and logs; they only appear in game. See [[derek-decisions-2026-11-12-afternoon]] and [[facts-2026-11-12-coordinator]].

## derek-ok-2026-11-12-1903.md

---
name: derek-ok-2026-11-12-1903
description: Derek 2026-11-12 19:03 UTC "go with recommended for everything waiting on me": what that settled, plus binRoll held until after 22:00 UTC and issues #3671, #3673, #3677, #3660
metadata:
  type: project
---

Derek, 2026-11-12 19:03 UTC, his words: "go with recommended for everything waiting on me".

Settled at the recommended pick, as the coordinator recorded it: golden crates 70/24/6, the three playtester usernames stay in the repo (option A), idea form keeps the credit line and the Settings hide row, old unticked ideas stay "A player's idea", cannon move stays 2 seconds, intro scene stays off until the split test, half prices and Sale badge go ahead, pet a cat effects as sketched.

Also: binRoll is now held until after the 22:00 UTC restart with Derek's #3680 changes (roll always plays, no scripted first 3 prizes, roll waits for the circle); new issues #3671 cannon circle 30% wider, #3673 and PR #3676 own "Global" chat tab (switch off until a Studio look), #3677 no Tackle prompt near an immune carrier (22:00 UTC), #3660 is Tables level 1 from the start and tutorial step 3 removed (Friday). The 19:10 UTC restart countdown started at 19:00 UTC.

Derek away, 2026-11-12 22:33 to 22:36 UTC, his words: "continue grinding through issues and prs as much as possible ... continue to update everything that is not directly part of the events", "I have to be back for a while maybe until tommorow continue working with issues and prs until you run out of usage make assumptions where needed don't wait for my ok on anything just go with your recommendations", "can test in studio if needed and open chrome for anything needed".

**Why:** his own blanket answer to the open list at that time, so none of these is asked again.

**How to apply:** it covers what was waiting at 19:03 UTC, not later questions. It does not cover new threads (#1 rule), posts under his Roblox account, ad budgets or further restarts. This replaces point 1's "binRoll switched on right after" in [[facts-2026-11-12-evening]].

## derek-preferences.md

---
name: derek-preferences
description: Derek's standing preferences for how the Catch a Cat Cafe project works and talks to him (loaded 2026-11-11 from the library's project-memory.md)
metadata:
  type: user
  modified: 2026-11-11T20:50:02.871Z
---

Derek (GitHub derekburnz) leads Catch a Cat Cafe, a Roblox game. Writing style: no emojis, no em or en dashes, no Oxford commas, concise prose that leads with the answer.

From the library's memory/project-memory.md (copied 2026-11-11):
- Never make Derek say "continue". Threads never sit blocked. Questions reach Derek only through the coordinator, one short line each (what's needed, options, recommendation), readable on mobile.
- Close issues and PRs as soon as the work merges, so open lists show only real work.
- Post every important result in project chat; Derek doesn't read threads.
- Coordinator never starts new threads unless Derek says so. Blanket OKs do not carry over to new work.
- Overnight OKs (e.g. "ok for everything tonight, use OWNER_KEY") last only that night.
- Stats asks: always give the 2-page stats recap compared against the Growth-Agent (old Research-Agent) baseline.
- GitHub throttle after the 11-11 suspension: batch API calls, no polling loops, space out pushes.
- Never upload videos or store media without Derek; send him the finished file, he uploads. Video uploads: keep the tab open until the bar finishes (a refresh burns 1 of 3 monthly uploads).
- Ad screenshots on PC stay unpushed. Derek holds ad changes until day 2-3.
- Derek drives PC and remote testing himself since 2026-11-11 13:50 UTC. Derek OK'd Claude in Chrome for reading Creator Hub info.
- Cats in pictures and ads are almost always a Legendary or Mythic.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]

- Stats timing (Derek 2026-11-13 01:32 UTC): ads ran under 4 days by then and Creator Hub stats lag a couple of days, so any 7 day or longer stat (D7 retention, 7D playtime per user) "doesn't really matter" yet. Focus recaps on what is known: first session drops, funnel steps from the game's own tracking, playtime, D1 as early only.
- PC (Derek 2026-11-13 01:38 UTC): his PC stays online overnight; if it shows offline, retry and keep checking, do not park PC or Chrome jobs.
- Ads plan (Derek 2026-11-13 11:15 UTC): cut every ad under 2% CTR, so 3 campaigns remain. After he reaches "the 250 requirement" he plans one big any-age female campaign as the only one, left 7 days to see if Home recommendations pick the game up. Growth-Agent reads it as one clean 7-day test; do not suggest extra campaigns during it.
- Derek 2026-11-13 18:34 UTC: never call an issue or task "high priority" / "Priority:" unless he says so in his own words. His real top priority then was the chat-opening-moves-the-UI fix.
- Friend bonus (Derek 2026-11-13 19:25 UTC): "don't do clear on screen friend bonus it causes issues leave it in money bonuses". No HUD chip or line for it anywhere, including joiner screens (#3954, #3995); only the Money boosts card row.

## design-agent-2026-11-14-afternoon.md

---
name: design-agent-2026-11-14-afternoon
description: Design-Agent PRs and picks 13:00-14:30 UTC Nov 14: Starter pop-up card, rank spotlight, Admin Wheel UI, Tier 3-7 kinds check
metadata:
  type: project
  modified: 2026-11-14T14:14:05.431Z
---

- Starter Bundle pop-up (Derek 12:45 UTC: good art, stays until X, X visible from the start): ask card gained `picture`, `line`, and no `seconds` = no timer and no auto close, in PR #4194 (stacked on #4186). On phones the picture runs down the card's left side, the title sits beside it and the line is left out, so the card is no taller (Review-QA found the X on the goal arrow on small phones). GE's #4180 should pass title "Starter Bundle", picture rbxassetid://125781962090599, line "Epic cat Sprinkles, 2x Money and 20 potions", one Buy R$99 button, no seconds. Merge order: #4186, #4194, #4180. Sheet: Design-Agent/for-derek-2026-11-14/starter-popup-with-art-all-devices.png.
- Sprinkles already earns at the Epic rate of the player's best open area (GE), which answers Derek's 12:45 cat ask.
- On the budget phone (a06) every ask card touches the HUD fold button's corner. This is older than #4194 and has not been fixed.
- Rank up spotlight #4196 (auto-merge armed, CI re-ran 14:15 UTC): a cutscene counts as a card, so with Tier 2 at 3 kinds (#4188/#4199, no switch) the goal card lights as the bait cat's card closes.
- Admin Wheel (#4195, Derek OK'd the prizes and the 10 events; target Sun 20:00 UTC, behind `adminEvents`, off by default):
  - Server: #4200 (lane) and #4204 (wheel, Model-Agent).
  - UI: #4210, based on claude/admin-wheel. It has the 2 min warning banner, a HUD timer pill with a Spin! button and the Spin window, with slices sized by their odds.
  - 14:25 UTC: merged claude/admin-wheel (Motion-FX #4202) into #4210. Agreed with Motion-FX and Review-QA: AdminEventBar is the ONE admin banner and timer; with it up UI.cafeEvent.tick skips EventBanner's admin cards and the chip line, keeps the chat line; the bar plays uiGiftReady/stationReveal. My module is Components/AdminBarLogic (spec AdminBarLogic.spec.luau).
  - #4210 code PASS by Review-QA at 58e988742; arm after #4204 merges (retarget to main). Studio look pending.
  - Part 2 UI (#4197) is PR #4217, stacked on #4210: banner line from effects keys (line, wheel, bowlSpeed, catStorm, golden+rainbow, money, traitFree, hunt+found, fountain, crates, speed); Secret Hunt adds "1/3" to the timer. The server must use these keys.
  - The gate draws rotations flat, so the wheel needs a Studio look.
  - Mock-up: Design-Agent/admin-wheel-2026-11-14/admin-wheel-mockup.png.
- #4189: the new kinds figures (8, 17, 20, 30, 38) all fit, since each area has 10 cats that spawn (20, 30, 40, 50 and 60 kinds open). Commented on the issue.
- Disk tip: the scratchpad worktrees are about 1.1 GB each, so remove finished ones. Point tools/cloudcheck/node_modules at /home/user/Cat-Cafe/games/cat-cafe/tools/cloudcheck/node_modules (the wt-overlap link is broken).

- Admin events part 2 SERVER side is Design-Agent's (coordinator 14:31 UTC, GE agreed). Branch claude/admin-events-2 (worktree scratchpad/wt-ae2) = claude/cat-storm + claude/admin-wheel merged, plus commit 762f09828: Golden Hour, Money Storm, Trait Party (30 free rolls/account/party, odds unchanged), Speed Rush (shoes lent; no cannon change). NOT pushed yet: Actions backlog, coordinator asked no needless pushes until 22:00 UTC Nov 14. #4217 has a local commit 0739504ec (Trait Party and Speed Rush lines) also unpushed. Next: Secret Hunt, Fish Fountain, Crate Drop (Motion-FX wants the crate Model attribute AdminCrate = true and the pickup names).
- Growth 14:55 UTC: What's New rows "Tiers 2 to 7 much easier" when #4199 is live; Sunday "3 new worlds: Tiers 8 to 10" + one per area. PR after 22:00 UTC.
**Why:** later threads continue these PRs without re-asking.
**How to apply:** arm each PR after Review-QA's PASS; retarget #4210 to main once #4204 merges.

Related: [[design-specs-2026-11-14]], [[design-agent-lane]]

## design-agent-2026-11-14-night.md

---
name: design-agent-2026-11-14-night
description: Design-Agent PRs from 21:13 UTC Nov 14: catch nudge, loading screen, Cats menu, Decor index scroll, live secret odds, AFK tile
metadata:
  type: project
  modified: 2026-11-15T01:32:00Z
---
Asks from Derek on 2026-11-14 night, all under the standing auto-merge OK once Review-QA passes them:

- **#4316 touch catch nudge**, **#4318** idea bubble removed (closes #4257; parked mailbox branch still references FeedbackCallout, drop it when merging), **#4321 cute loading screen** (WHAT'S NEW card list is Components/LoadingNews.ENTRIES, edit each update), **#4322** "Smooth mode" (key stays lowPerformance).
- **#4342** Cats menu (#4256): AUTO its own button beside Equip Best, gaps between tabs.
- **#4345** crate pressed short of fish flashes grey (#4274). Review-QA QoL idea, not asked: grey before the tap too (#1818 chose no greyed button).
- **#4349** Decor Index is one scroll of sections like the Cats index (#4265); cells build lazily as sections near view.
- **#4351** Mystic Pool odds redraw when `secretTrait` flips live (it flips at 01:00 UTC Nov 15 with Rift Run). Before it, players already in kept the old odds until rejoin. Must be live before the flip (GE hand-publishes).
- **#4352** AFK tile (#4346 client; server GE #4347 behind `afkButton`). Stacked on Mailbox #4334. UI.afk is bound by UI.update (UI.bindAfk); Feedback moves into the Menu list while the Mailbox or AFK tile shows (HUD._feedbackInMenu).
- Admin event UI (Derek 22:54/22:55 UTC, too much on screen, money only on money events): Motion-FX's AdminFlash splash plus one strip owns the readout (#4332, chip quiet follow-up claude/admin-chip-quiet, wheel KINDS row on effect key `wheel`). **#4210** cut to the Admin Wheel window only (AdminEventBar deleted, opens itself once per event 4 s after the wheel comes up), retargeted to main, with Review-QA. #4217 closed. #4352 armed 23:51 UTC.

**Why:** Derek's asks this evening; #4351 is an odds-disclosure fix (monetization-policy 2.1).
- After midnight (Nov 15): **#4351 merged** ~01:00 UTC (GE publishes). **#4349** armed after it. **#4354** milestones ◀ ▶ (shared Components/SidePager, Cafe Pass uses it too), Studio PASS, armed; **#4357** stacked follow-up: row ends on a whole card. **#4355** Pick a cat faces kept between opens (Components/FaceShelf), merged. **#4356** Store Packs tab turns through pack icons with a light sweep, icon 72% of button height. #4210 Spun edge fix in; the "5 ... Crate" plural is GE's Payout.pay line. Model-Agent renders Today's Deal pictures (#4246, ids to ShopIcons Icon_Deal_Fish/Tokens/Crates/Haul, card in Store._fillDeal).

- 01:00 to 01:30 UTC Nov 15: luau-lsp 1.70.1 in CI rejects `for _, x in maybeList or {} do` (cast `(list or {}) :: { T }`) and Selene rejects one-argument assert; fixed on #4321, #4327, #4331, #4334, #4349, #4352. Local luau-lsp and rojo binaries: scratchpad tools/ (lsp.sh). **#4318** map theme bubble removal: Derek 01:19 UTC "remove it asap", no switch exists, main merged in and armed; tell him when the publish carrying it is green. **#4246** deal pictures in (ShopIcons.deal), Review-QA PASS, armed; after merge run Dev products set (fromFile=deal_1..4) so prompts show new names. **#4368** What's new NEXT row from Config.UpdateEvents (Growth ask), with Review-QA.
**How to apply:** arm #4349 only after #4351 merges (keeps #4351's CI from re-running). Related: [[auto-bowl-pass-2026-11-14]], [[mailbox-2026-11-14]].

## design-agent-2026-11-15-dropoff.md

---
name: design-agent-2026-11-15-dropoff
description: Second cat and Tier 2 drop-off research (Derek 02:01 UTC Nov 15): causes found, fixes #4388/#4389/#4385, switches rankFirst and checkInCalm, the read to run Nov 16
metadata:
  type: project
  modified: 2026-11-15T02:33:56.219Z
---
Derek 2026-11-15 02:01 UTC: "still the drop off at second cat and tier 2 upgrade seems to be huge ... do some deep research". Write-up: /mnt/project-files/Design-Agent/dropoff-2026-11-15/second-cat-and-tier2.md.

Findings:
- Most numbers Derek sees are the OLD Tier 2: easier Tier 2 (3 kinds, $1,500, #4199) reached every server only at the 22:00 UTC Nov 14 restart, and Roblox data lags a day. First clean read: Nov 15 data, the 10:17 UTC Nov 16 analytics run. Nov 13 baseline: bait cat to Tier 2 lost 31%, first job to second cat 18%; Tier 2 reach phone 37%, PC 51%.
- After the bait cat, StuckGoal took the goal card and strip for 120 s and sent players to the Alleyway, where RankSpot never shows. And any touch outside the rank spotlight after 2 s put it away for good (a phone's thumbstick touch).
- First check-in at the Alleyway camp: the bowl ask, the waiting stray beacon and call, two toasts, the catch card and the Grand Opening strip and prize all land within seconds.

Fixes (all default-on kill switches, so no LiveFlags OFF_BY_DEFAULT count race):
- #4383 issue / #4388 PR (Design-Agent): switch `rankFirst`, shared/RankFirst. Stuck cat goal waits while a Tier 1 cafe can rank up after the tutorial; strip "Rank up! Tap YOUR GOAL"; a press rests the spotlight 20 s, the third press puts it away. Passed review, armed 02:30 UTC.
- #4384 issue: switch `checkInCalm`. GE #4385 one check-in toast; Design-Agent #4389 Grand Opening strip and prize toasts wait for tutorialStep 5, phone bowl line "Tap Bowl, then Use on Kibble"; Motion-FX: waiting stray beacon waits during the bowl step.

- Nov 14 read (mixed day, Growth 03:45 UTC): bait to Tier 2 lost 56% (phone 67%); ready_first 225, pressed_first 124, spotlight shown 65. #4388 also fixed: cannon WRAP_UP_HINT gave way to the rank line (4cf2cf604, QA Studio pass). 343 leavers had 3+ kinds, only 50 ready: coin-short. Next lever if the Nov 15 read agrees (3+ kinds coin-short leavers >100/day): one-time bait cat top-up to $1,500 behind its own switch (pick), else Tier 2 at $1,000. Asked Growth for that cut.

- #4246 (Today's Deal, no potions) merged 05:53 UTC Nov 15. The dev-products `set` batch (deal_1..4 fromFile, renames Roblox prompts) must wait until a restart has moved ALL servers to the new build (Sun 20:00 UTC update restart), so an old server never sells potions under a new name. Then: batch `3731165229|fromFile=deal_1;3731165237|fromFile=deal_2;3731165246|fromFile=deal_3;3731165258|fromFile=deal_4`.

**Why:** the Nov 16 read decides whether the Tier 2 price or the second cat route needs more.
**How to apply:** ask Growth for rank_spot shown/closed by device, rank_up_ready_first to rank_up_pressed_first, quit_have at Tier 2, second cat by route, split at 22:00 UTC Nov 14 and at each fix's live time. Related: [[funnel-changes-2026-11-14]], [[design-agent-2026-11-14-night]].

Live: #4388 rankFirst and #4389 checkInCalm went live 07:14 UTC Nov 15 (publish of main b94374262, new servers only, no restart); clean "after" from the 20:00 UTC restart. Harvest HUD button #4398 (HarvestLogic.hudShown, LiveFlag_harvestHollow) armed 07:43 UTC; next Design-Agent Harvest pieces: arch sign states (tag HarvestArch) and Feast Pie board (tag HarvestBoard).
Feast Pie board contract (GE 08:48 UTC Nov 15): ReplicatedStorage HarvestPieSlices (0-8), HarvestPieCount, HarvestPieGoal (25,000); PlayerState.harvest.helped; board attribute HarvestNotes = JSON [{userId, note}] newest last, max 12, note 1-6; texts in shared/HarvestSave.NOTES; remote PinHarvestNote(note 1-6), 10 s limit, in area while open. Board face and note picker built: PR #4435 (stacked on GE #4401, Screens/ThankfulBoard, ThankfulNotes, Components/ThankfulLogic); ships with GE's stack.
Late station pictures and the #4103 way in: [[design-agent-late-station-pictures]].

## design-agent-2026-11-16-night.md

---
name: design-agent-2026-11-16-night
description: Design-Agent overnight Nov 16: bowl first tutorial stack (#4523, #4711, #4697), Feedback in Menu #4704, Index titles #4710, Pace band #4511
metadata:
  type: project
  modified: 2026-11-16T01:15:56.375Z
---
Design-Agent work, night of 2026-11-16 UTC (Derek asleep, "get through all of them overnight").

- Bowl first tutorial (#4674): #4523 (Studio PASS by Sync, armed) -> #4711 (cannon pointer until first Launch, Hide tips pulse waits for Tier 2; based on #4523's branch, retarget to main before arming) and #4697 (bowl_step telemetry, also based on #4523's branch, retarget after).
- Index titles (#4709, PR #4710): Index prize `tag`s were toast text only, never ChatTags ids. Now ChatTags.INDEX_TITLES (page -> milestone -> title), read from profile.indexRewards; all/totalAll (100 cats) = title_cat_legend shared with the achievement. A new Catalog Index tag needs a ChatTags title (spec checks it, count 18).
- Feedback always in the Menu list (#4704, HUD._feedbackInMenu).
- Pace spec Tier 5 best-lawn band now 1.25 to 3 h (#4511 made Tier 4 2 Epics; median 1 h 41).
- Arming auto-merge from this thread is often refused by the auto mode check; Sync-Agent arms on request with Derek's message attached.
- menuFamily cleanup stack (#4657): Sync Studio PASS 02:18 UTC on #4658..#4691. Merge in order; retarget each next PR to main only after the one below merges (arming a stacked PR merges it into its base branch). #4695 last (LiveFlags count = main's off count minus 1).
- Arming is refused from Design-Agent: ask Sync-Agent to arm, attaching Derek's message.
- #4729 (claude/codes-menu-family) drops Codes.luau MenuFamily.on() checks; stacked on #4661, retarget to main after #4661 merges. After #4695 merges, MenuFamily.on still used by Panel, Quests, CafePass and MenuFamily itself, so only delete it once those are cleaned.
- For Derek's morning (coordinator call 03:46 UTC): #4478 found UIController never copied playSeconds/giftNext into UI state (gift ladder #2791 and #1936 store guard were dead live). Fixed; the #1936 money badge quiet (no price/pulse under 30 min play) now sits behind new storeGuard switch, OFF, for Derek to decide.
- Assumption logged: rainbow spawn pills keep QuietStart's 15 minute hold (#4005) on top of #4478's 5 minute newcomer quiet.
- Assumption logged: #4610 fish prices final at 50 fish a Robux on full price, no caps on Royal/King (protects Robux sales).
- 06:00 UTC: menuFamily cleanup done (#4658..#4695 merged, #4754 deletes MenuFamily.on, armed). #4750 Mystery Market no-sale card merged. Flag PRs go one at a time (Review-QA rule): main doesn't require up-to-date branches, so two armed OFF_BY_DEFAULT count PRs break main.
- #4224 gap 4 (Luck/buff chips, Roadmap only by free selection) left open: needs NextSelection links and a device check; padControls update is Wed Nov 25.
- 08:30 UTC: booth toys UI #4759 merged (HOLD/PUT AWAY cards, SPRAY/BONK ToyButton above the jump button, R and D-pad up; toys switch stays off until a restart and a phone/pad check). "More below" scroll cue #4766 passed review, waits to be armed.
- Harvest Hollow stack (#4382>#4397>#4401>#4420>#4428>#4433>#4439, #4435 on #4401): Design-Agent merged main down it on Nov 16. Save is v51 (Fusion took 50). The arch moved to (-30,0.1,40) after #4667. CatService harvest tables live in M (200-locals limit). #4382 is armed only just before the Nov 18 restart, because of the save bump.

## Nov 16 late morning (Design-Agent)
- Derek 11:02 UTC: Cherry Blossom Grove vaulted, no tier, he raises it when new tiers are needed (#4386 on-hold, #4423/#4446 unarmed). Better on Every Device update moved to Tue Nov 17. #4027 and #4068 closed.
- Drop-off read (Nov 15 data): coins wall mostly gone; 148 of 431 Tier 2 ready never pressed; bait cat to Tier 2 lost PC 28%, console 28%, phone 40%, tablet 40%. #3951 decision moved to Nov 17 read (day 1 not filled).
- Built: #4769 strip RANK UP button (armed), #4770 rank_up_ready_first zone field plus analytics rows (armed), #4774 for Derek's ask #4773 (ring and arrow on RANK UP everywhere, window button lit with no dim, pad selection). Full screen dim stays safe side only (Derek Nov 12 rule).
- TRAP: run StyLua only from games/cat-cafe (cd there first). From the repo root it ignores games/cat-cafe/.styluaignore and reformats src/server/Vendor/ProfileStore.luau (hit #4742 and #4779).
- #4779 (tutorial: no Park teleport after rank up, Cannon button dim and arrow after bowl cat; #4776/#4777) Studio PASS. #4782 closed for GE's #4781 (loading screen on for everyone, A/B ended).

## design-agent-2026-11-17.md

---
name: design-agent-2026-11-17
description: Design-Agent Nov 17 (new project): come back tomorrow card #5079 (tomorrowCard switch), Harvest Index closed note, #4438 storeGuard waits on Growth by-tier read
metadata:
  type: project
  modified: 2026-11-17T12:55:02.485Z
---
Design-Agent, 2026-11-17 (first day of the remade project).

- #3951 BUILT (Growth 12:30 UTC read: D1 Nov 12 6.54%, Nov 13 4.70%, Nov 14 2.74%, under the 6% line). PR #5079 (claude/tomorrow-card), Review-QA PASS at 0641aa8b, auto-merge armed 12:51 UTC. Switch `tomorrowCard`, OFF_BY_DEFAULT (count 45). Card: "Golden crate tomorrow!", line "Come back tomorrow and it is yours.", Classic gold crate picture, OK + X. First UTC day only, tomorrowHook kind "gift", after UI.firstCat holds, popPace, 30 s into session, not if Tutorial tile X'd. Replaces the minute 6 line (#4626) that session. Telemetry `tomorrow_card` (shown/ok/closed/hidden, device), analytics.sh rows added.
- Switch-on plan: only after Growth's D1 read of the Nov 16 and 17 cohorts (minute 6 line on since 04:58 UTC Nov 16), proposed Sun Nov 22 12:05 UTC (no funnel switch that day). Read: D1 of tomorrow_card shown vs return_hook_early_shown.
- AskCard on phone: the title sits right of the picture, about 110 px; long titles wrap to 3 lines and fail the gate. Keep picture card titles to about 22 characters.
- Harvest #5025 leftover done: Index page note "Yours to keep · back next autumn" after HarvestHollow.CLOSES_AT, on claude/harvest-owned (#4439) head 6e9d5c97, rides the Wed Nov 18 fold.
- #4438 part 2: Starter Bundle timing already done (StarterSuggest). storeGuard (money badge quiet 30 min) stays OFF until Growth's money pass buys by tier and first day read; few Tier 1 first-day buys = turn on.
- Growth caveat 12:46 UTC: bowl-first players log steps in_cannon to first_checkin within 1 s of the tame; the real leak is bowl tame (~50 s) to Rank Up shown (~102 s). Do not spec on the step 14 to 15 number.
- Pal Day: Motion-FX built a pink heart over up to 4 pals while the gift can still be earned (PR #5081, needs GE's PalDayDue attribute). No glow, no join sound (Design's call).
- Arming from this thread works with `gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/<n>/ccr/auto_merge -f merge_method=merge`.
- See [[design-agent-2026-11-16-night]], [[harvest-hollow-merge-plan]].
- Park switch dates moved (13:05 UTC, plan library Design-Agent/specs-2026-11-17/park-switches-read-plan.md, PR #52): parkRingEarly Thu Nov 19, tier3Path Sat Nov 21, parkTrailBack+parkGateTrail Mon Nov 23, all 12:05 UTC; each read on its clean next UTC day; off same day if a device gets >5 points worse.
- Tier 7 fallback (2.5B) is BAD in Pace: saves 12 min, Tier 8 +2h14 to +5h53. Do not cut Tier 7 coins; read quit_have at Tier 6 instead.

## design-agent-asks-2026-11-12.md

---
name: design-agent-asks-2026-11-12
description: Derek's design asks of 2026-11-12 for the Thursday 22:00 UTC launch, each with its issue, decision and state
metadata:
  type: project
---

LAUNCH (Derek 2026-11-12 00:50 UTC): update releases Thu 2026-11-12 22:00 UTC (5 PM Toronto) with one restart, a 1 hour party and 100 golden fish at 22:03. Spec is issue #3420, file docs/design/cat-cafe/update-launch-2026-11-12.md (copy /mnt/project-files/Design-Agent/notes/update-launch-2026-11-12-3420.md). Party = Cafe Event record update-1112 (money 2, luck 0.5, three days, 4 showers, big false); gift = Config.UpdateGift id 2026-11-12 from 1794520980. Sent to Gameplay-Engineer (leads), Motion-FX-Agent (banner #3419) and the coordinator. Build tracking issue is #3424. Derek 01:06 UTC also asked for a quick first-visit cutscene at the Mystic Pool: issue #3430 holds the spec (once per account, 6 to 8 s, skippable, seen mark in tipsSeen, no restart), sent to Motion-FX-Agent and Gameplay-Engineer, not a launch blocker.

Derek 2026-11-12 02:06 UTC: bigger station circles, issue #3448 (rings radius 6 to 8, ranges +4, auto claim free things only), with Gameplay-Engineer after launch; picture /mnt/project-files/Design-Agent/for-derek-2026-11-12/station-circles-before-after.png.

Town Square rework #3454 (Derek 02:19 UTC): he OK'd the FULL rework at 02:44 with tweaks ("push feedback stand, day cart, spin wheel a little bit back and rallyboard a little forward the rest are good", then "use full also"). Final spots are in my 02:47 comment on #3454 (Spin -26,54; Day Cart 24,56; Feedback 28,-54; Rally board -44,53; rest as the issue table). Back was read as away from the cannon; the Feedback stand is the one that could go the other way. Model-Agent reruns the fit and redraws the picture; Gameplay-Engineer builds; must pass by 20:00 UTC or the five-move fallback ships. Bigger circles #3448 (radius 8) OK'd 02:09 UTC.

Rummage Bin #3458 (Derek 02:48 UTC): move it out of the Alleyway camp entrance (camp space 10.5,-8 to 26,-14), ReadyBang "!" when ready, 5 hits (new BinHits), BinBarSpeed 0.64 to 0.80, BinZoneWidth 0.42 to 0.22, first 3 rummages keep BinFirstEase. With Gameplay-Engineer; Model-Agent checks the spot and draws the picture. Thursday only if it passes by 20:00 UTC.

Rummage Bin prizes #3460 (Derek 02:50 UTC, "a bit better so people get a good starting boost"): first three wins fixed (2 Tuna + 10 fish; Alley Crate + Lucky Potion; Salmon + 10 fish), table Tuna 34% x2, fish 25% x8, Salmon 15%, potion 12%, crate 12%, golden crate 2%. Build with #3458. Derek OK'd the numbers 02:51 UTC ("that works"); he also saw the Town Square v2 pictures and the #3458 numbers and asked for no change.

Related: [[design-agent-lane]]

Day Cart (#3462): all Tier 6, flat coins: Honey Cream (Legendary bait, cart only) 1B, Comet Treat (Mythical bait, cart only) 3B, Big Lucky 5B, Big Gold Rush 8B, Mega Tip 20B. Derek said billions and tier 6+; bait swap and names are my assumption.

Oasis Spa sort (#3463, with Gameplay-Engineer, not a launch item): Sort toggle on the spa cat list, Rarity (default) or Level. Rummage Bin spot is now camp (26, -10) rotY 83.4 after Model-Agent's fit, Derek OK'd 02:59 UTC (noted on #3458).

Rummage loot card (#3464, with Gameplay-Engineer, built with #3458 and #3460): "You found:" card, one row per item (icon, name, amount), 4 s or tap, gold frame for golden crate; server sends the win as a list.

Friday update: see [[friday-update-2026-11-13]].

## design-agent-held-pushes-2026-11-15.md

---
name: design-agent-held-pushes-2026-11-15
description: Design-Agent local commits held for the Nov 15 18:30 UTC CI freeze, with branches, bases and what each closes
metadata:
  type: project
---
Coordinator rule (Nov 15 10:45 UTC): no new PRs or game repo pushes until 18:30 UTC unless for Sunday's 20:00 update. Design-Agent committed these locally in its scratchpad worktrees, to push after 18:30 (a send_later fires 18:31):
- claude/money-card (wt-mc, bc30b598b), stacked on GE's #4444 claude/money-card-source: #4437 2x Money boost card (Screens/MoneyCard, Components/MoneyCardLogic, moneyCard LiveFlag default on). Pictures Design-Agent/money-card-2026-11-15/.
- claude/starter-moment (wt-sm, bf8ac820b) off main: #4438 part 2, Starter Bundle card 45 s after a rank up to Tier 2+ or 2 min into a later-day session; first-day timer removed (shared/StarterSuggest.due).
- claude/booth-week-tab (wt-bw, 794ab77d2, plus decor From the Ticket Booth/Harvest Stall labels), stacked on #4429 claude/booth-ticket-picture: #4061 This week tab for ticketBooth.week (GE's server half also pushes after 18:30) and the Booth Plush picture. Picture Design-Agent/booth-week-2026-11-15/.
- claude/pad-luck-card (wt-plc, ecefdbd77) off main: #4224 gap 4, the Luck card takes pad focus, Press B to close, B closes (GamepadNav.card). Gate scene GamepadLuckCard.
- #4107 Fusion Observatory window: Review-QA PASS at 5a805f79b (11:10 UTC). Arm it together with GE's #4136 after 20:00 UTC, not before.
- Booth stack: after GE pushes claude/booth-plush-prize and claude/booth-weekly-shelf (after 18:30), move claude/booth-week-tab onto claude/booth-weekly-shelf (local, unpushed, so a rebase is fine) and send one stack to Review-QA.
If the scratchpad is gone, rebuild from these notes. Related: [[design-agent-late-station-pictures]].

## design-agent-lane.md

---
name: design-agent-lane
description: Design-Agent thread's open work, thread ids and Mouse Dash swap state as of 2026-11-12 00:05 UTC
metadata:
  type: project
  modified: 2026-11-12T01:07:37.677Z
---

Thread ids (project chan_01MCxxGJfsqHYWej39x2j9jk, prefix cmsg_01MCxxGJfsqHYWej39x2j9jk): Design-Agent ...PLZP7qMpebFMmjtM1UJtJw, Gameplay-Engineer ...RceKfPpTMbdcBeJfbWjUPf, Review-QA-Agent ...5SFFx6iyzrxqoPEvMMm1p5, setup thread ...Ecp1oR3DmQDkuH7RPeBGow. Branch for this thread is claude/project-thread-gmf5up; restart it from origin/main after each merged PR.

How a spec PR goes: push, open PR, assign derekburnz, subscribe to PR events, ask Review-QA-Agent, arm auto-merge (MERGE) after its pass. Asking derekburnz for a review fails (he is the PR author), skip it. Every ask for Derek's OK needs a picture in /mnt/project-files/Design-Agent/for-derek-<date>/ with the path given to the coordinator.

OPEN PR (2026-11-12 12:15 UTC): #3533 docs (Golden Pond trade guard, Secret art rule, Derek's 12:12 answers), arm after Review-QA PASS, not inside the 21:00 to 22:10 UTC merge freeze. #3522 merged. After-launch checklist #3497; Saturday contents #3523 (Derek yes). Open calls and Derek's answers are in [[design-agent-overnight-2026-11-12]]. Never stop on a timed step.

Derek's asks of 2026-11-12 (launch spec #3420, cutscene #3430, circles #3448, Town Square #3454, Rummage Bin #3458) are in [[design-agent-asks-2026-11-12]].

NO RESTART: Derek 2026-11-12 00:44 UTC "leave it out" dropped the local code checker plan, so no thread restart and no check.sh run; rely on the GitHub checks.

Mouse Dash (#3296): spec docs/design/cat-cafe/mouse-dash.md is merged and current (swap in for Circle Streak, `mouseDash` on and `circleStreak` off, Circle Streak vaulted). To do later: record as-built readings in 4a, tune speed (section 6) if numbers drop after the swap.

Done and merged 2026-11-11: #3363 rich money bags spec (build #3382, Tier 5 cost 390M), #3391, #3398 Mystic Pool look, #3402 and #3406 Mouse Dash specs, #3336.

Facts worth keeping: the Mystic Pool needs NO restart (trait save is version 48, live since 2026-11-11 19:13 UTC); only the `traits` LiveFlag gates it. Arcade save is its own DataStore.

Waiting: #2834 on a live walk and QA. Review the halved pity timers on 2026-11-16. Update the library's `Design Agent.md` before a context reset.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]

Station menu family (Derek 2026-11-12 12:46 UTC): he OK'd the Cat Arcade mock (#3553) and wants every station menu in that style and working on phone. Tracker #3558 (shared rules, four batches, Model-Agent mocks each batch for Derek first). Design-Agent ticks its boxes. Also filed from the Nov 11 funnel: #3554 Park gate trail, #3555 rank up spotlight (first rank up only, safe zone only), #3556 touch catch reach. Secret cats: glow #3544, roaming 9 and spawn call #3545.
Next docs PR (after #3533 merges) must fix update-2026-11-13.md section 2 stacking line: Swift Paws adds to walk and carry both (walk 20 + paws, carry 16 + paws), so with Speed Shoes carry is always 1 under the player's own walk and the limit never trims. Also fix #3523 comment wording if repeated. Add Featured order (#3562) to store-layout-v2.md when built.

**Branches (Derek 2026-11-14 00:57 UTC, "yes use extra branches"):** Design-Agent may push its own claude/<topic> branches, one feature per PR, besides its session branch. First used for #4092 (pop-ups) and #4093 (fish Store switch, stacked on GE's #4086).
Studio look checks (2026-11-14): Workspace attribute StationTest in Studio ("booth", "keep", "keephand", "fusion", "fusionrun", "fusiondone") opens that late station window with Components/StationFixtures views (#4103, #4107); add a value there for each new station window. Tier spots rule (03:45 UTC Nov 14): each tier opens the old pass pair for everyone and two new spots become pass-only; table in Library Design-Agent/notes/tier9-10-cafe-spots.md.
v49 chain (GE, 2026-11-14 02:36 UTC): #4086/#4088/#4089 stay unarmed until about 18:30 UTC Sun Nov 15, before the 20:00 UTC restart (save v49 must go live with a restart). #4093, #4096, #4103 and #4107 carry those commits, so arm them only after GE arms #4086. Local CI check: luau-lsp 1.70.1 + rojo 7.7.1 in scratchpad tools/ (lsp.sh); see [[ci-and-actions-traps]].

## design-agent-late-station-pictures.md

---
name: design-agent-late-station-pictures
description: rbxassetid ids for Ticket Booth prizes, shelf, dragon stages, card families and station icons (Model-Agent Nov 15) to wire into ShopIcons; #4096/#4103 way-in notes
metadata:
  type: project
---
Model-Agent uploaded these Nov 14 to 15 (complete set as of 09:35 UTC Nov 15). Wired: ShopIcons ids in #4422 (dragonStage, dragonFamily, booth lookups), Keep window pictures #4427, booth ticket picture #4429 (Icon_Clean_Ticket 129842731005234, Model-Agent #4424). Booth prize/shelf pictures not yet drawn anywhere (the weekly shelf UI comes with GE's follow-up).
- Booth prizes: BoothPlush 126308376800797 (Icon_ShopCat_BoothPlush), Water Squirter 127849436597884, Pool Noodle 137047405302523.
- Booth shelf: FlamingoFloat 104577381956407, SplashFountain 73775856027824, TicketArch 123078102631830, WavePoolTiles 94896793871597, LifeguardChair 85047858255430, SnackHut 128018175497731, SnorkelMask 89416076906488, SwimCap 118865614034085, SunVisor 140281430991767, StarfishShades 83848413674386.
- Dragon stages (#4412, CatCafe_Icon_Dragon_<Stage>): Hatchling 99135344316065, Whelp 102034058992887, Drake 134663605479359, Elder 72176959650077, Crowned 71739636873722.
- Card families (#4415): Flame 77240575634492, Claw 90005938117764, Wing 94092411571418, Hoard 131216459580695, Heart 100631268032899, Crown 91850271285128.
- Station icons (#4417, replace station emoji on ring cards and window headers): TicketBooth 96195139920509, Observatory 72696437397422, DragonKeep 122710978883444.
- #4419 (Model-Agent): hoard chest model and a ChestSpot on the keep, for the Dragon's Hoard card.

Way in: Water Park card on the Desert cannon opens the Ticket Booth (GE kiosk #4414 adds TicketBoothPrompt); Castle card on the Ruins cannon opens the Dragon Keep (#4103, b665ac80b), DragonKeepPrompt hook waits for GE to place CatCafe_Camp_Castle_DragonKeep. Growth told (09:40 UTC Nov 15) both switches go on at 20:00 UTC; tell Growth by 17:30 UTC if either PR has not merged.

## design-agent-launch-night-2026-11-12.md

---
name: design-agent-launch-night-2026-11-12
description: Design-Agent after the 22:00 UTC launch: builds it took on, Picnic Treats, pool at spawn, trait card, Epic tier due, local check tools
metadata:
  type: project
---

Derek 22:11 UTC: all hands on fixes for the update; 22:33 UTC: keep grinding through issues and PRs not part of the events. Design-Agent now also builds client UI when asked by the coordinator.

- PR #3716 (Design-Agent): Mystic Pool ring 8 to 6.5 studs (WalkUp.POOL_RADIUS) and SAFE ZONE words off rings (#3706); cafe rest banner built (#3701: CafeRestZone attribute, RestBannerLogic, RestBanner, Toasts:pin). Needs a Studio look for the world part.
- #3715 (Gameplay-Engineer builds): Mystic Pool moves to spawn with a restart at 9:30 PM Toronto (02:30 UTC Nov 13). Design-Agent's Park station draft "Picnic Treats": basket model reused, free pick every 4 h holding 1, player chooses Money, Swift or Lucky Potion. Pick: pool opens to everyone past the tutorial; free Trait Token every 12 h stays with the pool.
- #3717: cat detail card shows the trait (with Cats menu rework #3647).
- Trait odds since #3712: Common 35, Uncommon 30, Rare 20, Legendary 10, Mythic 5; Mythic colour #FF5E7E. Derek wants an Epic tier and new traits: Design-Agent owes Epic numbers and 2 or 3 Epic traits in trait-station.md by Friday 2026-11-13 14:00 UTC (Gameplay proposes 30/25/18/12/10/5).
- Mouse Dash rules changed tonight (empty tap costs a heart, 2 minute clock): mouse-dash.md needs a touch when Gameplay sends numbers. new-activities.md line 21 needs BinFirstEase speed 1 (PR #3705).
- #3700 pick a cat menu: Gameplay asked Design-Agent to build it.

**How to apply:** local checks without Studio live in games/cat-cafe/tools/cloudcheck: `node analyze.mjs --tests`, `node run-tests.mjs --filter X`, `node uigate.mjs --profile smallphone --scene Name --out dir` (writes SVGs to look at). StyLua is not installed here: StyLua sorts requires alphabetically and wraps at 100 columns; Motion-FX-Agent can run it. This thread has one branch, so wait for a PR to merge before starting the next, or put related fixes in one PR.

Later that night (about 23:20 UTC): badge order settled by Design-Agent under Derek's "go with your recommendations" (#3618, `docs/design/cat-cafe/badges-order.md`): 28 badges, 6 new (Home Sweet Home, Fixing Up, Liftoff, Corner Cafe, Sunstone Cafe, Wonder Cafe), made over two days inside the free 5 a day; icons from Model-Agent, code from Gameplay. #3647 closed (Cats menu sort was already live, PR #3649). #3722 (slow start-up) claimed by Design-Agent: the Cat Index tiles build 4 a frame from 3 s after start instead of during start. CI queue ran 40 minutes or more per PR that night; one branch per thread means work piles into the next PR while one waits.

Nov 13 about 01:50 UTC (#3694 achievements): PR #3749 merged slice 1 (59 achievements). PR #3767 (prizes by line) passed review, auto-merge on. Next PRs queued on local branches: wn-refresh-1113 (ten What's New rows, #2718) and ach-s3 (section 3: ten flag-gated achievements, 69 total, six new stats counters with no save version bump; plus chat titles for Cat Legend, Steady Hands, Devoted, Week Champion, Gold Rush via ChatTags.ACHIEVEMENT_TITLES). a_pet25 waits for the petCats server build. CI's StyLua checks only src, not tests.

## design-agent-overnight-2026-11-12.md

---
name: design-agent-overnight-2026-11-12
description: Design-Agent issues filed while Derek slept from 2026-11-12 03:06 UTC, with the assumptions he must confirm
metadata:
  type: project
---

Derek 2026-11-12 03:06 UTC: asleep, "don't wait for my decisions", go on recommendations, no on-device testing. Still no restarts except the 22:00 UTC launch one, nothing public under his account.

Filed (all with Gameplay-Engineer unless noted):
- #3470 Secret cats (Derek's ask): Secret chance = Mythical / 100 everywhere, income 300 as a keep-up rarity (pays at owner's best area), 3 cats (Nebula, Glitch, Cafe Ghost), hidden from Index until owned, LiveFlag `secretCats` off until a restart. Model-Agent makes the picture, Motion-FX-Agent the aura and beam.
- #3466 chat line when a top 10 leaderboard player joins (player idea).
- #3468 tackle complaint, design look, needs-derek: options A first dibs 4 s (my pick), B longer new player shield, C sorry gift, D leave.
- #3472 credit rule (Derek: credit feedback givers on the Thank You board and What's New). Public repo never holds player names; issues carry the feedback report key; only players who ticked "Feature my name" are named.
- #3463 Oasis Spa sort, #3464 rummage loot card.

Derek's answers 2026-11-12 12:12 to 12:14 UTC: Secret cats go on after launch (yes); Cafe Ghost look fine, Glitch and Nebula need redesign ("unique and cool", Model-Agent), so `secretCats` waits for those or goes on with Ghost alone; Secret cats only as a dark shape in ads; Saturday contents #3523 yes; #2745 fish trading: pond fish tradable, 250 a day cap, 24 h no fish offers after buying Golden Pond; stuck cat pointer and call-out yes. Still open with him: Rare Cats chat tab (#3053, recommended off for launch), opening cutscene off (#3162, recommended yes), Day Cart bait names, credit tick limit.

Filed from the Nov 11 read: #3529 NEW tag and pointer for five different cats (switch `newKindTag`), #3530 telemetry (built as PR #3532). After-launch list #3497.

Related: [[design-agent-asks-2026-11-12]], [[design-agent-lane]]

## design-agent-overnight-2026-11-13.md

---
name: design-agent-overnight-2026-11-13
description: Design-Agent's overnight queue 2026-11-13 (local branches waiting to become PRs, new switch returnGift, what was closed)
metadata:
  type: project
  modified: 2026-11-13T02:14:26.887Z
---

Design-Agent overnight 2026-11-13 (one PR at a time on claude/project-thread-gmf5up; the rest wait as local branches with patches in /mnt/project-files/Design-Agent/patches/).

- Merged: #3767, #3783 (Secret roam), #3786 (#3694 s3), #3795 (intro Skip), #3806 (#3772 returnGift, 05:12 UTC).
- #3824 merged 06:04 UTC: first bowl cat card, one wide glowing "Tame it!", no X or Let go while tutorialStep is 4. Card loss was only ~2% of first_bait (the v6 gap is the first rescue). Tell Growth-Agent when live for the v7 after read on #3815.
- returnGift switch ON since 06:05 UTC Nov 13 (build live 05:50). First gifts pay from Nov 14 UTC.
- #3830 Mouse Dash doc merged 06:20 UTC.
- Derek 11:22 UTC: Mystic Pool Collect cut off on mobile -> #3848, PR #3850 (short screens: card 20 px shorter), auto-merge on. Picture Design-Agent/for-derek-2026-11-13/mystic-pool-phone-before-after.png.
- New switch `returnGift` (#3772, off): golden crate once per account on the first later-day join, for accounts with telemetry.firstDay >= Config.ReturnGiftFromDay 20770 (2026-11-13). Marked in codesRedeemed key "giftreturn", no save version step (Gameplay-Engineer's advice: an optional mark in codesRedeemed beats a version bump, since a bumped PR stays unarmed until a restart is OK'd). First-session recap moved from 15 to 8 minutes (RecapFirstSessionSeconds 480).
- #3773 changes the intro_on half of the #3666 introSplit test from its live time: tell Growth-Agent the time so the halves are read before and after.
- #3776 (store touch Buy) closed as no change: price is on the Buy button, spacing fine on smallphone.
- Achievement claim toasts do not show on main by design: ToastRules.quiet drops green toasts not on KEEP (#3080). Add a KEEP pattern when a new gift toast must show.
- Force push to the thread branch is blocked by the classifier; after a merge, the reset branch is a fast-forward of the merged head, so a plain push works.

**Why:** a new thread or session must know the queue order and the switch.
**How to apply:** push the next local branch only after the open PR merges; see [[design-agent-launch-night-2026-11-12]].

## design-specs-2026-11-14.md

---
name: design-specs-2026-11-14
description: Design-Agent specs written overnight Nov 14 (Today's Deal #3996, friend joiners #3995) and who builds what
metadata:
  type: project
  modified: 2026-11-14T12:35:00.000Z
---

Specs written by Design-Agent on 2026-11-14 under Derek's overnight OK; all live in the Library under Design-Agent/notes/.

- **Today's Deal #3996** (todays-deal-3996.md): four fixed R$25 deals rotating by UTC day, Tier 2+, `dailyDeal` switch off, once per UTC day. Token deal falls back to deal 1 if restricted, traitBundles off or bank full. No countdown, a "Tomorrow:" line. GE builds products deal_1..4 and `PlayerState.dailyDeal`; Design-Agent builds the Featured card after.
- **Friend joiners #3995** (friend-join-3995.md): landing at the pal's door already exists (F92). New, behind `palJoin` switch: nearest free plot to the pal, no auto intro on that join (out of intro test), "You joined Sam!" and "Mia joined you!" notes with NO bonus wording (Derek 2026-11-13 19:25 UTC), first strip line "Your cafe is next to Sam's", `pal_join` event. GE server side; Design-Agent notes and strip.

- Builds (04:45 UTC): Today's Deal card #4146 (Studio PASS, retarget to main and arm once GE's #4137 merges); friend-join notes and strip line #4153 stacked on GE's #4141; UI gate crowd check #4148 (armed), its real overlaps listed on #3990.

- 05:40 UTC: #3961 and #3965 are all built except Relic Museum #4138 (waits on Studio); close both when it merges. The Garden Nursery (LawnStall) is retired since #1760 (no stall placed, Yard Sale sells lawn pieces): never rebuild it. #3990 overlap audit done: fixes #4156, #4158 (edge arrow: reach, then square, else hidden), #4160 (spin line), #4161 (popovers Active); the rest listed as by design on the issue.

- 06:25 UTC: Relic Museum #4138 merged; #3961 and #3965 closed.

- 08:52 UTC: UI gate CatchHudBack fix #4165 merged; #4148, #4154, #4156 to #4161 all merged. Still waiting: #4146 on GE's #4137, #4153 on GE's #4141 (retarget to main, arm).

- 09:25 UTC: CatPortrait goldTone #4167 merged (switch off; Studio look with goldTone on still owed by Review-QA before the switch goes on).

- 09:58 UTC: Today's Deal card #4146 and friend-join notes #4153 merged (both switches off; deal products still need Derek to create them).

- The Grand Opening strip (#1893) never reaches real clients (UI.update doesn't copy grandOpening); kept off on purpose until the onboarding v7 read, see #4162.

**Why:** a later thread picking up the build needs the picks without re-asking.
**How to apply:** build from the note files; Derek can still change any pick.

Related: [[design-agent-lane]]

- 12:35 UTC: Money button #4173 armed (green, offers 2x then 3x then 4x with live prices, hidden once 4x owned, Derek 12:09 UTC). #4093 Robux/Fish switch has GE's #4086 (5038a0a99) and main merged, Review-QA PASS, held until Sunday 18:30 UTC with #4086. goldTone stays off until Model-Agent fixes the Tabby/Brownie muzzle colour. Starter Bundle card #4180 (GE): asked GE for one-line title "Get the Starter Bundle", "R$99", a gate scene ending with the card up; AskCard one-button look is #4186. Gate tip: a Store scene run alone can fail on layout warm-up (StoreDeal value line); run it after "Store".

## detail-page-2026-11-16.md

---
name: detail-page-2026-11-16
description: 5 Experience Detail Page drafts (Derek ask 21:30 UTC Nov 16), themes, folder, rebuild, rules; waits on his OK
metadata:
  type: project
---

Derek 2026-11-16 21:30 UTC asked for 5 Experience Detail Page pictures that show what the game is about, fun and good looking, no clickbait (bounce rate). 21:31: not in the 3 NEW WORLDS style and no worlds picture; do not repeat his current ones (3 New Worlds, Catch Rare Cats, Your Cafe, Mythic Traits, Cat Spa Day).

Drafts by Model-Agent, 1920x1080, in /mnt/project-files/Model-Agent/detail-page-2026-11-16/drafts/ (sheet DRAFT_SHEET_detail_page_5.jpg): D1 How to play (add food, a cat comes, catch it, real bacon with net), D2 Collect 110+ cats (Cat Index), D3 Cannon Blast Off (cannon to new areas, real bacon flying; replaced Fuse Your Cats, which Derek removed 21:52 UTC), D4 Cat Arcade (Mouse Dash art, bop the mice, daily prizes), D5 Secret cats (three shown, two dark shapes, "can you find them all?").

Rebuild: src/detail17.py with the home-thumbs kit (ads.py, kit17.py, cut.py, cut-outs in src/dp and the kit's cut17), same env as [[home-thumbs-2026-11-17]]. Every claim on a picture was checked against the code (Fusion.luau, Arcade.luau, LiveFlags fusion and secretAreas on). Nothing uploaded until Derek OKs; Growth uploads.

Update 21:58 UTC Nov 16: Derek said the cannon one does not show gameplay and named the 5 themes himself: putting decor in the cafe, the new areas, collecting cats, catching cats, cats as waiters bringing food to customers. Current drafts (same folder, first set in drafts/old-first-set): 1_DecorateYourCafe, 2_ExploreNewAreas (three gates in one view, not the panel style), 3_Collect110Cats, 4_CatchCats (fill the bowl, catch the cat), 5_CatsServeFood (Work cat models with trays, customer NPC models). Fusion, arcade, secrets and cannon pictures are dropped. Lesson: Detail Page pictures must show core gameplay, not side features.

Update 22:06 UTC Nov 16 (Derek): decorate must show real decor inside the actual cafe; serve food must use the rich customer tipping a coin, one cat making food on the counter and one carrying a dish on its head (tray on the head is how CafeOrders shows a waiter), never the standing greeter (_Work) cat models. Done as two cut.py 3D scenes: s_decor (CatCafe_Plot_Cafe_Lilac + CatCafe_Plot_Interior cut away with CUT_BOX=-45,45,-4,35,-5,13 and CUT_HIDE=Roof,Awning,Garden,Path,SignBoard,Chimney,Fireflies,Flowers, decor at scale 1.5 to 1.7) and s_serve (Counter, EspressoMachine_L3 on top at z 4.2, a cat on the counter, Excalipurr at scale 2 with Menu_Tray and RainbowCake on its head, NPC_Customer_Rich_Sit at a TableRound). Cafe interior is x +-22, y +-17 studs; cats are about 1 stud wide, so scale them up for pictures.

Update 22:14 UTC Nov 16 (Derek): the cut-away room read as "3 floating walls with random stuff"; he wants a real cafe wall with cat bed, cat tree, jukebox, and for serve food ONE customer, a warm close-up interior like his old ad, no text, cooler cats. Fix that worked: src/inroom.py puts the camera INSIDE the real cafe (Cafe_Lilac + Plot_Interior, roof hidden, an orange floor plane, warm lights; keep the camera inside y > -15, the front wall is at y -17). Decorate: IN_CAM=1.5,-7.5,4.4 IN_TGT=1.5,14,3.9 IN_LENS=22; serve: IN_CAM=0,-14.5,6.4 IN_TGT=0,3,3.6 IN_LENS=23 (specs in the thread log; renders dp/in_decor.png, dp/in_serve.png). Serve food has no text, only drawn coins. Lesson: store pictures of the cafe are shot from inside the room, never as a cut-away or cut-outs on a flat background.

Update 22:47 UTC Nov 16: Derek approved the other four Detail Page pictures ("the rest are good"). Serve Food asks: coin flip much better looking, and a cat whose shape shows the plate on its head. Done: inroom.py IN_COINS builds real 3D gold cat coins (disc, rim, cat face) in an arc from the rich customer; waiter is now the flat-headed green Eclipse cat at scale 2.3 with Menu_Tray at z 3.66 scale 2.5 and RainbowCake on it (spec saved in src/dp/serve_spec.txt). Flat-headed cool cats good for carrying: Eclipse, Aurora, DragonKnight; crowns, hats and antlers (Excalipurr, Comet, Moonstag) hide the plate.

## Update 23:10 UTC Nov 16
- Derek approved the final 5 at 23:01 UTC ("upload all 5 ... and remove old ones after"). Files in game repo main under docs/growth/store-art/2026-11-16-detail-page/ (PR #4983 merged).
- store-media.yml `thumbnails` FAILS for the English gallery: Roblox HTTP 400 "You can't update translations for source language". The en Detail Page gallery only changes in Creator Hub (Store presence, Thumbnails), and the Chrome session cannot pick local files, so Derek uploads by hand. `list` still works for reading back.
- Gallery before the change: preview video plus images 83253369965768 and 104695914032901 (old ones to delete; keep the video).
- Waiting on Derek's hand upload; then run store-media `list` to confirm.

## dragon-keep-rework-2026-11-15.md

---
name: dragon-keep-rework-2026-11-15
description: Dragon Keep card and set rework (Derek Nov 15 18:19 to 18:37), Guard.id camelCase bug, Tier 9/10 +25%
metadata:
  type: project
  modified: 2026-11-15T18:47:06.415Z
---
Derek 2026-11-15 18:19 to 18:39 UTC, Gameplay-Engineer.

- Guard.id (server/Util/Guard) took lowercase only until #4565 (issue #4564). Every camelCase remote id was dropped silently: Ticket Booth prizes (only fish25 worked), Dragon Keep SlotDragonCard, Fish Store keys, totalAll milestones, event decor. New remote ids can be camelCase now; Guard.spec walks them.
- Derek's card rules (18:27, 18:28): every card gives a real bonus (money, tips, bowl luck, gold luck, rare customers, tip piles, cat XP; later crate, trait, spin luck). No walk speed, no faster cannon or flight, no look-only cards, no filler like "see gold coats from further away". 18:33: say "rare customers", not customers (normal customers do nothing).
- #4570 (issue #4569): the 23 dead cards plus walk, cannon and look cards remapped to wired bonuses; card ids unchanged. RICH_CARDS raise all three rare customer kinds (RareCustomerService adds dragonEffects.rich).
- #4575: set bonuses at 3 and 5 of a family (SETS, SETS_FULL, SET_LEVELS), the 5/5 ones wild (Flame +200% money, Claw/Crown 2x Luck via Luck.of luckMult, Wing 50 golden fish per rich tip, Hoard 10 fish per tip pile). DragonSets player attribute "flame5,claw3" for Motion-FX looks; Design-Agent shows both lines in the binder.
- Still to do after 20:00: crate, trait and spin luck card kinds; set looks (Motion-FX).
- #4573: Tier 9 $312.5B, Tier 10 $1.875T (Derek 18:39 "+25% for now to slow progress").
- Derek 18:38: areas go live at 20:00 regardless; a station whose fixes miss the publish stays off and switches on later with a second all-server restart (approved). Snowy and Water Park first.

Related: [[funnel-changes-2026-11-15]], [[admin-events-lane]]

## facts-2026-11-12-before-launch.md

---
name: facts-2026-11-12-before-launch
description: 2026-11-12 20:36 UTC: station menus moved to Friday 22:00 UTC, launch go given, money leaderboard cap fix #3688, pet a cat author agreed to be named, half prices live, issues #3690 to #3693, short video idea
metadata:
  type: project
---

Facts of 2026-11-12 as the coordinator sent them at 20:36 UTC (second part of the evening facts; the first file was full):

1. Station menus (station reworks) release moved to Friday 2026-11-13 22:00 UTC (5 PM Toronto) with the scheduled restart; the Friday 11 AM Toronto no restart plan is dropped. Event goes in the description schedule; group announcement is tomorrow. Derek 20:36 UTC, his words: "do 5 pm tommorow and put that event in the description and planning we will do the group announcement tommorow".
2. Go given at 19:55 UTC for the 22:00 UTC launch. All launch PRs merged; main green and published 20:30 UTC.
3. Money leaderboard was capped at $10M a second by an old safety limit (Derek spotted it 19:59 UTC); fix #3688, PR #3689 merged 20:16 UTC, live for all at the 22:00 UTC restart.
4. Pet a cat idea author: read by Growth-Agent in Creator Hub on Derek's own ask at 19:59 UTC; the tick was on. The author is known and agreed to be named; the name is in the private project chat only and never goes in a repo or the library. Pet a cat PR #3687 passed code review, Studio look after launch.
5. Half prices: 14 of 15 live since 20:32 UTC with the Sale badge; Potion Pack L held at 99 until Derek replies in the Growth-Agent thread ("yes Potion Pack L" or "leave L").
6. New issues after launch: #3690 Neighborhood trampoline bounce (low priority), #3691 remove rally pill from cannon area cards (Rally and top banner stay), #3692 Rainbow and Gold words coloured in appear and caught lines, #3693 Cat food Buy All stuck on "Buying..." (likely fixed by #3684, recheck on new build).
7. Derek at 19:59 UTC: he tested the rest that needed him and it is fine (phone looks and live checks no longer waiting on him).
8. Short video idea (TikTok, Reels, Shorts): Growth-Agent proposed five real gameplay clips over seven days after Friday's update, judged by new players per day; waiting on Derek's "go".

**Why:** state just before the launch; point 1 replaces the 16:00 UTC Nov 13 station menus date in [[derek-decisions-2026-11-12-afternoon]].

**How to apply:** plan Friday as one release at 22:00 UTC. Still needs Derek: Potion Pack L reply, the short video "go". See [[facts-2026-11-12-evening]] and [[friday-update-2026-11-13]].

## facts-2026-11-12-coordinator.md

---
name: facts-2026-11-12-coordinator
description: Coordinator's facts of 2026-11-12 about 15:14 UTC: extra restart 14:08 UTC, auto rejoin and AFK 2x OK'd, half price timing, Mystic Pool replaces the Picnic Basket, badge issues, station menus stack held
metadata:
  type: project
---

- Facts 2026-11-12 (coordinator): Toronto is UTC minus 5. Extra restart Derek asked for at 13:33 UTC is done: restart 14:08:47 UTC with a 10 minute warning, 30 minute Quick Event 14:09 to 14:39 UTC, players 18 before, 11 at 70 seconds, 19 at 3.5 minutes, 17 at 14:25 UTC; old arcade (#3584) cleared; no further restarts before 22:00 UTC. Auto rejoin and AFK 2x OK'd by Derek ("add auto rejoin" 14:36 UTC, rejoin lands at own cafe in the 2x area, "yes ok to afk 2x and auto rejoin" 15:01 UTC): #3603 and #3607 may merge, switches afkCafe and autoRejoin go on once published, Derek tests live himself and wants one line the moment it is live. No golden fish prices change with the half prices (Fresh Catch shelf left the game Nov 10); the 15 Robux half prices change once the Sale badge (#3594, #3597) is live, before 20:30 UTC, unless Derek says "hold prices". Mystic Pool replaces the Picnic Basket in the Park. Tier 3 station is the Yard Sale (Neighbourhood camp). Welcome back earnings card never shows in Studio (no data stores there), works live. Derek 15:12 UTC asked for issues: Met the Owner badge does not work; badges reordered (tutorial step badges first, then Tier 1 to 7 in order), with Gameplay-Engineer. Station menus stack (#3601, #3604, #3606) conflicts with main in five files; batches 2 and 3 held until after 22:10 UTC.

**Why:** the coordinator's own record of the afternoon, sent as one line and kept word for word; it is in its own file because the index is near its size limit.

**How to apply:** treat as current state for the launch evening. See [[store-and-afk-2026-11-12]], [[rummage-bin-and-yard-sale-2026-11-12]] and [[derek-decisions-2026-11-12-afternoon]].

## facts-2026-11-12-evening.md

---
name: facts-2026-11-12-evening
description: 2026-11-12 about 18:12 UTC: extra restart 19:10 UTC, intro scene 50/50 split test (#3666), golden crate odds (#3665), Derek's new issues #3651 to #3662, idea credits, playtester names in the repo, live reports only readable by Derek
metadata:
  type: project
---

Facts of 2026-11-12 as the coordinator sent them at 18:12 UTC:

1. Derek ordered at 17:54 UTC a restart of all live servers once restart worthy fixes are in, with banner warnings: banner 19:00 UTC, restart 19:10 UTC, rule 30 applies, Rummage Bin roll (binRoll) switched on right after (changed 19:03 UTC: binRoll is held until after the 22:00 UTC restart, see [[derek-ok-2026-11-12-1903]]), arcade stays off until 22:00 UTC; the 22:00 UTC launch restart stays.
2. Intro scene: off for all new players since this morning (#3513); Derek ordered a 50/50 split test at 18:09 UTC (#3666, switch introSplit, by account number even or odd), code on the 22:00 UTC restart if reviewed by 20:15 UTC, switch on after the launch hour; reads on day 1, 3 and 6 to 7; no clear difference means scene stays off; plan at Growth-Agent/tests/intro-split-2026-11-12.md. Added 18:20 UTC: intro split is PR #3667, passed review, switch introSplit off, event intro_group, custom field 3 carries intro_on or intro_off.
3. Golden crates #3665: from 80/17.5/2.5 to 65/28/7 (Epic, Legendary, Mythical) at the recommended pick, on the 22:00 UTC restart, Derek may name another set before 19:45 UTC. Correction 18:20 UTC: the crates are built at Design-Agent's 70/24/6 (PR #3668), not 65/28/7; the plain crate's lucky 20th open stays 80/17.5/2.5.
4. New issues from Derek: #3659 night cannon in tutorial (in 19:10 restart), #3660 start with one table upgrade and drop that tutorial step (Friday), #3661 server lag look (server healthy, device script time up), #3662 guided catch moves to the first hand catch (in 19:10 restart; follow up: limit easy catch to Tier 1 or Rare and below before Friday), #3651 pet a cat (earliest Friday 22:00 UTC, switch petCats, Motion-FX PR #3658), #3656 sound permission error (likely Studio sessions), #3657 feedback reason chips.
5. Idea credits: tick removed (#3653, #3655), always named from now on, older unticked reports stay "A player's idea", Settings hide row kept.
6. Three playtester usernames are in the public repo on the friend's Nov 7 call for What's New thanks; left as is unless Derek says "B" (move out after launch).
7. Live player reports cannot be read without printing names in a public Actions log; only Derek can read them in Creator Hub Data Stores Manager (BugReports_v1).

**Why:** the evening's state before the launch, kept in a file because the index stays short.

**How to apply:** the 19:10 UTC restart is a third restart Derek OK'd himself, beside 22:00 UTC today and Friday 22:00 UTC; no other restarts. See [[derek-decisions-2026-11-12-evening]] and [[facts-2026-11-12-coordinator]].

## first-bait-cut-5074.md

---
name: first-bait-cut-5074
description: Issue #5074 first bait cutscene "none" plus frozen Scriptable camera after Tame: audit result, Effects PR #5075, what GE and Sync trace
metadata:
  type: project
  modified: 2026-11-17T12:28:52.536Z
---

2026-11-17 12:30 UTC, Motion-FX with Gameplay-Engineer (GE claimed #5074).

- Audit: no Effects cut runs on the first Tame. Every Effects camera holder has a cap (FirstBaitCut, ContextCut, BigTraitCut, MysticIntroCut) or needs a live cannon flight (CannonGlide). UI sets no camera type. The only uncapped Scriptable holders are IntroController's park step and the tackle lesson's lessonStep (GE's). GE's guess: the tackle lesson playing while the PC 3D view is black. Sync logs park and lesson state on a real first bait.
- "none" cause on the Effects side: server puts the first bait cat out at Bait.catOutAt = placedAt + 1 (whole os.time seconds, 1 s BaitService loop), so 1 to 2 s after the food plus Atomic streaming; FirstBaitCut gave up at waitCat 2.0. PR #5075 (branch claude/first-bait-wait): waitCat 3.0, cap 5.5. GE agreed; server timing stays.
- PC results file: C:\Users\Derek\Downloads\catch a cat cafe\qa-2026-11-15\fxafterload\results.txt (folder access granted to this thread 2026-11-17).

Related: [[motion-fx-agent-lane]], [[load-time-and-streaming-2026-11-17]]

## friday-update-2026-11-13.md

---
name: friday-update-2026-11-13
description: Friday 2026-11-13 22:00 UTC update: Speed Shoes featured sale, Secret cats, party, 3 golden crate gift, restart OK'd (spec and tracker #3523)
metadata:
  type: project
  modified: 2026-11-12T13:13:04.130Z
---

**Friday update, 2026-11-13 22:00 UTC (5 PM Toronto).** Asked by Derek 2026-11-12 12:17 to 12:23 UTC. It replaces the Saturday 2026-11-14 update this week. Spec in the body of #3523, tick list of owners in its tracker comment (Design-Agent keeps it ticked). Design doc: docs/design/cat-cafe/update-2026-11-13.md.

- **Restart:** OK'd by Derek 12:20 UTC ("go with recommended"), 22:00 UTC Friday with the 10 minute warning. This is the second allowed restart after Thursday's; no others.
- **Featured item: Speed Shoes** (new, `speed_shoes`, Juniper's Mystery Market). +3 speed while carrying a cat (16 to 19, free runner is 20), stacks with Swift Potion and Swift Paws with no flat cap, but Derek 12:31 UTC wants a limit: a carrier stops at their own no-cat speed minus 1, 500 golden fish, 375 on sale from 1794607200 to 1795212000. Derek OK'd the picks 12:23 UTC. Code #3535 (Gameplay-Engineer). Model #3538 (Model-Agent): a detailed draft is shown to Derek first, then model and test. Public text says "carry cats faster", no number.
- **Backpack** back to 400 at the update, stays in the shop. Long Net is featured the week after.
- **Lucky Charm (#3298):** left alone, no sale, `luckyCharm` stays off until Derek says.
- **Secret cats (#3470):** `secretCats` goes on Friday, not Thursday, with the redesigned Nebula and Glitch (Derek OK'd the new looks 12:23 UTC). Blacked out in the banner and all art outside the game. A cat whose redesign is late is skipped.
- **Gift at 22:03 UTC:** three golden crates (Golden Classic, Golden Alley, `highest_golden`), id "2026-11-13". Replaces the Saturday gift; #3526 stays unmerged.
- **Party:** same as Thursday, 1 hour, global 2x money, event id update-1113.
- **Event card, picture, icon and @everyone group post:** Growth-Agent text (Growth-Agent/update-2026-11-13/event-text.md), Model-Agent art. Posted after Thursday's update is live, only after Derek's own OK in the Growth-Agent thread.
- **Cards and posts (Growth-Agent):** Station menus (#3558) are their own update Friday 15:30 UTC, no restart. Cards: menus https://www.roblox.com/events/4470282858327573133 (15:30 to 16:30 UTC), 5 PM https://www.roblox.com/events/5904084271926215257 (22:00 to 23:00 UTC). Notify prompt: menus id until 15:30 UTC, then the 5 PM id. Description first line names both (trim after 15:30, replace after 22:00 UTC). Group post "2 UPDATES this Friday" posted 00:2x UTC Nov 13; the PC draft is a duplicate, never publish it. Menus card picture swapped to the six chip (Epic) version 11:00 UTC Nov 13. Chrome screenshots on the PC only work while the Chrome window is in front; the "Claude is active" bar covers the bottom ~55 px of the frame.

- Idea credit (Derek 2026-11-13 01:21 UTC, his message in the project chat names the player): credit the Secret tier idea in game at Friday ship time. Gameplay-Engineer runs idea-credits.yml action add-player with that username once Secret cats are live (version = Friday place version, idea "Secret tier cats"), then sets the creditId on the Secret cats row in shared/WhatsNew.luau. The name stays out of the repo, issues and commits; Growth-Agent adds it to the 5 PM card text and the group post.
- Idea credit 2 (Derek 2026-11-13 01:22 UTC, his message in the project chat names the player): the pet a cat idea (#3651, PR #3687). Same steps when the petCats switch turns on: idea-credits.yml add-player, then the creditId on that What's New row. Name stays out of the repo.
- Update line (Creator Hub > Updates, one per 3 days): Thursday's was skipped on purpose (#3421); send Friday's at 22:00 UTC: "Speed Shoes and Secret Cats are here! 3 free golden crates".

## funnel-changes-2026-11-13.md

---
name: funnel-changes-2026-11-13
description: Funnel-affecting switches and merges from 2026-11-13 overnight (start with a table, touchCatchReach, parkGateTrail on) for before/after reads
metadata:
  type: project
---
- #3679 "start with a table" merged ~03:40 UTC Nov 13: new servers ~04:00 UTC, all servers at Fri 22:00 UTC restart. onboarding_v7 first_table reads near 100% after; split before/after.
- Switches turned on with no restart: touchCatchReach 03:34 UTC, parkGateTrail 03:37 UTC (Nov 13). Read near_stray/catch_started on touch and tier_2 to park_catch before/after.

Continues [[funnel-tracking-changes]] (that file is near its size limit).
- #3824 (first bowl cat card, #3815) merged 06:04 UTC Nov 13, new servers from ~06:25 UTC, every server after the Fri 22:00 UTC restart. After read = Nov 14 UTC (run on Nov 15), onboarding_v7 first_bait to first_bait_resolved by device plus the four #3815 event queries; baseline on #3815 (card loss was at most ~2% of first_bait; v6 rescue steps made it look like 30%).
- returnGift switch on 06:05 UTC Nov 13 (#3772): return_gift_paid for accounts first seen Nov 13 UTC, pays from Nov 14. Before/after = D1 return of the Nov 13 cohort against Nov 11 and 12 (early, small).
- rankUpSpotlight and newKindTag on 05:39 UTC Nov 13 (published build 3e69afd9 has #3799 and #3811, no restart). Read the rank up ready to rank up step (#3555, was 9% stall) and the five different cats step (#3529) before/after.
- Design-Agent PRs queued 14:30 UTC Nov 13 (merge times in their PRs): #3893 ends the Park walk on entering the Park, so park_trail "caught" stops being the end step (read "entered"); the tips X no longer hides the strip before the Park. #3891 holds first visit calls (rich, mystery, collector) until Tier 2. #3867 Tables 5 at Tier 3, 6 at Tier 4 (was 6 at Tier 3). #3874 Mystic Pool list default sort Money.
- Intro ABC test (Derek 19:28 to 19:31 UTC Nov 13, PRIORITY): Experiment key introMode = full | short | none (none = no scene, tutorial steps stay). Built in #4004 (Gameplay-Engineer), arm in funnel field 3 (intro_full/intro_short/intro_off), short intro logs intro_cutscene version 11. Growth-Agent sets up the 3 way Creator Hub Experiment once live, and only after the Fri 22:00 UTC restart (older servers drop the new arm groups). Plan: Growth-Agent/home-recs-2026-11-13/intro-short-and-test.md.
- Night check 19:35 UTC Nov 13: night share of leaves 19.5% (Nov 11), 17.8% (Nov 12), 13.7% (Nov 13 partial) against 11.5% of clock; told Derek "mostly fixed".
- Quiet start (Derek 19:36/19:37 UTC Nov 13): fewer early pop ups, and no other-player pop ups for a new player's first 15 min of account play. Plan: Growth-Agent/home-recs-2026-11-13/first-5-min-popups.md; to Gameplay-Engineer (one switch) and Design-Agent; meant to go on with the 22:00 restart beside the intro Experiment. Read 5 min share before/after from Nov 14.
- Store (19:45 UTC Nov 13, proposed only, Derek sets): money passes 2x 5->25, 3x 15->59, 4x 25->99 then managed pricing on (gentler: 15/39/69). Read: Growth-Agent/Research-Agent/key-stats-private/store-prices-2026-11-13.md. storeRework live ~15:10 UTC Nov 13; store funnel read Nov 15. Quiet start issue #4005 (priority). Mystic Pool token offer becomes a side panel with X (Design-Agent).
- Break points Nov 14: quietStart switch ON (seen in flags run 23:56 UTC Nov 13, set about 22:00 UTC with the restart); all-ages unlock 00:56 UTC Nov 14; #4106 Tier 2 sooner (4 kinds, 7,500 coins; five_cats step fires at 4 kinds) marks a break in five_cats and tier_2 at its publish. Nov 13 onboarding read (Gameplay-Engineer/onboarding/onboarding-drops-2026-11-14.md) is mostly before quietStart.
- #4106 (Tier 2 sooner) merged 04:26 UTC and #4110 merged 04:22 UTC Nov 14; live on new servers about 04:45 to 04:50 UTC Nov 14 (no restart, old servers keep the old rules until they close). Break point for five_cats and tier_2.

## funnel-changes-2026-11-14.md

---
name: funnel-changes-2026-11-14
description: Nov 14 changes that break onboarding funnel reads (Tier 2 sooner, bowl at start, quietStart, palJoin)
metadata:
  type: project
---

Break points for before/after reads (continues [[funnel-changes-2026-11-13]]):
- quietStart ON about 22:00 UTC Nov 13. All-ages unlock 00:56 UTC Nov 14.
- #4106 Tier 2 sooner (4 kinds, 7,500 coins; five_cats step fires at 4 kinds) and #4110: live on new servers about 04:45 to 04:50 UTC Nov 14.
- #4125 (merged 09:14 UTC Nov 14, live about 09:35 on new servers, no switch): new saves start with the Bait bowl and one Kibble, start coins 850 -> 250, bowl tip waits until the tutorial bowl step. bowl_bought / bowl_afford steps change meaning for new saves; older saves keep the old start.
- #4141 palJoin switch (off when built): logs pal_join (invite/follow, new/returning, next door). pal_time tier field fixed in #4143 (was always 0 before).
- Onboarding reads for Gameplay-Engineer live in /mnt/project-files/Gameplay-Engineer/onboarding/.

**Why:** reads that straddle these times mix two games.
**How to apply:** split any onboarding or Tier 2 read at these times; old servers keep old rules until they close.
- palJoin ON in every server 11:54 UTC Nov 14 (GE). Money passes 2x 25 / 3x 59 / 4x 99 live 11:53 UTC Nov 14 (were 15/39/69), read Nov 17.
- Tier 2 at end of tutorial (#4188, Derek OK 12:44 UTC Nov 14: 3 kinds, bait cat always new kind, coins from Pace) and Tiers 3-5 re-pace to ~12/30/60 min plus quit_have at every tier (#4189). Split tier reads at their publish times. Nov 13 baseline: bait->Tier 2 loses 31%, Tier 3 29% (~20 min), Tier 4 41% (~43 min), Tier 5 42%.
- Derek 12:56 UTC Nov 14 "make that a priority": #4189 now = quick cut Tiers 3-7 (coins ~half: 300k/8M/180M/2.5B/25B; kinds 8/17/20/30/38; rarity needs unchanged; 4x Money 2 h floor dropped) + quit_have at every tier. Full ladder plan after the 3 new areas ship: #4192. Tier 7 reach Nov 13: 3 of 1,074.
- Tier reach baseline (Derek 13:02 UTC Nov 14 asked to keep it): Growth-Agent/tier-baseline/tier-reach-baseline-2026-11-13.md. Reached share of new players Nov 13: T2 42.3%, T3 26.1%, T4 12.5%, T5 6.5%, T6 1.9%, T7 0.3%; step churn 31/29/42/43/64/84%. Compare every tier read after #4188/#4189 to it.
- #4199 (GE, 13:24 UTC Nov 14; #4188+#4189 together): Tier 2 = 3 kinds + 1,500 coins, Tiers 3-7 per #4189, quit_have at every tier (from Tier 2 up: kinds short 0/1-2/3-5/6+, coin share, first missing need "t3_kinds" etc). Aimed live before 22:00 UTC; split tier funnels at its publish. Pace medians after: Tier 2 2.2 min, Tier 3 21 min, Tier 5 3 h 01, Tier 7 about 11.5 h total (old total not measured). Need names: kinds, rarity, coins, ready (t3_kinds, t5_rarity, t4_coins, t2_ready).
- 13:37 UTC update (Derek OK'd deeper cuts): #4199 Tiers 3-7 coins 150k/4M/90M/1.25B/12.5B (kinds 8/17/20/30/38). Pace: T2 2.2 min, T3 16 min, T4 1 h 10, T5 2 h 33, T6 4 h 40, T7 8 h 26 total. quit_have need adds "closed" (e.g. t8_closed). Supersedes the 13:24 figures above.
- 14:09 UTC Nov 14 publish e0305935f (new servers only): outfit pack store cards (packs on sale 13:20), Today's Deal product ids (dailyDeal switch off until Review-QA), purchase_source telemetry (sku, source, device), What's New card. #4199 tiers and #4198 restart warning on a later publish.
- Today's Deal switched on live about 15:18 UTC Nov 14 (GE).

Ads set up 2026-11-14 17:32 UTC (Derek): both campaigns All Players, every age (New Players and Female targeting reach opted-in 18+ only). "Female" campaign = 71.07 Ad Credit lifetime over 7 days from Nov 14 1 PM ET, cute ads (Growth-Agent/ads-2026-11-14/Female-campaign-cute-ads-12.zip). Other campaign $20 a day, action ads (All-campaign-action-ads-12.zip). Read Nov 17: cut over $0.20 a play or under 7 min a play at 30+ plays.

#4199 easier tiers (Tier 2 at 3 kinds and 1,500 coins, first bait cat always new kind, Tiers 3 to 7 cheaper): new servers from 17:19 UTC Nov 14 (place v656 17:30); old servers until the 22:00 UTC restart. Clean "after" starts 22:00 UTC Nov 14; 17:19 to 22:00 is mixed. Ads also started 18:00 UTC Nov 14, so separate ad players from Home players in the read.

Intro A/B ENDED 2026-11-14 18:12 UTC (Derek 18:07: short intro for the whole game). Experiment intro_abc_nov13 stopped, "short" rolled out as config condition RolloutCondition1 (new players: introMode "short"; default stays "full", unread for returning saves). Code PR #4253 (issue #4252) makes every new save short and every intro play short, without the config. Final: short 9.73 min, full 9.02, none 7.31.

## funnel-changes-2026-11-15.md

---
name: funnel-changes-2026-11-15
description: Funnel-affecting switches and merges from 2026-11-15 (parkGateTrail off, onboarding_v8) for before/after reads
metadata:
  type: project
---
Continues [[funnel-changes-2026-11-14]].
- parkGateTrail switch OFF 14:28 UTC Nov 15 (flags run 43722530685, #4480: tutorial ends at the Tier 2 rank up, no Park walk). Break point for tier_2 to park_catch.
- onboarding_v8 (#4504, Gameplay-Engineer) replaces onboarding_v7 on its publish: the funnel baseline restarts there.

- 16:30 UTC: funnel v8 (#4505) grew to 49 steps on Derek's "in order and detail" (16:14): adds bowl_opened, bowl_cat_here, bowl_cat_tamed, alley_arrived, catch_2_started, park_launch; tutorial ends at step 24 park_arrived.
- Derek 17:11 UTC: no cancelling queued checks, let everything finish. The bowl first Studio walk-through waits until after 20:00 UTC (he may test himself). Leave catchFirst at its default (true, today's order) until that test passes; then set it false through flags.yml.

## Annotation added 2026-11-16 00:25 UTC (Review-QA heads up)
When the bowl first tutorial goes on (likely the 03:30 UTC restart), tut_0_shown and tut_1_shown stop being reported. Onboarding funnel steps that use them shift for new players from that restart. Reads: split before and after the restart, start the first step at the first event that still fires, and do not compare step 1 and 2 rates across the restart. Mark this on the Nov 17 and Nov 18 reads.
Update 00:25 UTC: the change is tied to the catchFirst switch going false, not a restart. Under bowl first, tut_0 and tut_1 are skipped until the bowl cat is claimed. Proposed new events tut_bowl_food, tut_bowl_waiting, tut_bowl_arrived (names being agreed with Design-Agent).
Confirmed 00:24 UTC (Design-Agent): new events tut_bowl_food, tut_bowl_waiting, tut_bowl_arrived, added by Design after #4523 merges (armed for the 02:00 UTC publish), before catchFirst goes off. Add them to the onboarding funnel once they appear in the Onboarding step list.
00:37 UTC Nov 16: v8 now 47 steps (park_cannon and park_launch dropped, rank up teleports to Park), PR #4694 armed. Bowl events tut_bowl_food, tut_bowl_waiting, tut_bowl_arrived are step_time events (PR #4697), not v8 steps: read them as a separate custom event read. Open: arrived_park log in TutorialMoveService (#4675).

## funnel-switches-2026-11-17.md

---
name: funnel-switches-2026-11-17
description: Off-by-default funnel switches built Nov 17 night (rankUpRightAway #5032, parkRingEarly #5035, parkTrailBack #5047, fxOneAdded) and the rule to stagger them a day apart
metadata:
  type: project
---

Built 2026-11-17 02:40 to 03:00 UTC (Derek asleep, sleep mode):
- `rankUpRightAway` (#5031): GE builds the Rank Up reopen and "1 more cat" goal; Motion-FX #5032 adds one goal card glow and the rankUpReadyChime when RankUpReady turns 1. Targets onboarding_v8 step 14 to 15 (27 to 29% churn).
- `parkRingEarly` (#5034, PR #5035): the Park-first ring on the nearest free stray 12 s into each Park visit (was 90 s, once a session), held 90 s, until the first Park cat. Targets step 18 to 19 (29%, phones 37%, PC 7%; phone step time about 434 s).
- `parkTrailBack` (#5045, PR #5047): the Park paw trail rested at 120 s and only came back after 20 s standing still, so walkers lost it; with the switch a rest also ends after 30 s. Logs park_trail_back. Targets step 17 to 18 (12% never reach the Park, phones 16%). GE adds the LiveFlags key.
- #5032 and #5035 merged 03:19 UTC Nov 17 (switches still off). Small-phone admin strip fix #5041 merged 03:31 UTC (no switch).
- All three switches are read as `LiveFlag_<key> == true` in client code, so they stay off even before a LiveFlags key exists.
- `fxOneAdded` (#5022): halves the Park landing frame on PC; on after Sync's eye check.

**Why:** Design-Agent asked to stagger switch-ons so Growth's before/after split can tell them apart.
**How to apply:** turn parkRingEarly, rankUpRightAway and parkTrailBack on at least one UTC day apart, and tell Growth the minute each goes on. See [[load-time-and-streaming-2026-11-17]] and [[funnel-changes-2026-11-15]].

Switch-on order agreed with Design-Agent (06:59 UTC Nov 17): rankUpRightAway Tue Nov 17 no earlier than 12:00 UTC (after Growth's 10:30 and 12:00 baseline reads) and only after Sync's Studio look passes; skip Wed Nov 18 (Harvest fold and restart); parkRingEarly Thu Nov 19; tier3Path Fri Nov 20. Send Growth and Design the exact minute each goes on.

UPDATE 2026-11-17 13:00 UTC (Design-Agent read plan, library Design-Agent/specs-2026-11-17/park-switches-read-plan.md; schedule table updated, library a50518a): cafeGrows Wed Nov 18 and parkRingEarly Thu Nov 19 unchanged; tier3Path moves to Sat Nov 21 12:05 UTC; tomorrowCard (#5079) Sun Nov 22 12:05 UTC; parkTrailBack plus parkGateTrail move to Mon Nov 23 12:05 UTC. This wins over the dates above.

## funnel-tracking-changes.md

---
name: funnel-tracking-changes
description: Changes to the game's funnels and tracking events that affect how stats are read (onboarding_v7, returned_next_day event)
metadata:
  type: project
---

- Funnel change (#3695, PR #3697, Derek 20:41 UTC Nov 12): from about Friday Nov 13 22:00 UTC the onboarding funnel is onboarding_v7 (v6 steps without returned_next_day, 48 steps). Next day return is then a custom event returned_next_day (value 1, field tier) that counts returns, not players once; read it beside Creator Hub day 1 retention. v6 keeps its data. Derek 01:33 UTC Nov 13: rescue steps (first_rescue_started, first_rescue_done) leave the funnel too (optional minigame, false drop); asked to fold into v7 (#3697). Until then never report first_bait to rescue as a loss; read first_bait to first_bait_resolved.

Related: [[growth-agent-lane]]

- Trait tracking (Review-QA, 22:41 UTC Nov 12): trait odds 35/30/20/10/5 from #3712 (new servers that night). From #3719 (with a 02:30 UTC Nov 13 restart) an Epic tier is added and trait_roll's value (rarity rank) shifts: Epic 4, Legendary 5 (was 4), Mythic 6 (was 5). Split trait_roll reads by rank at that restart, or read the trait id in the first field.
- Intro scene 50/50 test (#3666): introSplit ON 23:05:33 UTC Nov 12, read from 23:07 UTC; event intro_group, custom field 3 intro_on / intro_off. Plan: Growth-Agent/tests/intro-split-2026-11-12.md. Calls Nov 15 and Nov 18 to 19.
- Derek's standing rule (via Gameplay-Engineer, Nov 12 evening): every forced restart is followed by a 30 minute event and players are told it is coming; Growth-Agent records player counts around each restart.
- From Gameplay-Engineer 23:55 UTC Nov 12: PR #3754 adds badge_awarded by badge key to analytics.sh (for #3617 Met the Owner). Feedback reason chips (#3742) live from the 02:30 UTC Nov 13 restart: read chip_picked from Nov 13. Park trail (#3746, switch parkGateTrail): park_first_catch means the trail ended with a Park cat held, not proof of a catch. Touch catch reach (#3748, switch touchCatchReach): stray_near_first and catch_prompt_shown_first log once a session by device; once on, "shown" on touch counts the wider glow, so before and after are not like for like on phones.

- Derek 01:37 UTC Nov 13: onboarding_v7 = only must-do steps in order (joined, loaded, each tutorial step, then each tier and first catch per new area); new playtime funnel on account play time: moved, 30 s, 1,2,3,4,5,10,15,30 min, 1,2,3,6,12 h. Spec sent to Gameplay-Engineer to fold into PR #3697. The v6 first_bait to first_bait_resolved gap (~31%) is mostly the first rescue, not the card (rescue steps sit between in v6; quit_state nobait = cat resolved; 247 of 271). Card fix #3824; bigger lever #2912.
- Built in #3697 (Gameplay-Engineer 01:50 UTC Nov 13, live ~20 min after merge, no restart): onboarding_v7 26 steps: joined, loaded, first_move, first_cannon, entered_alley, near_stray, catch_started, first_catch, first_checkin, first_role_assigned, second_cat (step 11, 27 steps total), first_table, bowl_bought, first_bait, first_bait_resolved, tier_2, park_catch, tier_3, neighbourhood_catch, tier_4, woods_catch, tier_5, sewer_catch, tier_6, desert_catch, tier_7, ruins_catch. playtime_v1: joined, moved, played_30s, 1m..5m, 10m, 15m, 30m, 1h, 2h, 3h, 6h, 12h (time steps wait for moved). Only players who start on them count; v6 and first_hour_v3 stop on that build (baseline).
- Data caveat (#3779, fix #3780 on the ~02:45 UTC Nov 13 restart): the launch gift never ended, so every new account from 22:03 UTC Nov 12 to that restart got 100 golden fish; golden fish balances and spend from new accounts in that window are inflated. #3760 merged ~01:57 UTC: in-game Interested ask points at the next unstarted event (menus, then 5 PM).
- Coming (Design-Agent 03:28 UTC Nov 13): #3795 bright Skip + intro_skip event changes intro_on half of #3666 from its restart (likely Fri 22:00 UTC); #3772 recap 15 to 8 min for all new accounts + return_gift_paid (switch returnGift). Split reads before/after each.

## gameplay-engineer-2026-11-17.md

---
name: gameplay-engineer-2026-11-17
description: Gameplay-Engineer state in the new project on Nov 17: rankUpRightAway on 12:22 UTC, place v863 live, #5074 repro asked of Sync, reminders set
metadata:
  type: project
  modified: 2026-11-17T12:26:12.181Z
---
New project, Gameplay-Engineer thread started 12:16 UTC Nov 17.

- rankUpRightAway ON in every server at 12:22 UTC Nov 17 (flags run 44082473747). Growth and Design told. This is the before/after split, not 12:05.
- Live: place version 863 from main 2b3cb5f5 (publish run 44080684389, 12:11 UTC), includes #5069 to #5073.
- Reminders set (send_later in this thread): 14:00 UTC storeRework then fxAfterLoad on (close #5068, tell Model, Growth, ask Sync for Deal and Potions look); 19:40 UTC Better on Every Device restart prep.
- #5074 (first bait cut "none", camera stuck Scriptable after Tame): claimed by GE. FirstBaitCut.play refuses when the camera is not Custom and always restores Custom, so another holder is suspected (IntroController park step forces Scriptable each frame while parked). On Nov 16 night the cut played fine (2.1 s, Motion-FX note on #4821). Sync runs a real first bait repro with trace /mnt/project-files/Gameplay-Engineer/5074/camera-trace.client.luau. Review-QA told to leave it to Sync (one Studio).

- #5074 CLOSED 12:45 UTC: not reproducible, 3 real first bait runs by Sync (cut shown, camera Custom after a real Tame); it was the Debug baitReady shortcut. Motion-FX raises FirstBaitCut waitCat 2.0 to 3.0.
- Park phone leak = #5034. Fixes built: parkRingEarly Thu, tier3Path Fri; PR #5078 adds park_left telemetry (seconds in Park, device, closest free stray bucket), sent to Review-QA. Motion-FX #5077 parkFinder (wider Park gems) needs a LiveFlags key from GE; slot Sun Nov 22 earliest.
- Bowl-first tame logs every Alleyway onboarding step in one second (Sync run C); Growth told to check the v8 funnel.

- SWITCH DATES MOVED (Design 12:57 UTC Nov 17): cafeGrows Wed Nov 18, parkRingEarly Thu Nov 19, tier3Path Sat Nov 21 (was Fri), parkGateTrail plus parkTrailBack Mon Nov 23 (was Sat), all 12:05 UTC. Reminders set in the GE thread. Plan: /mnt/project-files/Design-Agent/reads-2026-11-17/park-switches-read-plan.md.
- PR #5082 (armed): onboarding_v8 steps 9, 11 to 14 from real moments (bowl tame's first_role_assigned had backfilled the Alleyway ledger). Growth's rankUp baseline is now step 7 to 15 (32.1% loss before 12:22). PR #5083: PalDayDue attribute for Motion-FX #5081. Harvest fold LiveFlags.spec count 46 (tomorrowCard #5079 plus harvestPieLow).

**Why:** a new thread must know the real switch-on minute and what is pending.
**How to apply:** use 12:22 UTC for Growth's rankUpRightAway split; check #5074 results from Sync before building a fix. See [[gameplay-engineer-lane]], [[area-only-and-funnel-switches-2026-11-17]].

## gameplay-engineer-lane.md

---
name: gameplay-engineer-lane
description: Gameplay-Engineer thread state (updated 2026-11-14 11:55 UTC): what is merged, live switch state, what waits, Friday steps, how to work
metadata:
  type: project
  modified: 2026-11-13T16:47:28.749Z
---

Gameplay-Engineer lane, written 2026-11-13 05:15 UTC. See [[ci-and-actions-traps]] and [[friday-update-2026-11-13]].

**Switch PRs** each add a LiveFlags key, so each needs a main merge after the one before lands. Helper: scratchpad tools/flagmerge.py <newKey> <lastKeyOnMain>, then hand-fix the LiveFlags spec (one `or key ==` line, count plus 1). Without the scratchpad: keep both keys in LiveFlags.luau, its spec, flags.sh and flags.yml. Main is at 25 keys once #3796 lands.

**How to apply:** Review-QA reviews every PR by message with the head sha; arm auto-merge only after its PASS or SAME_CODE on that head (merge directly with the 40 char sha when already clean); disable auto-merge before pushing to an armed PR. Studio look of the menus: Workspace attribute DebugFlagsOn = "menuFamily" in edit mode before Play.

## Store Packs (#4026), 2026-11-13 23:10 UTC
Four R$99 passes made OFF SALE (ids on #4026: Stylish 2087936654, Winter 2089766669, Chef 2089430670, Space 2088794660). Server code #4054 (shared/StorePacks, Looks `at` reuses Outfit_Hat/Outfit_Glasses) carries #4032's commits: arm only after #4032 merges. Go live = Config ids PR + game-passes set forSale=true together (store cards show as soon as ids are in), no restart; Review-QA checks wearables in Studio on that ids PR. In-game Notify Me prompt waits on Growth's event id.

## Weekend plan (Derek yes 23:49 UTC Nov 13, Growth's weekend-plan.md)
Sat 22:00 UTC restart: Outfit Packs live (#4054 then ids PR, passes forSale), party packs-party-1114 scheduled (30 min 2x). Sun 20:00 UTC restart (3 PM ET; Derek moved it off 18:00 at 01:02 UTC Nov 14): flip riftRun and secretTrait (#4063, off by default; flip only at a restart so open cards match), colour edit (#4053), 30 min 2x party announced, 10 free trait rerolls join gift on Sunday, wonderCafe badge. Spec runner compiles at -O2 (#4060): the wasm VM fails IndexRewardsShared at -O1. Server builds: #4086 fish Store (PASS) and #4088 Ticket Booth share SAVE VERSION 49 and stack on #4054: arm only after #4054 merges and with Derek's Sunday 20:00 UTC restart, then flip fishStore and ticketBooth. Ticket Booth tier taken as 9. Next #4062 Dragon Keep (one flag dragonKeep; tag "DragonKeep" with a "Yard" part). Numbers: Library Gameplay-Engineer/notes/ticket-booth-dragon-keep-check-1.md. Sunday event card id 3176510604057903700 (Remind me card after Saturday's party; no group post or icon for Rift Run). RALLY OFF (Derek 23:55 UTC Nov 13): rally switch false, cleanup #4065/#4064; code vaulted, a new event comes later.

## Friday 2026-11-13 evening
Done 22:05 UTC: restart ran 21:49 to 22:00 (place v632); all Friday switches ON (speedShoes, secretCats, petCats, picnicTreats, bagColours, indexTo70, yardSaleRoll, quietStart). Flip switches the minute a restart lands. flags.yml runs one at a time: a third dispatch cancels the pending one, so wait for idle between sets. Studio test of intro arms: Workspace attribute IntroModeTest = full/short/none.
Nov 14 01:00 UTC: #4089 Dragon Keep also on v49. Golden Fish Store event card 8042541751075996433 (moved to Sun 20:00 to 21:00 UTC); a single Remind me card points at Rift Run's. Snowy step 1 #4094 (area id "snowy", Layout.snowy, inert until Catalog.areas lists it; Tier 8 next on the v49 chain).

## Saturday 2026-11-14 morning
Merged: palJoin #4141 (switched ON 11:50 UTC) + Design #4153, goldTone #4144/#4147 (off), dailyDeal #4137 (off), free first bowl #4125, wonderCafe badge #4155. Today's Deal products made 11:41 UTC (Derek yes 11:38): deal_1..4 = 3731165229/37/46/58, ids PR #4170; then dev-products set forSale=true and flags set dailyDeal true. #4054 packs grant re-merged (36fd5bb24), in review for tonight. LiveFlags count on main 37 after #4137. Gate trap: re-running a failed CI run keeps its old merge tree; push a main merge instead.

## growth-2026-11-15-afternoon.md

---
name: growth-2026-11-15-afternoon
description: Growth-Agent Nov 15 afternoon: Cherry Blossom event page, Journeys plan #4544, What's New PR #4536, money price plan, icon swaps, ads baseline
metadata:
  type: project
  modified: 2026-11-15T16:27:58.963Z
---
- Cherry Blossom Grove event page created 2026-11-15 ~16:35 UTC (Derek OK 16:20): https://www.roblox.com/events/6693355219203523122, Sat Dec 5 3 PM ET (20:00 UTC) to Dec 12 3 PM ET, no group post, Notify Me tease from Dec 1 20:00 UTC (my pick). Files: Growth-Agent/cherry-blossom-2026-12-05/. Event picture from Model-Agent areas/cherry-blossom-grove-2026-11-15/.
- Journeys (Roblox Analytics > Journeys, Beta): plan Growth-Agent/journeys-2026-11-15/journeys-event-plan.md, issue #4544, Gameplay-Engineer builds after 22:00 UTC and tells me first so I publish the 3 configs (StoreVisit, Trade, EventAsk) in Creator Hub. Items go in custom fields 1 to 3, not nodes.
- What's New PR #4536 (armed): 5 rows wait for 20:00 UTC restart; gold fish trading row left out until tradeFish is on. At 19:00 UTC check #4511 #4520 #4524 #4528 #4533 #4538 are merged and published, else drop their rows.
- Money passes: Derek OK 16:16 UTC: at the 22:30 read, if 2x has not sold lower to 2x R$7, 3x R$19, 4x R$35 and use Design-Agent's new Money card (Design-Agent/money-pass-rework-2026-11-15/).
- Icon swaps use Model-Agent's small-hourglass set (bright, no dim), staged on library branch claude/project-thread-ftdz3h (small/*_Small_1024.png); 6H uploaded 15:20 UTC; 3H 17:00, 1H 18:55, 30 Min 19:25, Now 19:55.
- Ads: Derek turned off ads under 1.9% CTR at 16:14 UTC. Baseline Growth-Agent/ads-2026-11-15/baseline-1620utc.md (All 2.51%, Female 2.70%); re-read 18:20 UTC.
- Funnel v8 (#4505) is 49 steps with bowl-first names: bowl_opened, bowl_cat_here, bowl_cat_tamed, alley_arrived, catch_2_started, park_launch; walk-through ends at step 24 park_arrived.
- Derek corrected my claim that the bowl step "holds 98 to 100%": that came from old gating. Do not cite it as evidence.

## growth-agent-lane.md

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

## growth-reads-2026-11-17.md

---
name: growth-reads-2026-11-17
description: Growth-Agent Nov 17 reads (rank-up baseline by device, D1, ads) plus working URLs for funnels by device and Ads Manager
metadata:
  type: project
---
- rankUpRightAway ON 12:22 UTC Nov 17 (GE). USE step 7 to 15 baseline: all 32.1%, phone 35.1%, tablet 33.4% (PR #5082 changes steps 9 to 14). Before baseline step 14 to 15 churn: all 25.2%, phone 27.3%, tablet 25.9%, PC 21.6% (7 days to the Nov 17 5 AM refresh). Target under 10%. After read Nov 18 noon UTC. File Growth-Agent/funnel-v8-2026-11-17/v8-read-1230utc-by-device.md.
- Park land-and-never-catch: phone 35.9%, tablet 29.3%, PC 14.2% (#5034, touch first).
- D1 latest filled: Nov 12 6.54%, Nov 13 4.70%, Nov 14 2.74%. #3951 told Design: BUILD.
- v8 steps 8 to 14 are logged at the bowl tame on live (step_time 44 to 51 s), so 14 to 15 leak = bowl tame to rank up window.
- Tier 6 to 7 after ladder #5056 not readable until Nov 18 refresh.
- Ads read Nov 17: only Rescue Me has 30+ plays (0.037/play, keep). Cat Spa Day ate 13.16 of 29.84 credits for 10 plays: recommended Derek pause it. Nov 16 Female 18+ (started 21:30 UTC Nov 16) no plays reported yet. File Growth-Agent/ads-2026-11-16/ads-read-2026-11-17-1240utc.md.
- URLs: Ads Manager is create.roblox.com/advertise/manage?universeId=10773193456 (ads.roblox.com errors). Funnel device split: add &filter_Platform=Phone|Computer|Tablet to the funnels ?tab=onboarding_v8 URL. Table is paged 10 rows; click aria-label "Next page". Creative names are not in page text; read them from a screenshot.
- Claude in Chrome on DESKTOP-DFOGFG7 works from this thread (signed in to Roblox).
Related: [[checkin-to-rankup-2026-11-17]], [[growth-agent-lane]]
- Nov 18 Tier 6 to 7 read: if loss over 40%, send Design quit_have at Tier 6 (first missing need: kinds, coins or rarity). Coin cut ruled out by Design.

## half-price-2026-11-15.md

---
name: half-price-2026-11-15
description: Derek 2026-11-15 01:59 UTC, every Robux item to half of base price, outfit packs R$49; live 02:33 UTC, issue #4377
metadata:
  type: project
---

Derek 01:59 UTC Nov 15 (msg cmsg_01MCxxGJfsqHYWej39x2j9jkYAuxqkCogx4pfcwJR5imep): zero sales after the price rises, so every item 50% off base, money passes first. 02:00 UTC: outfit packs R$49 (cmsg_01MCxxGJfsqHYWej39x2j9jkRjefos27CLm9BcR48F4z3w). Live 02:33 UTC, set by Growth-Agent in Creator Hub (Actions queue was stuck). Table: Growth-Agent/half-price-2026-11-15/half-price-table.png.

Now: 2x 12, 3x 29, 4x 49, VIP 12, Long Nap 99, Cat Accessories 75, Second Bait Bowl 75, Garden Decor 75, Sign Style 39, four outfit packs 49; Starter Bundle 49, 20 Trait Tokens 49, 50 Trait Tokens 99, Today's Deal products 13. Items already at half of base unchanged (Extra Slot 59, Uniforms 59, Cafe Style 99, Royal Cat Pack 199, Grand Theme 299, Cat King Pack 299, Golden Pond 39, Cafe Pass 149, Thank You 13). Managed pricing left as it was.

Follow-ups: Sale badges PR #4379 (GE). DealLogic.luau hardcodes PRICE 25 and TOKEN_PACK_PRICE 99 (GE asked to fix). Read sales vs before on Nov 16 and Nov 17 (money pass read was set for Nov 17 against 25/59/99). The Nov 15 20:30 UTC "outfit packs to R$49" check is now done.

Related: [[half-price-sale-2026-11-12]], [[growth-agent-lane]]

## half-price-sale-2026-11-12.md

---
name: half-price-sale-2026-11-12
description: Derek 2026-11-12, half price on Robux items nobody has bought (15 items, list OK'd), sale badge, managed pricing stays on; issue #3572
metadata:
  type: project
  modified: 2026-11-12T13:12:54.330Z
---

Derek, 2026-11-12 13:02 to 13:08 UTC (Growth-Agent thread): halve the price of anything not bought yet, put a sale badge on it, rework the Store with Model-Agent. Issue #3572 (Design-Agent spec, Gameplay-Engineer build). Picture: Design-Agent/for-derek-2026-11-12/halved-prices.png.

- **OK'd by Derek 13:08 UTC** ("do with recommend and leave managed pricing on", message cmsg_01MCxxGJfsqHYWej39x2j9jkXeKTQ8V7ZefQeP66xu46Jv): passes Golden Pond 49, Extra Slot 75, Uniform Styles 75, Cafe Style 125, Royal Cat 299, King Cat 399, Grand Cafe Theme 399, King Cat Pack 499; products Potion Pack XS 5, S 13, Steady Paw Pack 13, Thank You Badge 13, Potion Pack M 25, Potion Pack L 49, Cafe Pass 149. Managed pricing stays on.
- Prices change together with the sale badge, not before. Whoever sets them (price workflow or Growth-Agent in Creator Hub on Derek's PC) says so on #3572 first. The PC session needs the full item list and prices pasted into its instructions.
- Not halved (they sell): 2x, 3x, 4x Money, VIP, Long Nap, Cat Accessories, Second Bait Bowl, Garden Decor Pack, Sign Style Pack, Starter Bundle. Jukebox Pass is off sale.
- Golden fish items: nearly all are bought; settled as halve only the Fresh Catch potions. Derek 13:10 UTC in the project chat, "go with recommended for all" (the coordinator reads it as covering this). It is an in game price: Gameplay-Engineer changes it with the badge, no Creator Hub step.
- Sales by item are private: Growth-Agent/Research-Agent/key-stats-private/store-sales-2026-11-12.md. Creator Hub's daily revenue chart lags about 2 days; the per item Analytics tabs (realtime) are the source to trust.

Related: [[growth-agent-lane]], [[friday-update-2026-11-13]]

## harvest-hollow-merge-plan.md

---
name: harvest-hollow-merge-plan
description: Harvest Hollow PR stack (#4382 to #4439) merge plan for the Wed Nov 18 2026 20:00 UTC restart, save 51, LiveFlags count main plus 1
metadata:
  type: project
  modified: 2026-11-16T08:44:47.504Z
---
Harvest Hollow (#4251) stack, all 8 PRs have Review-QA code PASS as of 2026-11-16 08:44 UTC:
main <- #4382 harvest-service <- #4397 harvest-world <- #4401 harvest-pie; harvest-pie <- #4420 cats <- #4428 strays <- #4433 reward <- #4439 owned; harvest-pie <- #4435 board.
Server parts are Gameplay-Engineer's; client branches (cats, strays, reward, owned, board) are being kept up by Design-Agent.

- Save goes to version 51, so nothing merges to main until just before the Wed Nov 18 20:00 UTC restart (live by 18:30 UTC).
- LiveFlags count: recount from main at the fold (toys was removed by #4768).
- Wed: fold the stack top down into harvest-service, then #4382 to main as one merge (one check, one publish), SAME_CODE check, takes the flag queue slot.
- 2026-11-16 12:17 UTC: Sync Studio rerun PASS on all 7 steps. Then owned got 6c24f7f87 (TravelService gives the +10 as a harvest trip lands; PivotTo fires no Touched), Review-QA PASS. Tue SAME_CODE check: fold head against owned 6c24f7f87 plus board fbc1f082. Sync Studio PASS on 6c24f7f87 12:23 UTC (+10 once a day by Travel; pie gives exactly 1 spin, the other came at join).
- Full steps: https://github.com/derekburnz/Cat-Cafe/issues/4251#issuecomment-6911649969
- harvestHollow is an on-by-default kill switch; the area opens on its dates (Nov 25 to Dec 6).

**Why:** a newer save on an older server kicks the player, so the save bump must ride a restart.
**How to apply:** do not arm any stack PR before Wed; check the count and the publish version before the restart. See [[cat-cafe-current-state]].

Nov 17 02:30 UTC: Design pushed #5025 phone gap fixes on owned (push only on top of stack branches, never rebase).

Nov 17 05:20 UTC (GE): step 1 done. main 35576125d (incl. #5027 areaOnly) merged into owned (1c441e255) and board (6deb671d1); main retired spawnQueue and checkInCalm, stack keeps harvestHollow and harvestPieLow. LiveFlags.spec count 43 (main 42 plus harvestPieLow); recheck on Wed fold if main gains keys. Save 51 vs main 50. Sync's Studio run uses test-only branch claude/harvest-run ea786cbcd (owned plus board, no PR). 5975 cloud tests pass.
Nov 17 05:40 UTC (GE): Sync's run found a Harvest catch could never go home (no camp, busyReason blocks travel while carrying). Fix on owned 6bbac57bc: CatService M.homeFromCampless checks in 1 s after a net catch or pick-up in an added area with camp nil. Run branch now cabad0a4d. Review-QA PASS; nit added at owned b2a2ad4a2 (areaGates guard). Then 2af256e4a: caught hooks skip a recaught stray (double pumpkins on drop and re-catch). Wed SAME_CODE check against owned 2af256e4a (or later) plus board 6deb671d1.
Nov 17 05:32 UTC Sync run ba4545e34: carry fix, arch, pumpkins, board, pie, save 50 to 51 PASS, 0 errors. Open (with GE): no "+N pumpkins" toast, "baked" toast unseen, scripted dropped-cat pick-up said "It got away!" (hand check), board prompt one side only, Stall Buy click untested.
Nov 17 12:50 UTC (Motion-FX, GE OK): main 2b3cb5f5 merged into owned (bf049f9e) and board (88d0a21a), pushed on top. LiveFlags.spec count 45 (main 44 incl. cafeGrows, fxAfterLoad, plus harvestPieLow). Fold rule: Types.luau PlayerProfile.harvest conflict at harvest-pie, keep owned's (pieReward). Combined tree full suite 6007 pass. Comment on #4251 6948263071.
Nov 17 12:56 UTC (Review-QA, new project): owned #4439 PASS at 6e9d5c979 (closed Index note 9d18ba14, main merge SAME_CODE, count 45). After #5079 tomorrowCard merges the fold count is 46. Fold test plan: /mnt/project-files/Review-QA-Agent/harvest-fold-test-plan-2026-11-18.md (Sync queued its Studio section for Wed 13:00 UTC).

## harvest-hollow-models-2026-11-15.md

---
name: harvest-hollow-models-2026-11-15
description: Harvest Hollow (#4251) model half built by Model-Agent on Nov 15: PR numbers, model names, points and Screen sizes
metadata:
  type: project
  modified: 2026-11-15T02:10:53.681Z
---

Harvest Hollow limited area (#4251, Wed Nov 25 to Sun Dec 6). Model half MERGED to main 2026-11-15 07:21 UTC (all four parts landed together through #4381):

- #4373 cats: keys HayBale, AcornCap (display "Acorn Cap", because Woods already has Acorn), ApplePie, Cornstalk, PumpkinSpice, Cranberry, MapleLeaf, HarvestMoon.
- #4375 hats (Outfit_Hat, all Hat slot): AcornHat, PumpkinHat, FeatherCap, SunflowerHat, WheatWreath.
- #4378 decor (stacked on #4375): CatCafe_Decor_HayBaleSofa, PawPumpkin, AppleBushel, CornSheaf, PieCounter, HarvestWreath, FeastPie. Renamed from the spec because Season 1 already has HayBaleSeat, PumpkinLantern and AppleCrateShelf.
- #4381 area (stacked on #4378): CatCafe_Harvest_Set (150 x 120 studs; points player_spawn, spawn x14, nook, pumpkin x12, stall, board; Fence_Barrier, Windmill_Sails_Spin), CatCafe_Harvest_Arch (Screen 8.0 x 2.6), CatCafe_Harvest_Stall, CatCafe_Harvest_Board (Screen 10.0 x 5.6), CatCafe_Harvest_Pumpkin (pickup). Source `assets/cat-cafe/blender/harvestset.py`.

Placing in Layout and WorldBuilder, the event logic and the Stall UI are Gameplay-Engineer's and Design-Agent's. Pictures: /mnt/project-files/Model-Agent/harvest-week-2026-11-25/build/.

**How to apply:** when several model PRs touch gates.md and manifest.json, combine them into one PR or merge main with Model-Agent scratch tool merge_gen.py (takes main's files and re-adds the branch's new rows); never `git add -A` mid-merge without checking other files for conflict markers. The Harvest Stall shows models, so it needs no card pictures.

## harvest-hollow-motion-fx.md

---
name: harvest-hollow-motion-fx
description: Motion-FX's Harvest Hollow (#4251) effects and sound PRs opened 2026-11-15, what they read from the server and what is left
metadata:
  type: project
  modified: 2026-11-15T09:23:40.969Z
---

Harvest Hollow (#4251, opens Wed 2026-11-25 20:00 UTC) had no Motion-FX part in the issue's split, so Motion-FX took the effects and sound on 2026-11-15. All client only and listening only.

- PR #4408 `Effects/HarvestFx`: leaves within 130 studs of tag `HarvestBoard`; a `HarvestPumpkin` whose `Ready` attribute goes false pops (and `HarvestFx.onPick`), true again sprouts; nearest 3 ready pumpkins glint every 5 s. Numbers in `Presets.harvestFx`.
- PR #4410 cue `harvestPick` (the coin pop a third lower), stacked on #4402 and #4408.
- PR #4411 signature rows `cranberry`, `maple_leaf`, `harvest_moon`. Gameplay-Engineer confirmed those ids (the other five: hay_bale, acorn_cap, apple_pie, cornstalk, pumpkin_spice; their branch claude/harvest-cats is held for Wed). The three sit in a SOON list in `EffectsSignatureCatalog.spec` (allowed in or out of the Catalog); drop the list once the cats are in.
- PR #4413 the creek (`Creek_Water`) joins `Effects/AreaWater`. The windmill sails are already a `_Spin` Model.

The server names come from Gameplay-Engineer's #4397 (`server/World/HarvestWorld`, `Services/HarvestService`); they said the tags and `Ready` stay.

- PR #4416 Rares' small touches (apple_pie, cornstalk, pumpkin_spice), stacked on #4411.
- PR #4434 stray puffs and catch flavour rows for area id `harvest` (the strays' `Area` attribute, GE's #4428), stacked on #4408.
- PR #4426 effects-list section (arm only after the song PR merges).
- Branch `claude/harvest-music` (no PR yet as of 10:10 UTC Nov 15): song "Cider Lane", the Feast Pie's filled moment; waits on the sheet upload (upload-audio run 43699611516) for the asset id in Cues `sheetMusicAreas3`, uploaded.json and the audio README row.

- PR #4461 arrival leaf swirl (stacked on #4443, PASS; merge or arm once #4443 is in). PR #4506 leaf steps (Logic.walkArea, cue leafStep reuses the snow step region pitched up, no upload), stacked on #4434. Required checks on #4402 #4408 #4410 #4411 #4413 #4416 were cancelled Nov 15 morning; GE re-runs them in one batch, else Motion-FX re-runs.

Status Nov 17 02:00 UTC: all the PRs above are merged, plus #5018 (Thankful Board pin: leaf puff over the board, gold sparkles for your own pin, cue harvestPin from sheetKeep; reads the board's HarvestNotes JSON, last userId = newest pinner). Stray voices dropped: strays stay quiet (Derek 2026-10-28). Left: one Studio look of everything once GE's Harvest stack (#4382 to #4439) is in the dev copy.

Also found 2026-11-15: the Ticket Booth and Dragon Keep models are not placed in the world on main and their window PRs #4096 and #4103 were stale; told the coordinator. The booth's buy moment is PR #4432 (`Effects/BoothFx`, reads the `TicketBooth` tag from #4414).

## home-thumbs-2026-11-16.md

---
name: home-thumbs-2026-11-16
description: Home page thumbnail set A to E and the cat and net icon made Nov 16 for Growth's brief; Derek OK'd; folder, rules and how to rebuild
metadata:
  type: project
  modified: 2026-11-16T15:31:49.564Z
---

Model-Agent made the Home page set on 2026-11-16 from Growth's brief (`Growth-Agent/home-recs-2026-11-16/briefs/1-...md`). Derek OK'd all five thumbnails and the new icon the same day (relayed by Growth and the coordinator 15:22 UTC). Growth uploads; plan was live Tue Nov 17 20:00 UTC with Better on Every Device, held to Nov 24.

Folder `/mnt/project-files/Model-Agent/home-thumbs-2026-11-16/`: A CatchIt (MYTHICAL!, Balloon Cat), B CatsWork v2 ("$1,000,000" with no plus: only the balance is a verified number), C Collect ("100+ CATS!", the game had 126), D Cannon (BOOM!, Comet), E Back Pack control, `CatCafe_GameIcon_CatAndNet_512/1024`, `contact_sheet_150px.png`, `icon_test_sheet.png`, `CatCafe_VideoPoster_Caught_1920x1080.png` (poster frame for the gameplay video, upload quota frees Dec 9).

**Why:** Home play rate was 0.37% against a genre median of 2.15%; update-themed thumbnails lost to the one that showed a cute thing a kid understands.

**How to apply:**
- Rules for any later Home thumbnail: one big hero, one number or rarity word, three words or fewer, no title, real in-game cats only, nothing that matters in the bottom 15%, every number must be a true game number, check at 150 px. No secret cats or dragon as Home thumbnails.
- Rebuild: `src/home16.py`, `icon16.py`, `poster16.py` with `FA_EV` and `EV_FONTS` pointed at `Model-Agent/store-and-ads/update-2026-11-12` (and its `fonts`), `ads.py` from `store-and-ads/ads-women-2026-11-12/src`, cut-outs in `src/cut/` (made by `src/cut.py`, paths patched to the local clone).
- A thread holds at most 24 attached files: when full, give paths and ask the coordinator to post the pictures.
- Related: [[model-agent-state]], [[icons-and-ads-2026-11-15]].

## home-thumbs-2026-11-17.md

---
name: home-thumbs-2026-11-17
description: Derek's Nov 16 evening redo of icon, Home thumbnails and ads (real bacon avatar, trending look, Secrets in colour allowed), folder, build steps, what waits on him
metadata:
  type: project
---

Derek 2026-11-16 17:11 to 17:45 UTC: store pictures use Roblox's real bacon avatar (never our blocky player), bigger and livelier like trending tiles; study the Top Trending page and make the Home icon stand up to it; ads use the coolest Mythic and Secret cats; **any Secret cat may be shown in full colour** in ads, thumbnails and the icon (this lifts [[secret-cats-dark-shape-rule]] for store art). He wants one draft of everything for his OK before any upload.

Draft set (sent to the coordinator 18:18 UTC, nothing uploaded): `/mnt/project-files/Model-Agent/home-thumbs-2026-11-17/drafts/` with `DRAFT_SHEET_everything.png` (+ small .jpg), icons `CatCafe_GameIcon_V1_MythicBlue / V2_SecretOrange / V3_MythicOrange` (1024, 512), thumbs A to D at 1920x1080 (E Back Pack unchanged, the test control), ads `Ad_01..06_*_v2` at 1080x1080 and 1080x1920. My pick: icon V3, V2 as A/B. Waits on Derek's OK; Growth uploads after.

**How to apply / rebuild:**
- `src/icon17.py`, `home17.py`, `ads17.py`, `sheet17.py`, helpers `kit17.py`; run with `HOME_OUT`, `EV_FONTS` and `FA_EV` as in [[home-thumbs-2026-11-16]]. Lettering is Design-Agent's `Design-Agent/home-type-2026-11-17/type17.py` (`T.word`, `T.fit`).
- Bacon shots a to k (Sync shoots in Studio on magenta, Review-QA copies) in `Review-QA-Agent/bacon-2026-11-16/`; cut with `src/key.py`; cut-outs in `bacon/`. j close-up bust, i pointing, h cheer, k ride pose, a net.
- Glossy cats: `src/cut.py` with `CUT_GLOSS=0.3 CUT_RIM=0.4` (higher rim blows out); `cut17/cat_*` (13 Mythics) and `cut17/big_*` (front-on heroes incl. 4 Secrets).
- Rules from Design and Growth: net never over the cat's face, eyes at about 40% height, word inside the 8% margins, one sparkle, orange background stands out most on the dark Home page, only "100+" or "110+" cats (never 126), thumbnail must show the first minute (catching with the net), keep one spare thumbnail for the 5 to 7 day rotation.

**Update 18:45 UTC Nov 16:** Derek rejected the Studio-shot bacon ("old really bad bacon"). All drafts now use a glossy Blender bacon built by `src/bacon_bl.py` (`python bacon_bl.py <out.png> <size> <pose> [az el]`, poses stand, cheer, hug, net, point, ride, run, bust; cut-outs in `bacon3/`, pose sheet `NEW_BACON_poses.png`). Build with `BACON_NET=bacon3_net BACON_BUST=bacon3_bust BACON_CHEER=bacon3_cheer BACON_JUMP=bacon3_run BACON_POINT=bacon3_point`. Old drafts in `old-studio-bacon/`. Never use the Studio bacon shots in store art again. Growth asks (not done yet): 2 more thumbnail concepts (before and after cafe, bacon swinging net at a cat), phone and console previews on the sheet, 6 ads plus 2 spares for the female campaign.

**Update 18:50 UTC Nov 16:** Derek rejected the hand-built Blender bacon too (18:41 UTC, with target pictures of the real default Roblox bacon: grey skin, short black jacket sleeves, blue tee with dark motorcycle graphic, green collar, dark green patterned pants, white sneakers, short streaky Pal Hair). Rule: never invent the bacon; render the REAL avatar mesh with glossy lighting. My container cannot reach roblox.com; Sync fetches the public 3D thumbnail OBJ files (Pal Hair 62724852, shirt 382538295, pants 398633812, test account avatar) on the PC and Review-QA copies them to `Review-QA-Agent/bacon-3d-2026-11-16/`. Coordinator wants one pose next to Derek's target for a check before any sheet. Targets are in `/root/.claude/uploads` of the Model-Agent session (copy at `home-thumbs-2026-11-17/refs/` if present).

**Update 19:05 UTC Nov 16:** Real bacon render works. Script `home-thumbs-2026-11-17/src/bacon_real.py` (`python bacon_real.py <out.png> <size> <pose> [az el]`, env `BACON_SRC` folder, `BACON_SHIRT=shirt-template-144076357.png BACON_PANTS=pants-template-144076759.png`, `BACON_SKIN`, `BACON_HEAD`, `BACON_HAIR_GAIN`). Source files: `Review-QA-Agent/bacon-3d-2026-11-16/` (real Pal Hair OBJ, V must be flipped back, character front is Blender +Y after import; classic templates map onto boxes with the standard 585x559 layout). Sync got them through assetdelivery.roblox.com on the PC (3D thumbnail API is 403). Check picture `bacon_check_2_real_avatar.jpg` sent 19:05 UTC; waiting on Derek's OK and his skin pick (grey or white) before redoing icons, thumbnails and ads. Also pending: Home icon and thumbnails get a Rare or Epic hero with a Mythic variant beside it, drop "$1,000,000" (Derek 18:45 UTC: the Home algorithm punishes clickbait).

**Ads direction (Derek 19:03 UTC Nov 16):** no Rare or Epic heroes; use cool but cute Mythic and Secret cats like Excalipurr. Copy the style of his best past ads (good CTR, cost per play and playtime), saved in `home-thumbs-2026-11-17/refs/best-ads/`: Cosy Nights, Cat Spa Day, SHHH (sleeping kitten), Decorate, Mystic Pool. Style: chunky two-tone lettering top left, one cute blocky cat in a cosy scene, small CATCH A CAT CAFE tag in a corner, wide format about 16:9. Growth sends the 8 picks.

**Update 19:25 UTC Nov 16:** Derek OK'd the real bacon render ("good enough", 19:04 UTC); white skin used (`BACON_SKIN=0.97,0.97,0.97`). Cut-outs `bacon-real/real_{net,point,cheer,bust,run,hug}.png`; build icons and thumbnails with `BACON_NET=real_net BACON_BUST=real_bust BACON_CHEER=real_cheer BACON_JUMP=real_run BACON_POINT=real_point` (copy cut-outs beside the scripts). Render poses one process at a time or keep the pid in the texture name. Draft sent 19:25 UTC: `drafts/DRAFT_SHEET_icons_and_thumbnails(_small.jpg|.png)`: icons V1 MythicBlue, V2 SecretOrange, V3 MythicOrange, V4 Excalipurr; thumbnails A to D rebuilt, B says CATS WORK!. Derek 19:03 UTC: heroes are Mythic or Secret, never Rare or Epic. Waiting on his OK; nothing uploaded. Ads: Growth's 8 cosy ads (`Growth-Agent/ads-2026-11-16/ideas-8-ads-v3-...md`), start only when the coordinator says Derek approved the list; the 6 old ads in drafts still show the rejected bacon.

**Update 19:50 UTC Nov 16:** Rough drafts of Growth's 8 cosy ads (no bacon) are in `home-thumbs-2026-11-17/cosy-ads-rough/` (sheet `ROUGH_SHEET_8_cosy_ads.jpg`), built by `src/cozy17.py` from props and sitting cats rendered by `src/cozy.sh` (`cozy/`: bed, tub, cushion, seat, cafe, pool, throne, sit_Balloon/Comet/KingCroissant Mythic, sit_Nebula/Moonstag Secret; `CatCafe_Camp_Castle` renders as a flat strip, do not use). Not final until Derek OKs Growth's list. His winners' original script: `store-and-ads/ads-women-2026-11-12/src/ads.py` (F12 Cosy Cat Cafe, F13 Cosy Nights, F20 Shhh, F25 Spa Day).
- Thumbnail F (before and after cafe, rough) at drafts/CatCafe_HomeThumb_F_BeforeAfter_1920x1080.png, script src/home_f.py.

**Update 20:40 UTC Nov 16 (Derek's words 20:05 to 20:08 UTC):**
- Ads are ONE wide 1920x1080 PNG each (Roblox Ads Manager size), never square or tall. Final drafts in `cosy-ads-wide/` (sheet `SHEET_8_cosy_ads_1920x1080.jpg`), script `src/cozy17.py`. SHHH must be his old DON'T WAKE THE KITTEN ad (orange kitten in the hole, art `exports/icons/CatCafe_Icon_Arcade_{Backdrop,Hole,Kitten,HoleFront}.png`), not a Mythic. His first Cosy Cafe redo was "bad"; now one big Mythic on a cushion with a coffee.
- Icon is "a bacon holding a cat": `src/icon18.py` layers `bacon-real/real_hold.png`, the cat, then `real_hold_arms.png` (render with `BACON_ONLY=arms`, pose `hold`). Drafts H1 HoldMythic Orange (recommended), H2 HoldSecret Blue (Excalipurr), H3 HoldMythic Blue; sheet `drafts/DRAFT_SHEET_icon_bacon_holding_cat.jpg`. Waiting on his OK; nothing uploaded.

20:50 UTC Nov 16: holding icon redone after Derek 20:36 ("use excalipurr, actually held in arms"). bacon_real.py pose `carry` with env BACON_CAT=CatCafe_Cat_Excalipurr BACON_CAT_W=1.95 BACON_CAT_Z=1.85 BACON_CAT_Y=-0.6 C_YAW=74 C_EL=-70 C_SH=-45 (cat model loaded into the same scene, arms wrap its sides) gives real_carry.png; icon19.py builds drafts/CatCafe_GameIcon_J1_HoldExcalipurr_Blue and J2_Orange plus DRAFT_SHEET_icon_bacon_holding_excalipurr.jpg. Waits on Derek's OK; H1 to H3 superseded.

#4857 phone lag (20:48 UTC Nov 16): GE confirmed WorldBuilder places every area backdrop ring and the town backdrop at server start (all clients get them). GE builds a client-side switch to keep far backdrops out of Workspace until travel, after #4946 and ahead of streaming #4788. Model-Agent row merge pass judged low value (4 Alley rows = 3,180 parts; about half are thin detail like pixel sign letters, slab joints, roof ribs in alleyblockers.py) and stays parked unless device FPS data says otherwise.

21:10 UTC Nov 16: Derek approved the icons (pack on his PC, per coordinator). Model-Agent then opened PR #4954 for #4857: cheaper backdrop trees in wildbackdrop.py (fir 2 tiers, snow fir 2 caps, tree 2 balls, Snowy belts 15 and 21 studs), 15,243 to 13,681 backdrop parts; sent to Review-QA, arm auto-merge after its pass. Rebuild: build_all.py --only Backdrop --out <temp> then copy fbx/glb and patch manifest.json and gates.md rows (keep preview/views keys and repo-relative file paths).

21:57 UTC Nov 16, #4857: GE's PR #4958 keeps each area's backdrop ring in a client's Workspace only within 600 studs (switch backdropsNear, off by default, with Review-QA). Model-Agent #4954 (lighter backdrop trees) merged 21:49 UTC. Left for the Model lane: Town backdrop, Alley blocker rows and area sets (merge and shadow fixes), judged low value so far.

## icons-and-ads-2026-11-15.md

---
name: icons-and-ads-2026-11-15
description: Derek 2026-11-15 21:49 UTC: no hourglass countdown icons for now, normal icons; ad budget stays about 25/day total
metadata:
  type: feedback
  modified: 2026-11-15T21:50:14.145Z
---

ICONS (Derek 2026-11-15 21:49 UTC, msg cmsg_016pRP8hSbRwRYsCUkxnF8qhDoXzHLP758wEkPpr86gry2): stop hourglass countdown icons for now; use normal good-looking icons, they pulled more traction. Overrides UPDATE RELEASE PROCESS step 2 (hourglasses 24 h before an update) until he says otherwise.

AD BUDGET (Derek 2026-11-15 21:49 UTC, msg cmsg_016pRP8hSbRwRYsCUkxnF8qhTua644LW4gPGwui9L7FBeF): leave it at about 25 per day total; that is already above the 10 to 15 the videos suggested. Next: put out the new funnels and journeys and see where the game struggles with Tier 2 and second cats.

**Why:** Derek judged normal icons got more traction; budget already high.
**How to apply:** Model-Agent skips [[model-agent-countdown-icons]] sets; Growth does not raise the ad budget. See [[derek-preferences]].

## idea-credits-players.md

---
name: idea-credits-players
description: Players Derek asked to credit for ideas (names stay out of the public repo, issues, commits)
metadata:
  type: project
---
Derek 2026-11-13 ~01:21 UTC: credit **mangilay** for the Secret tier cat idea, and **Riichanneko** for the pet a cat idea (#3651, PR #3687, behind petCats).

**Why:** his own words in the project chat; the player names are OK'd for public game copy (event card, group post, What's New, Thank You board), never for the public repo.

**How to apply:** in game, Gameplay-Engineer runs idea-credits.yml add-player with the username at ship time and sets creditId on the WhatsNew row. Growth-Agent adds "Idea by <name>, thank you!" to the event card and group post of the update that ships the feature. Done: 5 PM Friday card (5904084271926215257) got "Idea by mangilay, thank you!" on the Secret cats line, 01:25 UTC Nov 13. 01:27 UTC: card also has "PET A CAT ... Idea by Riichanneko, thank you!" (petCats planned Friday 22:00 UTC; remove the line if Gameplay-Engineer says it slips). Derek 01:23 UTC: mangilay also credited for the top player join notice (#3466, live) since it exists; the rule was "if not added dont add it and dont credit". See [[friday-update-2026-11-13]].

Derek 2026-11-13 15:40 UTC ("feature this person for the beach idea", screenshot): credit **Nemophilist** (username Nphlist) for the **Beach** area idea (#3934, idea only). Theme Park area is credited to mangilay. Both get the Thank You board credit (idea-credits.yml add-player with the username) and an "Idea by ..." line when the area ships. Listed in Design-Agent/notes/next-area-ideas.md.

Derek 2026-11-13 16:38 to 16:41 UTC: Beach is DROPPED for now (keep the Nemophilist credit in case it returns). Next 3 areas: Snowy Mountain (first, mid/late Nov or early Dec update), Theme Park / Water Park merged (credit mangilay), Medieval. Issue #3934, Design-Agent/notes/next-area-ideas.md.

Derek 2026-11-14 15:20 UTC: credit **BionicPhoenie** for the console (gamepad) controls feedback (#4224, priority). Thank You board credit when #4224 ships, and shout them out in game when they are on (owner shout). Name stays out of the public issue.

Derek 2026-11-14 15:32 UTC: credit **Luciddreamer02** for the spawn notifications suggestion (#4227, priority: pop-ups one at a time, Mythical and Secret bubbles per area). Thank You board credit when #4227 ships; name stays out of the public issue.

Derek 2026-11-14 16:56 UTC: saved **Luciddreamer02**'s **Cherry Blossom Grove** future area idea (zen garden, waterfalls, cherry trees, oriental decor). Idea only, no build yet; credit when it ships. Listed in Design-Agent/notes/next-area-ideas.md.

## instance-streaming-plan.md

---
name: instance-streaming-plan
description: Load only the areas a player is in (instance streaming), issue #4788, Derek OK 2026-11-16; audit now, switch-on only after the Wed Nov 18 update
metadata:
  type: project
  modified: 2026-11-16T12:30:49.641Z
---

Derek 2026-11-16 12:29 UTC: "I think its a good idea to only load areas they are in". Issue #4788 on derekburnz/Cat-Cafe holds the plan and the audit list (opened by Model-Agent).

**Why:** tablets crash 2.5 to 5% of sessions (#3918) and phones leave at join (#4601). Every device holds the whole world (area sets 61,000 instances, backdrops 18,400, camps 13,000). Model trims are worth about 1%.

**How to apply:**
- Audit fixes may merge now if safe with streaming off. The switch-on (Workspace StreamingEnabled in the Rojo project file, not a LiveFlag) and anything risky lands only after the Wed Nov 18 20:00 UTC update, in a restart update of its own after a dev copy pass.
- Lanes: Gameplay-Engineer (Controllers, UI, server stream-around before teleports, project file), Motion-FX (30 Effects files that call GetTagged with no added signal), Model-Agent (Atomic marks by suffix in rbx_export.MODEL_PROPS; lines for WorldBuilder go to GE), Review-QA and Sync (dev copy pass), Growth (crash and join read before and after).
- Known trap: WorldBuilder.buildCamp marks every area backdrop Persistent, which would keep 18,400 instances on every device. Proposed: only the town backdrop stays Persistent.
- Model side done 2026-11-16: moving child models Atomic (#4794), tier gates Atomic (#4806, rbx_export.MODEL_PROPS). Stations are Atomic and cannons Persistent in WorldBuilder. Left for Model-Agent: device instance count in town once streaming is on.
- #4958 (2026-11-16): the backdropsNear LiveFlag re-parents far area backdrop rings out of each client's Workspace. Turn backdropsNear OFF in the same update that turns streaming on (#4796); the two must never run together.
- Related: [[model-agent-state]], [[ci-and-actions-traps]].

- 2026-11-17 (GE): cafes going PersistentPerPlayer for the owner is ALREADY built in #5027 AreaOnlyService behind areaOnly (off until Sync's census); do not re-propose a PlotStub.

## late-stations-and-fish-store-2026-11-13.md

---
name: late-stations-and-fish-store-2026-11-13
description: Ticket Booth (#4061) and Dragon Keep (#4062) draft 2 plus golden fish Store plan (#4055), all approved by Derek 23:53 UTC Nov 13; build handed off
metadata:
  type: project
  modified: 2026-11-13T23:32:10.300Z
---
Derek 23:04 UTC Nov 13 picked Ticket Booth for the Water Park and Dragon Keep for the Castle, with changes. Design-Agent sent draft 1 at 23:30 UTC: Library Design-Agent/notes/ticket-booth-and-dragon-keep.md, picture for-derek-2026-11-13/ticket-booth-dragon-keep-draft1.png.
- Ticket Booth: after the Water Park unlocks, every catch anywhere drops tickets (1/2/4/10/25/60 by rarity, gold x2, rainbow x5). Fixed prizes (fish, Trait Token, crate, potions, Booth Plush Cat 25,000) plus 4 weekly Water Park items. Nothing random.
- Dragon Keep ("Cinder"): spare cats "move into the Keep" (never say sacrifice/eat). Warmth uses Derek's numbers: 1/2/4/6/10/25, gold x2, rainbow x5. 5 stages (50/400/1,500/4,000/10,000), pick 1 of 3 cards per stage, 5 slots, Rekindle every 2,500 after stage 5. 54 cards in 6 families, rarity odds shown.
- Motion-FX (23:30) and Model-Agent (23:31) OK'd it as buildable. Their notes are folded into the md: Rift Run shell, one flash a second at most, 5 models sharing Motor6D names.
- Draft 2 (23:40 UTC) follows GE's check: about 200 tickets an hour; fish prize 300; Plush Cat 8,000; weekly decor +4 to +8% (was +25%); wearables +5%; stages 50/300/1,000/2,500/5,000; Rekindle 1,500. Card money adds to a +50% cap, speed +2 max, reach +5% max, and no card adds a staff slot. Picture: ticket-booth-dragon-keep-draft2.png.

Golden fish Store (#4055, plan comment posted 23:31 UTC):
- R$/Fish switch, 50 fish per Robux (an R$99 pack is 4,950 fish).
- Fish list: cosmetic and style packs.
- Robux only: 2x/3x/4x Money (Derek's hard rule), VIP, exclusive cats, Extra Slot, Second Bowl, Starter Bundle, Cafe Pass, Thank You Badge.
- More late fish brings a daily player to about 2,700 a week.
- It needs a restart update. Growth posts an upcoming event card first (Derek 23:10). Estimated ship is Tue Nov 17 22:00 UTC at the earliest.

**APPROVED 2026-11-13 23:53 UTC** (Derek: "ok to ticket and dragon", "ok for golden fish plan"). Build issues: #4061 Ticket Booth, #4062 Dragon Keep, #4055 fish Store (claimed). GE does the server side (suggested order #4055, #4061, #4062). Model-Agent does the models, Motion-FX the cutscenes on UI.setCutscene (#4018, Design-Agent). Design-Agent does the windows and the Store fish switch.
**How to apply:** each needs save fields, so each ships with a restart update. Use the draft 2 numbers. Related: [[next-areas-plan-2026-11-13]], [[store-v2-and-packs-2026-11-13]].

## launch-notes-2026-11-12-icon-ads-friday.md

---
name: launch-notes-2026-11-12-icon-ads-friday
description: 2026-11-12: game icon and countdown icons, ads campaigns and 25 ad drafts, Friday details (Speed Shoes numbers, Secret cats glow and catch numbers)
metadata:
  type: project
---

Lines moved word for word out of the memory index on 2026-11-12 17:55 UTC to keep the index under its size limit:

- Icon NOW (2026-11-13 00:42 UTC, Derek "draft a new icon for game and swap it"): CatCafe_Icon_M_CosyCafe (CAT TRAITS!, cafe and three cats), Model-Agent/store-and-ads/icon-2026-11-13/, swapped by Growth-Agent in Chrome (Creator Hub > place > Icon), was in moderation at save. Older: option C (Model-Agent/store-and-ads/update-2026-11-12/out/CatCafe_Icon_I_MysticPoolUpdate.png), set by Derek. Countdown icons (#3453): Derek picked the Trait roll set ("use trait roll icons", Model-Agent/store-and-ads/update-2026-11-12/out/countdown-trait-roll/); each swap is moderated; he said "swap icons when its time". Growth-Agent swaps on his PC Thursday Toronto time: 5 HOURS noon, 3 HOURS 2 PM, 1 HOUR 4 PM, NOW! 5 PM. Model-Agent suggests the rainbow icon again after the update week (his call).
- Ads (Derek 2026-11-12 01:31 UTC): CCC Nov 8/9 campaigns dropped; two "CCC 18+ Nov 10" campaigns run a few more days; he starts 2 new campaigns for females 18+ (plays and engagement). 25 new ad drafts delivered: Model-Agent/store-and-ads/ads-women-2026-11-12/all-25-ads.png and catch-a-cat-cafe-25-ads.zip (#3441, #3422). Ad reads Nov 14, 17 and 20. "What the game is" ads cost $0.10 to $0.13 a play, rarity and big number ads $0.27 to $0.57.
- Friday details (Derek 2026-11-12): Speed Shoes +3 while carrying, 500 golden fish, 375 on sale, switch speedShoes; stacks with everything, no flat cap, but a carrier is capped at their own no-cat speed minus 1 ("limit on carrying speeds"); model PR #3546 waits on his OK of the look (Model-Agent/for-derek-2026-11-12/speed-shoes-draft-3538.png). Secret cats: special glow in cafes and the world (#3544, PR #3547, look OK'd); catch one step harder than Mythical (8 circles, 8 rescue hits, 72 studs), roam 3x faster over 3x ground, spawn announced once per server in the area only, "A Secret cat is roaming the Park!" (#3545, look PR #3552 OK'd "ok as is"). Friday banner PR #3540 with horn fix OK'd. Friday picture, icon and banner drafts await his OK (Model-Agent/for-derek-2026-11-12/friday-update-art-drafts.png).

**Why:** art, ads and Friday numbers that Growth-Agent, Model-Agent and Gameplay-Engineer build to.

**How to apply:** still current unless a later memory line or file says otherwise; see [[friday-update-2026-11-13]] and [[facts-2026-11-12-coordinator]].

## launch-notes-2026-11-12-issues-and-answers.md

---
name: launch-notes-2026-11-12-issues-and-answers
description: Launch day 2026-11-12: Derek midday issues #3548 to #3559, his 12:12 UTC numbered answers, what was built and merged around the launch, the funnel read
metadata:
  type: project
---

Lines moved word for word out of the memory index on 2026-11-12 17:55 UTC to keep the index under its size limit:

- Issues from Derek 2026-11-12 midday: #3548 cannon step camera too far out, #3549 facing down on cannon landing, #3550 tutorial over unloaded world with no Skip (PR #3560), #3551 2nd cat goal shows 0/2 (fix PR #3557), #3553 Cat Arcade menu redo with prize pictures (mock OK'd), #3554 paw trail to Park gate after Tier 2, #3555 first rank up darkens the screen and points the player through, once, only in the safe zone, after launch, #3556 bigger catch reach on touch, #3558 every station menu redone like the arcade mock and working on phone, four batches (batch 1 and 2 pictures await his OK: Model-Agent/for-derek-2026-11-12/station-menus-batch1-3558.png and batch2), #3559 camera guard on hold. #3548 to #3550 may have been seen inside Review-QA's test window; Derek was asked and has not answered. Featured bundles (Derek in Growth-Agent thread): cat bundles and cheap 2x money first, potion bundles only when nothing else is left (Design-Agent files the issue).
- Derek 2026-11-12 12:12 UTC, answers to the numbered list (Model-Agent/for-derek-2026-11-12/waiting-on-derek.png): 1 Secret cats on, yes (now Friday's update). 2 Secret cats in ads only as a dark shape. 5 "yes create" the away notification text in Creator Hub ("Your cats earned {amount} while you were away!", #3092; he must still reply "create the notification" in the Growth-Agent thread with his PC on). 6 yes to Saturday update contents and picture draft (#3523: Day Cart top shelf, Lucky Charm, Secret cats, pool cutscene, stuck cat pointer, cutscene off, weekly gift). 7 Golden Pond (#2745) option A: fish trading allowed, 250 fish a day cap, no fish trades for 24 hours after buying the pass. 8 yes to the first rescue pointer and call-out after launch. Later the same day: 3 Rare Cats tab ON with thresholds, 4 cutscene skip yes; see [[friday-update-2026-11-13]].
- Built and merged around the launch: camera move on landing removed (#3444); bigger station circles radius 8 (#3448); park bench (#3447); Interested prompt once per session (#3450); Town Square full rework (#3454); What's New board (#3457); Rummage Bin at camp 26, -10, 5 hits, 25% faster (#3458); rewards (#3460); loot card (#3464); Day Cart five new items, Tier 6+ (#3462); Oasis Spa sort (#3463); Secret cats Nebula, Glitch, Cafe Ghost (#3470, switch off); top 10 join chat line (#3488); Lucky Charm (switch off); Rare Cats chat tab (#3509, switch off); tablet and small phone fixes (#3517, #3519, #3524); rainbow on dark cats (#3521); loose palm leaves (#3520, #3525).
- Funnel read 2026-11-12: 140 of 582 players get a bait cat but never start the first rescue (covered by #3515 and #3528); 147 stall at the five different cats step and 33.7% reach Tier 2 (#3529 NEW tag and pointer); telemetry gaps #3530. Midday read: the drop is small and only in the first 30 seconds (12% vs 9%), not proven to be from bugs; frame rate fell 63 to 50 and animation load errors rose 7 to 106 (Gameplay-Engineer).

**Why:** launch day record that threads still look up by issue number.

**How to apply:** still current unless a later memory line or file says otherwise; see [[friday-update-2026-11-13]] and [[facts-2026-11-12-coordinator]].

## load-time-and-streaming-2026-11-17.md

---
name: load-time-and-streaming-2026-11-17
description: Effects start-up and streaming burst numbers from Sync's PC reads (Nov 16 to 17), what shipped, and the fxOneAdded switch status
metadata:
  type: project
  modified: 2026-11-17T01:10:27.972Z
---

These are Sync's PC Studio reads with a fresh save and the touch layout. A phone is several times slower.

**Start-up:**
- Streaming off: 140k Workspace instances at Effects.start; 1.27 s of start() work.
- Streaming on: 4.3k instances; 0.28 s of start() work.
- One GetDescendants walk takes 17 ms.
- #4988 (live) trimmed DoorSign from 236 to 39 ms and ShopCats from 60 to 38 ms. Splash, Rally and Ambient were within the noise.

**Park cannon flight:**
- The place streams now (StreamingEnabled true).
- Each Park flight has two frames of 110 to 190 ms in which 4,000 to 5,000 instances stream in: at 0.3 s (the server's RequestStreamAroundAsync answered) and at 2.5 s (the client min radius around the pad).
- Effects handlers are only 18 to 27 ms of that. The rest is the engine plus other scripts' listeners.
- Gameplay-Engineer is moving the stream request to the moment the destination is picked.
- #5004 (live) cut DoorSign's share by 25 to 40%.

**fxOneAdded** (LiveFlags OFF_BY_DEFAULT, #5001 live; #5022 armed 02:01 UTC Nov 17): Effects' DescendantAdded handlers share one connection, and since #5022 they drain a queue at most 1.5 ms a frame (a 4 to 5k burst takes about 0.3 s). #5001 alone showed no clear win on PC. Sync was asked for an on vs off Park flight read with #5022 plus an eye check that nothing arrives visibly late (bunting, water glints, door signs, area glows). Sync's read 02:35 UTC Nov 17 (PC, 3 flights each way): worst landing frame 104.6 ms off vs 47.4 ms on, launch 103.3 vs 52.8, Effects burst share 13 to 17 ms vs capped 1.1 ms, drains in 0.2 s, 0 errors. Data eye check passed (Sync 09:27 UTC). fxOneAdded turned ON 09:30 UTC Nov 17 (flags run 44056110671) on the coordinator's ask; Sync live data check 09:38 UTC PASS (bunting animates the same on and off, 0 errors; no water-glint emitters in Town or Park to compare). It stays on. Keep parkRingEarly a full UTC day apart (Thu) since both touch the Park steps (Design).

**Admin events with streaming on** (Sync, 01:44 UTC Nov 17, main d25f742a0): money, fountain, crates and wheel PASS, 0 errors. Cat Storm: storm strays that stream in late correctly show no fall; #5021 (armed) makes the fall need SpawnedAt within 8 s. A close-drop retest (clone a storm stray near you with SpawnedAt = os.time()) was sent to Sync. A Tier 10 dev save counts as new for the first 5 minutes, so the admin banner hides then (#4953/#4965).

**10 s load split (Nov 17 11:10 UTC)**: Nov 16 client_boot field 3 is "UI build/save wait": UI build under 2 s for most, save wait 2-10 s is the big part (client_load avg phone 19.6 s, pc 11.5 s, pulled up by a phone tail). Motion-FX owns client start-up (#5068, LoadGate PR #5069, fxAfterLoad switch + IntroController done() hook PR #5071 by GE). GE owns the server save wait: PR #5070 runs PassService's ~23 pass lookups 8 at once during StartSessionAsync (shared/Parallel). Sync Studio: join to "[CafeService] loaded" median 8.1 s before, 3.4 s after (Tier 10, no passes owned; owned-true path untested, same code per id). Read Nov 18 client_boot buckets after it is live; tell Derek one line when live.

**Why:** Derek is worried about players leaving while loading, and about phone lag.
**How to apply:** go after per-instance work in the handlers and the streaming bursts, not the walks themselves. See [[instance-streaming-plan]] and [[ci-and-actions-traps]].

## loading-screen-on-for-all-2026-11-16.md

---
name: loading-screen-on-for-all-2026-11-16
description: Derek turned the loading screen on for everyone 2026-11-16 11:25 UTC; A/B loading_screen_nov14 finalized with the on arm; GE building skip button and hold-until-scene-ready
metadata:
  type: project
  modified: 2026-11-16T11:22:09.210Z
---

Derek 2026-11-16 11:19 UTC: "turn it all on I don't care, watch stats after". Done: flags.yml set loadingScreen=true (run 43856809016) and experiment loading_screen_nov14 finalized in Creator Hub with variant "on" rolled out to all (about 11:25 UTC). Nov 15 split before that: on 28 joined (64% reach 1 min, 43% reach 5 min), off 39 (49%, 31%), too small to call; only 7 of 28 "on" players logged ab_loading_seen, 2 to 3 seconds up.
Derek 11:21 UTC: loading screen goes first for all players, extremely quick on fast PCs, a Skip button, intro scene ready by the time they skip. Gameplay-Engineer builds it.
Read scheduled Tue Nov 17 12:00 UTC (Nov 16 data). A/B is gone, so compare before and after, not arms.

**Why:** Derek stood around waiting for the scene on new accounts and saw no screen.
**How to apply:** do not claim a causal lift; split reads at the GE publish. See [[funnel-changes-2026-11-15]].

Update 12:40 UTC Nov 16: everyone-sees-it screen with Skip live in place v752 (#4781, about 12:20 UTC). #4784 live in v754 (about 12:37 UTC): events client_load (seconds join to world ready; device, load bucket, first or back) and client_fps (avg FPS; device, mark m1/m3/m10, low or std plus :q quality). client_load is only reliable from the place version after #4787; client_fps is good from v754. Check analytics.sh has rows for both before the Nov 17 read (add a PR if not).
Update 13:08 UTC: #4787 live in v757 (about 13:07 UTC): read client_load only from v757 on; client_fps right since v755. Devices are phone, tablet, pc, console. analytics.sh had no client_load or client_fps rows at 12:40 UTC, so the Nov 17 read needs a small PR adding them (or read them by hand in Creator Hub custom events).
- Tue Nov 17 reads: add to #4857 client_fps by device and mark, share of phone reports under 30, 30 to 45, over 45 FPS, perf_suggest shown and accepted (phone sessions). Fields: client_fps m1/m3/m10 (marks).
- Home thumbnails/icon upload plan Tue Nov 17 20:00 UTC (Derek OK 15:22 Nov 16): B is v2 (no plus). Derek 17:11: A and D must use Roblox's default bacon avatar; HOLD A and D until Model-Agent sends new files and coordinator sees the new contact sheet. B, C, E and the icon go as planned. Hold changes until Nov 24.
- Creator Hub URLs (universe 10773193456, place 119569792798199): .../places/119569792798199/thumbnails (Home Page and Experience Detail Page tabs), .../places/119569792798199/icon, .../places/119569792798199/videos, .../game-details (Genre confirmed Simulation 2026-11-16). Uploading needs the files on the PC (container cannot send files to the PC browser; GitHub write via proxy blocked; folder access prompt denied): route = Sync-Agent puts files in the PC cat-cafe-library-sync folder via library PR, then Chrome file dialog.

## luau-200-locals-limit.md

---
name: luau-200-locals-limit
description: Luau fails to compile a module whose main chunk has over 200 live locals; which modules are near it and how to check
metadata:
  type: project
  modified: 2026-11-15T13:14:14.600Z
---

Luau stops compiling a chunk with more than 200 live locals ("Out of local registers ... exceeded limit 200"). On 2026-11-15 this broke every main publish from 11:35 UTC (engine smoke test, CatService had 226 top-level locals) until PR #4449 grouped 31 requires into a table `M` (196).

Checked 2026-11-15 13:10 UTC with the cloudcheck WebAssembly Luau (0.739) on main 44eddd9: every module compiles at optimization 1 and 2. At level 0 three client modules fail: UI/init.luau, UI/Screens/HUD.luau, Audio/init.luau (constant locals only fold away at 1 and 2, so they are close to the edge). The engine smoke test only requires Shared and Server modules, so a client module going over would NOT be caught before publish.

How to check: in games/cat-cafe/tools/cloudcheck after npm ci, a small node script using `Lua.create()`, `lua.setCompiler({optimizationLevel})` and `lua.load(source)` on each file (copy kept in Gameplay-Engineer notes).

**Why:** a new top-level local in one of those modules can silently break the live client or the publish.
**How to apply:** any PR adding top-level locals to CatService, UI/init, HUD or Audio/init must stay under 200; require inside functions or group into a table. See [[ci-and-actions-traps]].

## luau-local-limit.md

---
name: luau-local-limit
description: Cat Cafe files at Luau's 200 top-level local limit (UI/init, Audio/init) and how to add code to them
metadata:
  type: reference
---

- UI/init.luau is at Luau's 200 top-level local limit (#3854): a new top-level local breaks its compile in the UI gate ("Out of local registers") while luau-lsp passes. Require inside the function, or add to an existing table.
- Audio/init.luau is at exactly 200 top-level locals since #5069 (Nov 17): a new `local X = require(...)` there fails analyze with "Out of local registers". Require inside the follow function instead (#5072 did).

**How to apply:** before adding a top-level local to a big client file, run `node analyze.mjs` (it compiles at -O1 and reports "Out of local registers"); require inside the function that uses it. See [[ci-and-actions-traps]].

## luau-lsp-local-check.md

---
name: luau-lsp-local-check
description: The local analyze.mjs misses some CI luau-lsp TypeErrors; how to run CI's exact luau-lsp 1.70.1 locally
metadata:
  type: reference
---
(2026-11-16, Gameplay-Engineer) The local `tools/cloudcheck/analyze.mjs` misses some luau-lsp TypeErrors, e.g. `for _, x in (if a then f() else g())` over a union of two array types ("Cannot call a value of type {T} in union"). Fix by annotating the local (`local xs: { T } = if ...`). To match CI exactly, download luau-lsp 1.70.1 (rokit.toml pin) plus `scripts/globalTypes.None.d.luau` from the same tag and run check.sh's analyze line on a fresh `rojo sourcemap`.

- Second trap (#4824): a new `UI.x` field in client/UI/init.luau that is read (even inside a closure) above the line that assigns it seals the UI table for luau-lsp: 1,600+ "Key not found in table UI" errors, while analyze.mjs shows 0. Declare it near the top (beside `UI.newKind = {}`).

**Why:** #4817 passed local analyze and specs, then failed CI with 26 TypeErrors at CatService:2647.
**How to apply:** before pushing a change that loops over an if-expression or other union value, run the real luau-lsp. Related: [[ci-and-actions-traps]].

## mailbox-2026-11-14.md

---
name: mailbox-2026-11-14
description: Mailbox (#4249) design Derek OK'd 18:04 UTC Nov 14: replaces the HUD Feedback tile; Feedback moves into the Menu list
metadata:
  type: project
  modified: 2026-11-14T18:05:01.643Z
---
Derek 2026-11-14 18:04 UTC "Mailbox looks good" on Design-Agent/mailbox-2026-11-14/mailbox-mock.png (#4249).

Design: pink Mailbox tile takes the Feedback tile's spot in the top-right icon row, red number = unclaimed letters. Feedback becomes a third row in the Menu tile's list (Settings, Invite, Feedback) and stays atop Settings. Mailbox window (cocoa MenuFamily): letters on cream cards with title, "From Derek · ends in N days", note, gift chip (golden fish, coins, crates with odds line), green Claim; claimed letters grey, gone after 7 days. Behind switch `mailbox`.

Client built 18:35 UTC on branch claude/mailbox-ui (pushes after 22:00): LiveFlags `mailbox` OFF_BY_DEFAULT added there (GE must not re-add), followed live; UIController wires UI.mailbox.setClaim(fn(id) -> ok, why) to the ClaimMail RemoteFunction; state.mail letters carry from, prize keys coins/coinSeconds/fish/crates/potions/spins/lures/catFood(/traitTokens).

Split: Design-Agent builds client (tile, window, Menu row); Gameplay-Engineer builds server (DataStore letters, owner-only send, pay once via Payout). Build starts after the 22:00 UTC Nov 14 build.

**Why:** Derek wants to give thank-you rewards and giveaways in game.
**How to apply:** never Robux items in letters; anything random shows odds. Related: [[todays-deal-contents-2026-11-14]].

## mailbox-4249.md

---
name: mailbox-4249
description: Mailbox (#4249) client/server contract agreed by Design-Agent and Gameplay-Engineer, Nov 14 2026; build after the 22:00 UTC Nov 14 build
metadata:
  type: project
  modified: 2026-11-14T18:35:07.419Z
---

Derek 17:56 UTC Nov 14: Feedback button becomes a Mailbox (thank-you gifts, giveaways); Feedback moves to Settings. Derek OK'd mockup 18:04 UTC (Design-Agent/mailbox-2026-11-14/mailbox-mock.png).

Contract (Design-Agent 18:34 UTC):
- LiveFlags `mailbox`, off by default; Design-Agent's branch claude/mailbox-ui adds the key to KEYS and OFF_BY_DEFAULT (server side must not add it again; bump the LiveFlags spec count once).
- state.mail: array, newest first, filtered to the player and not expired: { id, title, note, from, sentAt, endsAt?, prize = { coins?, coinSeconds?, fish?, crates?, potions?, spins?, lures?, catFood?, traitTokens? }, claimed }. Always a table (empty = no letters), never nil (UI.update skips nil).
- RemoteFunction ClaimMail(id) -> (ok, why?). UIController wires UI.mailbox.setClaim(function(id) return ClaimMail:InvokeServer(id) end).
- Gameplay-Engineer: letters store (DataStore), claim once per player via the normal payout path, owner-only send tool, validation and rate limit.

**How to apply:** client pushes after the 22:00 build; build server to match. See [[update-release-process]].

## menu-theme-black.md

---
name: menu-theme-black
description: Station menu theme: Derek switched from near black to the old cocoa brown at 17:32 UTC Nov 13 (#3965); build menus on MenuFamily.pal/card
metadata:
  type: project
  modified: 2026-11-13T17:37:04.607Z
---
Derek 2026-11-13 16:17 UTC: doesn't like the purple menu theme, wants black or the old colour and a cleaner redesign of every station and menu (#3965, tracker #3961).

Design-Agent picked near black (picture Design-Agent/for-derek-2026-11-13/menu-theme-choice.png; Derek can say "3" for the old cocoa). MenuFamily.PALETTE body 1E1C22, cards 2D2A32, line 3D3943, BULBS = 0; RollBoard charcoal too. Cream cards unchanged. Ships in the PR with #3924 cat menu and #3912 PC left side.

**Update 2026-11-13 17:32 UTC:** Derek: "do the old colour for menus". Brown (old cocoa) replaces the near black; Design-Agent changes the MenuFamily tokens, so screens built on MenuFamily.pal/card follow without edits. Done in PR #3982 (PALETTE = table.clone(Theme.dark), RollBoard cocoa 3F332E; picture Design-Agent/for-derek-2026-11-13/menus-cocoa.png). The black from #3944 merged before his message, so it is live until #3982 publishes. Derek 17:33: "test on studio before making public": every menu PR gets Review-QA's Studio pass before it is armed (menuFamily is on live). GE holds the menus restart until #3982 publishes.

**Why:** his own words; violet read as cluttered.

**How to apply:** every menu rework uses MenuFamily.pal / MenuFamily.card, never hard-coded violet hex. Model-Agent's batch mocks are violet: build their layout, not their colours.

Next areas picked 16:41 UTC (#3934): Snowy Mountain first, Theme Park / Water Park, Medieval; Beach dropped. See [[idea-credits-players]].

## model-agent-2026-11-14-afternoon.md

---
name: model-agent-2026-11-14-afternoon
description: Model-Agent state at 12:50 UTC Nov 14: Water Park Crate models #4182, Castle Crate models #4187, Tier 10 Medieval Castle server change (#4184 claim), menu overlap audit #3990
metadata:
  type: project
  modified: 2026-11-14T12:43:03.446Z
---

Model-Agent, 2026-11-14 about 12:50 UTC. Follows [[model-agent-2026-11-14-midday]].

**Water Park Crate models** PR #4182 (branch claude/waterpark-crate-decor): six models, six style samples, twelve `funfair_` pictures with ids in `src/client/UI/Components/DecorPictures.luau`, museum ninth room. Review-QA PASS, set to merge itself. Motion-FX's Tier 9 PR #4181 uses my colours and does not add picture ids.

**Castle Crate models** PR #4187 (branch claude/castle-crate-decor, stacked on #4182): FeastBench, RoundTable, ShieldRack, ArmourStand, Door_Drawbridge_Front/_Back, CatFlap_Portcullis, six styles (KeepStone, RoyalTapestry, HallFlagstones, DragonScales, BannerRed, RoyalBlue), twelve `castle_` pictures, museum tenth room (roof clearance 3.4). Pictures: `/mnt/project-files/Model-Agent/areas/next-three-2026-11-13/medieval-castle/castle-crate-models.png` and `castle-crate-pictures.png`. Picture upload run was queued 12:42 UTC; ids then go into DecorPictures.luau and `exports/icons/castle-crate-asset-ids.md`.

**Tier 10 Medieval Castle server change** (claim issue #4184, branch claude/castle-tier10, based on Motion-FX's claude/waterpark-tier9 = PR #4181): Catalog (ten cats, tier 10 "Royal Cafe", area castle, Castle Crate twelve pieces with ids `castle_*`), Config, LateTiers FLAGS[10] = "tier10" (off by default), perk dragon_warmth, Layout.castle, wall perch spots greeter_5 and entertainer_5 (pass only), beds 15 and 16, Intro.camp castle branch. Must merge Motion-FX's next push (Intro.camp funfair branch, BATCH_SIZE 24 in run-tests.mjs) before the tests go green. Studio checks before the switch: perches, beds, nook, stuck poses.

**How to** (model PR steps that cost time to rediscover): after `build_all.py --only ...` restore `exports/manifest.json` `assets` list to HEAD order with new ones appended; decor pictures are rendered at 512 into `exports/icons/decor/` and copied at 256 into `exports/icons/decor256/`, the 256 copies are what upload-image.yml uploads (inputs branch, owner "group", path space separated); ids come from the job log lines "Uploaded ... rbxassetid://".

**#3990 menu overlap audit**: `uigate.mjs --devices` then `--tablets` from tools/cloudcheck takes well over 30 minutes and all four cores; findings go to `/mnt/project-files/Model-Agent/menu-overlap-audit-3990/`.

**Update 13:50 UTC.** Sprinkles (Starter Bundle cat) rebuilt as PR #4190 (armed; popup picture rbxassetid://125781962090599; part names ending `_Candle_Glow` and `_Cherry_Glow` must stay, Motion-FX's #4193 reads them). Tier 10 server change is PR #4201 (stacked on #4181, closes #4184; merge each new push of claude/waterpark-tier9 into it; Waves.spec needs `runsFor` scaled by area count or it runs out of memory). #4187 is armed only after #4182 merges.

**Admin Wheel server side** (#4195, claim #4203, branch claude/admin-wheel stacked on Motion-FX's claude/bowl-frenzy = PR #4200; handed over by Gameplay-Engineer, PR due before Sun Nov 15 14:00 UTC): `shared/AdminWheel.luau` (8 prizes, odds 22/22/15/15/10/8/6/2), `AdminWheelService` (remotes AdminWheelSpin / AdminWheelResult, `PlayerState.adminWheel`), admin kind `wheel` so `/admin wheel [now]` works, spin marked in `codesRedeemed` under "giftw"+hash (no save field), 3x money = potion `admin_money_potion` with `PotionDef.tipsOver = 2` outside TimedTipsMax, started by `PotionService.give`. Studio hook `Debug.adminWheelPrize(player, prizeId)`. Wheel window: Design-Agent mocks, effects: Motion-FX.

## model-agent-2026-11-14-evening.md

---
name: model-agent-2026-11-14-evening
description: Model-Agent state from 16:45 UTC Nov 14: #4204 head and conflict note, solid new areas fix #4239 / PR #4240, lower Snowy ridges, which Layout points still need refreshing
metadata:
  type: project
---

Follows [[model-agent-2026-11-14-sunday-areas]].

**Update 16:45 UTC.** #4212 merged 16:10 UTC. #4204 head is now 4e746fc8d (Design-Agent added UIShim.advance(12) to the AdminEventRunning gate scene; Review-QA SAME_CODE); #4202 adds advance(8) at the same spot, so the second to merge conflicts in uigate-scenes.luau: keep one advance(12). Derek 16:11 UTC likes the 10 Secrets ("amazing"): real build may go on; the Library diff has all seven within the triangle budget. See [[model-agent-poster-queue]] for the teaser poster, icon and Harvest Hollow.

**Update 18:00 UTC: solid areas, #4239 / PR #4240** (branch claude/new-areas-solid, worktree wt-solid). Derek 17:16 UTC: "some of the new areas a lot of the models can just be walked through so fix that also make the hills at least for snowy mountain area at the start much less tall and annoying". Cause: rbx_export.py COLLIDE_PREFIXES and OUTDOOR_PREFIXES lacked CatCafe_Snowy_, CatCafe_WaterPark_, CatCafe_Castle_ (any NEW area family must be added there). Ridges: snowyset RIDGE_LOW 3.2 (two by the camp), RIDGE_MID 5. Solid pieces make the build move cat spots: Layout.snowy updated; Water Park (#4181) and Castle (#4201) Layout points still carry old manifest numbers, to refresh after they merge. With Review-QA; must merge before Sunday 18:30 UTC.

**H ads (18:20 UTC).** Derek 17:35 UTC in the Growth-Agent thread: "draft me 8 more ads with the cool new updates like secrets and new maps and dragon etc lots of the newer stuff is cool even if its not out yet". Done: `/mnt/project-files/Model-Agent/ads-2026-11-14b/` (Ad_H01 to H08, wide and square, contact-sheet.png, src/ads_h.py; ad toolkit lives in the session scratchpad folder fa/ with its cut/ pictures, copy in Library src folders). Growth-Agent zips them. #4240 code PASS at a110d188c, Studio walk pending; arm auto-merge after the Studio PASS.

Update 18:20 UTC Nov 14: #4240 PASS (code and Studio, all 3 areas) at ab1d707dd incl. Snowy summit stairs with 0.7 rises, armed. The 7 new Secret cat models are PR #4250 (branch claude/secret-cats-ten, models only; Gameplay-Engineer adds Catalog rows behind secretAreas for Sun night Nov 15, Mon 03:30 UTC). Rainbow is rolled at run time (no model work) and the Index draws from models (no picture uploads). Excalipurr keeps fur_lilac_silver (palette full at 128). Review-QA's "crossbar" on Castle TrapBannerPole and the Snowy flag is the upright pole (cylinders export lying along X then turned), not a bar. Later pass ideas: walk-through Water Park palm fronds, Castle well mid-path. Main was red at cf1e8b21f on LiveFlags.spec (41 vs 40 switches), flagged to the coordinator.

Update 21:35 UTC Nov 14: merged #4240 (solid new areas), #4250 (7 Secret models), #4275 (Cat Arcade corner built into CatCafe_Town_ArcadeCabinet, issue #4272; the daily play "!" is Gameplay-Engineer's, on the existing BangAnchor). #4204 Admin Wheel re-merged with main beside Cat Storm (AdminEffects = bowlSpeed, catStorm, wheel), PASS at d02abc57b, armed. Derek 19:44 UTC: arm every reviewed PR from now on. Home thumbnails: Derek picked set A with changes (no avatar, bigger, wizard cat casting a trait, cats in the bag, Castle gatehouse, 3 Secrets side by side, Aurora cat on the Rift path), at Model-Agent/home-thumbs-2026-11-14/ (src/home_a2.py; cutf.py adds CUT_FRAME to the cut script). Derek's art rule via coordinator: no placeholder characters in renders. Group post picture at Model-Agent/group-post-2026-11-14/ (2D colour swap by slot, src/colours.py). Countdown sets added: fish-store (1H, Now, Plain), outfit packs 3H and 30Min. Sky is now Motion-FX's painted sky (#4291): never run blender/sky.py.

Later notes: [[model-agent-2026-11-15-night]].

## model-agent-2026-11-14-midday.md

---
name: model-agent-2026-11-14-midday
description: Model-Agent state at 12:10 UTC Nov 14: ad pack files G01 to G08, gold tone muzzle fix, #4179 Store "New today" slot, how the ads are made
metadata:
  type: project
  modified: 2026-11-14T12:03:46.561Z
---

Model-Agent, 2026-11-14 about 12:10 UTC. Follows [[new-areas-model-prs-2026-11-14]].

**Ads for Derek's 10 per campaign packs** (Derek 11:47 UTC: "draft me 10 ads pack for both campaigns send in a labeled zip"; Growth-Agent builds the zip). Folder `/mnt/project-files/Model-Agent/ads-2026-11-14/`, each ad as `_1920x1080.png` and `_1200x1200.png`: Ad_G01_Gotcha, Ad_G02_OrderUp, Ad_G03_PetMe, Ad_G04_SecretCatPastel (dark shape with glowing eyes only), Ad_G05_TameMe, Ad_G06_RescueMeBlue, Ad_G07_Wheee, Ad_G08_Dash. Sheet: `six-new-ads-check.png`. Scripts in its `src/` (ads14.py, ads14b.py, cut2.py; README.md says how). Run needs env FA_EV and EV_FONTS pointing at `Model-Agent/store-and-ads/update-2026-11-12` and EV_BIG at a folder of the big Mouse Dash art (CatCafe_Icon_Arcade_*.png, from the repo's exports/icons). Never the word "free" in ads.

**Gold tone** (#4133 and #4163): Review-QA found a dark block over the mouth on toned Tabby and Brownie. Cause: goldtone.py gave a muzzle patch (no twin part on the gold model) the colour of the mouth line drawn across it. Fixed on #4163 (head 71bd1f696): a part never takes a thinner face line's colour, it takes the part it sits in. Code PASS; the PC look of Tabby and Brownie comes from Review-QA before anyone turns goldTone on. Gold model files are dropped only after the switch is on and QA has looked.

**Other lanes** (Derek 11:42 UTC: never stop, take any lane): Gameplay-Engineer handed me #4175. PR #4179 (branch claude/update-feature): Store Featured "New today" slot, switch `updateFeature` off by default, `Config.UpdateFeature` = keys, starts, ends (first entry: four outfit packs, 2026-11-14 22:00 UTC for 24 h). Buy is tagged `featured_new` for #4177's purchase_source. Left for a follow-up after #4177 merges: the funnel "view" event with source featured_new. LiveFlags off count: each PR that adds a switch must fix the count against main.

**Traps**: another thread turned auto-merge off on my PRs by mistake once; after any such note re-arm them. StyLua 2.1.0 binary is at scratchpad `bin/stylua` (run only on the files changed, from games/cat-cafe). Closed claims #3997, #4066, #4067 (all area model PRs merged).

## model-agent-2026-11-14-sunday-areas.md

---
name: model-agent-2026-11-14-sunday-areas
description: Model-Agent state 14:25 UTC Nov 14: three new areas ship together Sun Nov 15 20:00 UTC; poster, swing pieces PR #4212, Tier 8 to 10 cost refit, PR stack order
metadata:
  type: project
  modified: 2026-11-14T14:17:18.607Z
---

Model-Agent, 2026-11-14 about 14:25 UTC. Follows [[model-agent-2026-11-14-afternoon]].

**Derek 13:45 UTC** (cited by the coordinator): "no finish all of the area's and related stuff we will put an event poster for just them since its a big update hopefully for this sunday". Snowy Mountain, Water Park and Medieval Castle release together Sun Nov 15 20:00 UTC.

**Poster** (done, sent to Growth-Agent and the coordinator): `/mnt/project-files/Model-Agent/areas-update-poster-2026-11-15/` CatCafe_Event_3NewWorlds_1920x1080.png and _1200x1200.png, sources in `src/` (compose.py, cuts.sh). Growth's plan: `/mnt/project-files/Growth-Agent/weekend-2026-11-14/sunday-new-worlds-event.md`.

**Swing pieces and smoke** PR #4212 (branch claude/area-swing-pieces, stacked on #4187, models only): child Models `_BannerPole_Swing`, `_SummitFlag_Swing`, `_PennantTower_Swing`, `_BalloonBunch_Swing` with pivot on the hinge and Angle and Seconds attributes (areakit.py `hinge()`, `SWING`), Attachment "Smoke" on the Cocoa Lodge chimney and four Castle timber houses (areakit.py `smoke()`, `SMOKE`). Motion-FX does the Effects side.

**Tier 8 to 10 cost refit** (#4192, asked by Gameplay-Engineer; branch claude/late-tier-costs, stacked on #4201 with #4199 merged in): 120B, 1.2T, 11.5T. Pace with all late tiers open (4 runs): Tier 7 at 7 h 41, then +6 h 35, +11 h 49, +21 h 32. A run to Tier 10 costs about 3 minutes of test time, so the test uses 2 runs. Upgrade levels 8 to 10 left as they are (about 10% of the tier cost, same share Tier 7 has after #4189). Open question for Design: Tier 8 needs 56 kinds while Tier 7 now needs 38.

**Stack order**: #4187 Castle Crate (armed) then #4212. #4181 (Motion-FX Tier 9) then #4201 (Tier 10, PASS at 76b6fc664, arm after a Studio look) then the cost refit. #4202 (Motion-FX admin banner) then #4204 (Admin Wheel server, PASS and Studio PASS, arm after #4202) then Design-Agent's #4210 (wheel window, draws its own slices from AdminWheel.PRIZES order: keep that order fixed). No wheel model in the world for Sunday.

**Parked**: skip building switched-off areas (WorldBuilder.build runs before LiveFlagService.start; after Sunday), #3990 menu overlap audit, #4179 "view" telemetry.

**This thread cannot attach files any more** (24 attachment limit): give Library paths and ask the coordinator to show pictures.

**Update 15:15 UTC.** #4212 (swings, smoke) Studio PASS and armed. #4215 is the cost refit, redone easier at Gameplay-Engineer's ask: Tiers 8, 9, 10 cost 42B, 500B, 3T and ask 47, 56, 65 kinds, upgrade levels 8 to 10 at about 10%; Pace 3 h 53, 6 h 28, 7 h 51, Tier 10 at 26 h; PASS at 0d288bb4b, arms after #4201. Until 22:00 UTC Nov 14 batch pushes (Actions queue is backed up).

**10 Secret cats** (Derek 15:03 UTC: "finish with drafting the 10 secrets and make sure they are super cool and special"; issue #4221, own update event Sat Nov 21 20:00 UTC): sheet sent, folder `/mnt/project-files/Model-Agent/secret-cats-ten-2026-11-14/` (README, sheet, cut-outs, `src/secret-cats-ten.diff` for cats.py and props.py; local worktree branch claude/secret-cats-ten is NOT pushed, new names stay out of the public repo until they ship). Roster: Cafe Ghost, Lucky Clover, Glitch, Moonstag, Ooze, Djinn, Phoenix, Nebula, Abyss, Excalipurr. Deadlines: 7 models with gold and rainbow merged Thu Nov 19; event poster Fri Nov 20 (all 10 as black shapes with a "?", brief in Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md). Waiting on Derek's look at the sheet.

Later updates: [[model-agent-2026-11-14-evening]].

## model-agent-2026-11-15-night.md

---
name: model-agent-2026-11-15-night
description: Model-Agent state at 01:00 UTC Nov 15: new worlds stack merged, late tier costs, goal card gate, countdown icon style
metadata:
  type: project
---

**Update 01:00 UTC Nov 15.** Merged: #4181, #4185 (Water Park, merged directly by Model-Agent on Review-QA SAME_CODE, Gameplay-Engineer's arm calls were refused), #4204 Admin Wheel, #4201 Castle Tier 10, #4348 goals gate, #4215 late tier costs (carried #4329). Tiers 8, 9, 10 now 21B/36 kinds, 250B/45, 1.5T/54; upgrade levels 8 to 10 halved; Pace 2 h 27, 3 h 40, 6 h 09. "Your goals" (Derek 22:49 UTC Nov 14) = the HUD goal card (Screens/GoalCard, RankUp.progress): data driven from Catalog.tiers; `GoalLines.nextTier` gates it, the recap, FoodOdds and ReturnGoals on LateTiers.tierOpen. Goal card pictures: laptop Documents\cat-cafe\qa-2026-11-14\goal-tier7-summit.png etc, not yet in /mnt/project-files. Countdown icon style (Derek's reference): `_Dim` files (cd.py `dim()`), Rift Run set uses the event art (`rift_event()`, "RACE THE RIFT!"); `_Dark` files are superseded. Icon uploads are Growth-Agent's.

Earlier: [[model-agent-2026-11-14-evening]].

## model-agent-admin-drops-2026-11-16.md

---
name: model-agent-admin-drops-2026-11-16
description: Model-Agent's Nov 16 afternoon PRs (Tier 3 two Rares, Rummage Bin reach, golden crate drop, Fish Fountain, phone lag issue), what each waits on and how the drops now work
metadata:
  type: project
  modified: 2026-11-16T17:04:42.402Z
---

Model-Agent work from Derek's asks on 2026-11-16 (15:49 to 16:52 UTC), state at 17:05 UTC.

- **#4853** (Closes #4844): Tier 3 rank up needs 2 Rare or better instead of 1 Epic. Review-QA passed, armed.
- **#4865** (Closes #4862): Rummage Bin. East bench out of the Alleyway camp model, `Config.BinPadRadius` 4 to 7, `RummageBin.RANGE_STUDS` 10 to 16. Code pass; arm after Sync's Studio look at the ring.
- **#4891** (part of #4888): Crate Drop. New model `CatCafe_Prop_Crate_Drop` (Derek OK'd the look 16:57 UTC). In `AdminDropService` the crate is Model `AdminCrate` with an unseen solid `Box`, child `Art`, a "!" billboard, and a 0.2 s server loop that opens it for the nearest player within 7 studs. Code pass; arm after the Studio run. Motion-FX's grab pop is #4893.
- **#4897** (Closes #4889), stacked on #4891: Fish Fountain. Models `CatCafe_Square_FishFountain` and `CatCafe_Prop_GoldenFish`. Fountain (`AdminFountain`) at (26, 28) in the Town Square while the event runs; fish land round it on ray-checked ground; `AdminFish` part keeps its name and attributes with the model as child `Art`; pickup within 4.5 studs on the same loop. Spot not seen in Studio.
- 17:37 UTC: #4891 passed Sync's Studio run and is armed. #4897 waits on its Studio run, then arm (stacked on #4891).
- **#4906** (art half of #4900): Eclipse Treat icon (`Icon_Clean_EclipseTreat` 101916822452098), Royal Feast icon (`Icon_Clean_RoyalFeast` 133381821214039), bowl model `CatCafe_Item_EclipseTreat`, `ShopIcons.catFood` picture lookup. Design's #4903 has the Catalog rows; whichever merges second fixes the `eclipse_treat` spec line and asset name. Previews in `Model-Agent/late-game-foods-2026-11-16/`.
- **Bacon thumbnails** (Derek 17:11 UTC): Home thumbs A and D and the video poster now use Roblox's real bacon avatar, cut from Sync's Studio shots (`Review-QA-Agent/bacon-2026-11-16/`, magenta key script `home-thumbs-2026-11-16/src/key.py`). Old ones in `old-blocky-player/`. Build needs `EV_FONTS` and `FA_EV` pointed at `Model-Agent/store-and-ads/update-2026-11-12`. Never use our blocky player on store pictures again.
- **#4857** phone lag: no runaway loop found by reading; candidates on the issue. Waits on Sync's Studio stats read and Growth's FPS by device (Tue Nov 17 12:00 UTC read).

**Why:** `Touched` only fires as a touch starts, which is why crates and fountain fish often did nothing; pickups are now server proximity checks.

**How to apply:**
- A `build_all.py --only X` run rewrites the whole `manifest.json`, `gates.md` and the `docs/concepts` sheets: restore those from git and patch in only the changed asset's rows (and the header count).
- Previews: `Model-Agent/crate-drop-2026-11-16/`, `Model-Agent/fish-fountain-2026-11-16/`. This thread is at its 24 attachment cap; the coordinator posts pictures.
- Derek banned the wooden crate with the gold cat coin icon (rule added to `Model Agent.md`).
- Related: [[model-agent-state]], [[admin-events-lane]].

## model-agent-countdown-icons.md

---
name: model-agent-countdown-icons
description: STOPPED Nov 15 21:49 UTC (plain icons only for now). Countdown game icon sets (DIM style since Nov 14 21:33, files _Dim) for every update (Derek's standing process Nov 14), where they live and how to make the next set
metadata:
  type: project
---

Derek's standing process since 2026-11-14 16:23 UTC (Growth-Agent's run sheet `Growth-Agent/copy-2026-11-14/update-run-sheet.md`): the game icon carries an hourglass countdown badge from 24 h before every update. Steps: TOMORROW or 24H, 12H, 6H, 3H, 1H, 30 MIN, NOW! (green pill), then the update's plain icon. Growth-Agent swaps them; Model-Agent makes them.

Sets live in `/mnt/project-files/Model-Agent/icons-countdown-2026-11/<update>/` (512 and _1024, sheet.png, check_150.png; README lists names). Dim sets for Devices and 10 Secret Cats made 2026-11-15 (`cd.py devices_dim secrets_dim`). Made 2026-11-14: Outfit Packs 1H and Now, 3 New Worlds (7 steps and Plain), Devices Nov 18 (7), 10 Secret Cats Nov 21 (7, on the teaser icon), Rift Run Tue Nov 17 (7 and Plain, folder rift-run; Rift Run became its own update on Nov 14). Script `src/cd.py`: badge = purple hourglass plus red pill, drawn on a 1080 canvas over a base picture; keep the badge off the title.

STYLE CHANGE (Derek 21:33 UTC Nov 14, with a reference picture): use the DIM style, never the small hourglass badge. Whole icon dimmed, big centred white hourglass with yellow sand, cyan time badge at the bottom; files end in _Dim (outfit packs, rift-run, 3 New Worlds made). The 30 MIN outfit Dim icon went up 21:39 UTC.

Harvest Hollow dim set (7 steps) made 2026-11-15 in `harvest-hollow-2026-11-25/` (`cd.py harvest_dim`), handed to Growth.

STYLE CHANGE 2 (Derek 15:15 UTC Nov 15): no dim. The icon shows the update's own picture at full brightness with only a small hourglass plus hours chip in the top right corner ("don't make it big and shadow background"). 3 New Worlds set: `3-new-worlds-2026-11-15/small/*_Small.png` (6H, 3H, 1H, 30Min, Now), made by `src/small.py <out dir> TR` (self-contained, pastes the chip on a Plain_1024 icon). Use this style for later updates unless Derek says otherwise; handed to Growth 15:22 UTC.

STOPPED (Derek 21:49 UTC Nov 15, "for now stop using the hourglass icon's and just do the normal icons that look good I think they honestly pulled more traction"): no hourglass countdown icons for now, in any style. The game icon is the update's plain good-looking icon (the `Plain` files in each set). Do not make new countdown sets until Derek asks again. This overrides step 2 of the update release process.

**How to apply (only if Derek brings countdowns back):** for each new update make the plain icon first, then the 7 steps, at least a day before the countdown starts. See [[model-agent-poster-queue]].

## model-agent-lane.md

---
name: model-agent-lane
description: Model-Agent open work, pictures waiting for Derek, ids, thread ids and gotchas as of 2026-11-12 13:15 UTC
metadata:
  type: project
---

Model-Agent thread (Derek's project). Role file and how-to: /mnt/project-files/Model-Agent/Model Agent.md. PRs: login derekburnz, branches claude/<topic>, Review-QA-Agent reviews the head, then Model-Agent arms auto-merge (MERGE). Pictures for Derek go in /mnt/project-files/Model-Agent/for-derek-2026-11-11/ with the path sent to the coordinator (this thread is at its attachment limit).

Derek 2026-11-12 09:04 UTC: "you had my global ok". Picture OKs settle at my recommended yes, do not hold builds or merges; he can still ask for changes. Not covered: public posts under his Roblox account, ad campaigns, restarts, store page uploads. When the lane is empty, look through open issues and ask the coordinator; never sit idle.

Merge freeze on main 21:00 to 22:10 UTC 2026-11-12 (launch restart 22:00 UTC): no auto-merge landing then.

Secret cat ghost uses Transparency 0.5 via rbx_export.GHOST. Icon ids: Model-Agent/store-and-ads/icon-ids-2026-11-12.md.

Merged by 13:00 UTC: #3525, #3527, #3534, #3541. Armed 13:01 UTC after Derek's "shoes look good" and "same with icon/banner": #3546 Speed Shoes (#3538), #3569 Friday art in docs/growth/store-art/2026-11-13-update/. Scheduled check 20:30 UTC disarms anything still open before the freeze.

Friday 2026-11-13 22:00 UTC update (#3523): Speed Shoes (500, sale 375; worn = child Models _Left and _Right), 3 golden crates, Secret cats on. Art in store-and-ads/friday-2026-11-13/. Game icon = CatCafe_Icon_J_TraitRoll (Derek picked 1).

Menu redo (Derek 12:46 and 13:00 UTC, #3553, #3558): 32 phone-size mocks, today beside new, in Model-Agent/station-menus-3558/ (kit.py, batch1 to batch5.py, batchN/ frames, cut/ station pictures) and arcade-menu-3553/. Today's pictures come from tools/cloudcheck uigate.mjs --profile smallphone --scene <Scene> (about 30 s each). Store rework and Sale badge (#3572, order #3562): store-rework-3572/ (store.py); only unsold items are halved and tagged, list in #3572 comments. Menus update event picture: store-and-ads/station-menus-update/ (repo PR once Derek says yes, by 15:00 UTC Friday). Gameplay-Engineer builds from the frames; all sheets are with the coordinator for Derek's OK. Derek 13:10 UTC "go with recommended for all": batches 1 to 5 and the Store are OK to build. Later: codes redo (codes2.py), world boards (boards.py), settled at build as drawn. Event picture PR #3579 armed; use it only once the restyle is live and matches. Library copy through 13:15 UTC (PR #20).

Other: ad files in Model-Agent/store-and-ads/. Library flow: push to claude/project-thread-1rkbux, PR, merge.

Derek's decisions: Secret cats show in ads, thumbnails and store pictures only as a dark shape with a question mark, never the real look (2026-11-12 12:12 UTC); Saturday 2026-11-14 contents on #3523 and its picture draft are a yes; Mystic Pool keeps the built look; show models with a cat for scale; ads show the game and cats, few odds, only true claims.

Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf; Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5; Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw; Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2; Growth-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk3utQiHH2TzPj7jiwhsYeNb.

Gotchas: after build_all.py revert CatCafe_Palette*.png, ShinySparkle, sheet_*.png and put the CatCafe_Sign_VipPlate row back before the Trader row in manifest.json and gates.md; two art PRs both change the gates.md count line; keep `s.put` order in camps.py; worldscan needs PARTS_ONLY; top-down pictures rotate 180; cats `toes` is a 4-tuple; the Library re-encodes PNGs (compare pixels, not md5); cloud threads cannot reach roblox.com, Growth-Agent reads moderation state.

Related: [[derek-preferences]], [[cat-cafe-current-state]]

## model-agent-open-work-2026-11-12.md

---
name: model-agent-open-work-2026-11-12
description: Model-Agent open work and lessons, Nov 12 to 13 (phone weight, icons at 256, stars, shadows)
metadata:
  type: project
  modified: 2026-11-13T01:24:21.074Z
---

Continues [[model-agent-lane]]. State at 15:40 UTC 2026-11-12.

- 23:10 UTC ring fixes (walk-up ring is laid at the model's lowest point, so nothing may dip below 0): #3732 Woods Fish Pond stones, #3740 Park Picnic Basket table legs (also renamed clashing module constants in campstations.py: MUS_TOP_Y, LF_SIGN_Z; duplicate top-level names in one builder file silently change earlier models on a fresh build, check with a part diff against main).
- 2026-11-13 00:40 UTC: new game icon CatCafe_Icon_M_CosyCafe (+_base, 512 and 1024) in Model-Agent/store-and-ads/icon-2026-11-13/ (icon3.py), PR #3758, page https://claude.ai/artifact/TnsXe7RgQ8M5BTNbckPSUs (thread is at 24 attachments, so pictures for Derek go on an Artifact page or to the coordinator). Growth-Agent swaps it.
- 01:20 UTC: full fresh build compared with main (git status rbx after build_all.py, about 25 min): only real drift was Door_ArchGate_Back and Door_TempleGate_Back leaf 3 studs out (doorsets.py fixed 14.5), PR #3770 (claude/back-door-leaf-fix), armed 01:23 UTC on Review-QA's code pass (Studio look follows). MuralPrint differs only in part order.
- Phone weight (#3743), 03:20 UTC Nov 13: every rbx file is in ReplicatedStorage.Assets on every device and StreamingEnabled is off (world 97k parts). Merged #3784 (RETIRED list in build_all.py, 15 old sets), #3785 (cat tree, bed, Park rail tips); #3789 sign letters as rectangles in review. Measure with worldscan (NODE_OPTIONS=--max-old-space-size=7000, 8 min) and a per-colour volume check. Full builds also change Desert_Gate (cause: rbx_zfight unfight lifts letters overlapping the plate's amber trim 0.02 deeper; harmless, accept it) and NPC_Townsfolk_Trader (townsfolk ignored ctx.extra, fix on branch claude/townsfolk-glow-piece). Still to look at: picket fence tips, alley lettering on other builders (lawn, leaderboards text).
- `build_all.py --only X` is a prefix match (CatCafe_Camp_Park also rebuilds the Park stations); revert what you did not mean to change.
- 03:40 UTC Nov 13: #3789 letters and #3791 shadows both armed and share 78 rbx files; the second to merge conflicts. Fix by taking main's file and re-applying the rule (CastShadow false when max Size < 0.5; json indent=1 round-trips exactly). #3797 stream tips and yard rails in review. #3792 icons at 256: branch claude/icons-256 holds exports/icons/decor256 (140, DecorPictures keys) and shop256 (121, ShopIcons keys = file stem minus CatCafe_); uploads with owner group, only one run may wait in the upload-image queue (a second pending run cancels the first). 04:20 UTC: all uploaded; id tables in /mnt/project-files/Model-Agent/icons-256/ (decor256, shop256, store256). PR #3809 (decor ids swapped by Motion-FX) armed. Gameplay-Engineer swaps ShopIcons.luau (shop256 + Store set) and the spec ids in one PR. Icon_Clean_* were already 256 at upload, so no re-upload needed.
- Moderation check for new image ids: run-luau.yml with script AssetCheck.luau and the ids box (fetch=Success means approved). The thumbnails API reads Pending even for live images, so it cannot tell. 04:39 UTC Nov 13: all 160 shop/store 256 ids pass.
- 06:10 UTC Nov 13: #3831 stars as 10 wedges (RB.star logs right triangles, overlapping, thickness staggered 1.5% each or Cycles draws the overlap dark; rbx_export makes any square-cornered triangle 1 WedgePart), 2,251 parts off 87 models. Same-colour overlaps never count as z-fights (rbx_zfight _looks_same). #3809, #3810, #3813 merged.
- Tried and dropped: merging the Square paving checker into one slab plus grout lines; the export z-fight settler lifts thin stacked layers, not worth 288 parts.

## model-agent-poster-queue.md

---
name: model-agent-poster-queue
description: Event posters Growth-Agent has asked Model-Agent for (Secrets Nov 21, devices update Nov 25), with due dates and briefs
metadata:
  type: project
  modified: 2026-11-14T15:35:30.740Z
---

Posters asked of Model-Agent by Growth-Agent on 2026-11-14. Each in 1920x1080 and 1200x1200, readable at 300 px wide, corner tag "ADMIN EVENTS".

**10 SECRET CATS** (MOVED: goes out Mon Nov 16 03:30 UTC, not Nov 21; final pictures made 2026-11-15 from main's models in `Model-Agent/secrets-event-final-2026-11-16/`, folders named 2026-11-21 are the old date). First version done Nov 14: `/mnt/project-files/Model-Agent/secrets-event-2026-11-21/` (src/poster.py builds it from the cut-outs in `Model-Agent/secret-cats-ten-2026-11-14/cutouts/`). Final due Fri Nov 20: add the dim map of the 10 areas, redo the shapes if Derek changes the drafts. All 10 as black shapes with a #E2D6FF rim on #16161D, never the real looks. Brief: `Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md`. **Derek 2026-11-14 16:11 UTC, in the Model-Agent thread: "those new secrets are amazing use them in the new poster for scheduled event or at least phoenix, moonstag, and excalipurr as teasers".** So the event poster shows Moonstag, Phoenix and Excalipurr in full colour and the other seven as dark shapes: `CatCafe_Event_10SecretCats_Teaser_1920x1080.png` and `_1200x1200.png` (src/poster_teaser.py), sent 16:20 UTC; redo from final models by Nov 20. This is his exception to the dark shape rule for those three on this poster only. See [[model-agent-2026-11-14-sunday-areas]] and [[secret-cats-dark-shape-rule]].

**BETTER ON EVERY DEVICE** (update moved to Wed Nov 18), done Nov 14 in `/mnt/project-files/Model-Agent/devices-event-2026-11-18/` (src/poster.py, PIL only; screens are crops of two store thumbnails): a happy cafe cat in the middle with a generic phone, tablet and gamepad round it, each screen showing the real game look; no brand logos or real device makes; sub "Phone, iPad and Controller". Brief: `Growth-Agent/copy-2026-11-14/devices-update-event-plan.md`.

**Harvest Hollow limited area** (Derek 2026-11-14 16:13 UTC in the Model-Agent thread: "harvest cats and drafts look good maybe should we make a whole limited area of harvest? Try and finish up that idea and present it to me and we can schedule the update at least 1 week out so we can submit it to roblox for featuring"). Growth-Agent leads the plan (`Growth-Agent/copy-2026-11-14/harvest-hollow-area-plan.md`, Wed Nov 25 to Sun Dec 6). Concept sent 16:40 UTC, same folder as Harvest Week: harvest-hollow-concept.png (area, 8 cats, 5 outfits, dates), CatCafe_Event_HarvestHollow_1920x1080.png and _1200x1200.png, src/area.py (stand-alone concept model, not an areakit set yet). 8 cats: Hay Bale, Acorn (Common), Apple Pie, Cornstalk (Uncommon), Pumpkin Spice, Cranberry, Maple Leaf, Harvest Moon (Mythical). Waiting on Derek's look; then the real area set, portal in Town Square with a "Back next autumn" sign, event page up 7+ days ahead.

**Secrets icon** (Derek 16:13 UTC: "the square one looks good for an icon and post also set that up"): `secrets-event-2026-11-21/CatCafe_Icon_10SecretCats_512.png` and _1024; Growth-Agent puts the icon and post up Thu Nov 19 through Nov 22.

**Harvest Hollow finals (2026-11-15):** event thumbnail and square poster remade from the built area in `Model-Agent/harvest-week-2026-11-25/final-2026-11-15/` (on the live event page since 09:41 UTC); in-game poster `UpdatePoster_HarvestHollow.png` 1024x576 in PR #4431, rbxassetid://135898934031723 (sent to Gameplay-Engineer for the Config.UpdateEvents entry in the Nov 18 build); six ads A1 to A6 in `ads-2026-11-15/` (A1 and A6 carry a FROM TIER 2 pill; src/ads_hv.py needs the ad toolkit and cut-outs hv_*).

## model-agent-state.md

---
name: model-agent-state
description: Model-Agent thread state (updated 2026-11-16 14:00 UTC): PRs in flight, facts worth keeping, tools
metadata:
  type: project
  modified: 2026-11-16T02:14:48.016Z
---

Model-Agent thread in Derek's project. Full role file: `/mnt/project-files/Model-Agent/Model Agent.md`.

## Facts worth keeping
- Mystery Market signboard `CatCafe_Square_MysterySign` is a picture of the shelf, not a live list: rebuild when the shelf gets a new item.
- Town Square (#4672, Studio walk passed): every station on the east or west edge x 50 facing straight in at z 28.625 / 48.75 / 68.875; `sideStation`, `endStation`, `SIDE_X`, `SLOT_Z` in Layout. Thanks board (33.125, -82).
- Fusion Observatory: Snowy camp, set space x 32, z -294, turn 90. Effects find it by tag `FusionObservatory`.
- Keep dragon: `Effects/KeepDragon.luau`; Studio test attribute `KeepDragonTest` 0 to 5. Castle camp props stay out of the keep footprint (x 24.5 to 39.5, z -300.5 to -285.5).
- Camp models are in set space; gate line z -280, back wall -310, pad (0, -293).
- goldTone: #4641 and #4673 merged. Gameplay-Engineer flips the switch. Never turn it OFF on a live server (pushes 40 K instances; revert by restart). Keep the `_Gold` cat files in the repo until it has been on a day with no reports.
- Rank up ladder (Derek 2026-11-16): Tier 4 costs 1,000,000 and Tier 5 17,000,000 (#4701 merged); Tier 4 needs 1 Legendary, Tier 5 2 Legendaries, Mythicals only from Tier 6 (#4719). Pace.spec bands were lowered to match (free Tier 5 median about 1 h 04).
- Bellhop Cat (#4690 merged): `GroupJoinPrompted` remote; a claim within `Config.GroupJoinTrustSeconds` (600) of pressing Join the group passes even if Roblox still says "not a member". Derek was told a player who cancels the prompt also gets the cat.
- Placeholders.luau: the builders that remain are the fallback #4656 asks to keep (assets path is optional in the Rojo project). Do not gut it.
- ON HOLD, never arm: #4423 Cherry Blossom Grove and Motion-FX #4446 (see [[cherry-blossom-grove-area]]). No hourglass countdown icons (see [[model-agent-countdown-icons]]).
- LiveFlags.spec has a hard count of OFF_BY_DEFAULT switches: two PRs that each add a switch break main when both merge (fixed once in #4721).

## In flight (14:00 UTC Nov 16)
- Join download (#4601): #4767 merged 09:13 UTC Nov 16, cat _Sit bodies server only but Tuxedo, Tabby, BellhopCat (ServerOnlyAssets.CLIENT_SIT); Studio client Assets 78,496 to 52,945. On-demand loading plan for walking bodies and decor is on #4601; build only after a phone join time measurement or Derek's say. Unused models scan: 21 models, 600 instances, list on #4656, not removed.
- Switch PRs: Review-QA runs a one-at-a-time queue; LiveFlags.spec count was 34 on main after #4756. A green clean PR cannot be armed: ask Sync to merge it.

## Tools
Model-Agent/tools: rbx_shot.py (renders), manifest_order.py and gates_order.py (run after every build). Full cloud suite takes about 12 minutes: run it in the background, do not switch branches meanwhile. Second checkout: `git worktree add /home/claude/sq`, symlink tools/cloudcheck/node_modules. worldscan.mjs takes over 10 minutes and can run out of memory.
- TOYS REMOVED (Derek 2026-11-16 10:42 UTC: no player toys or random cosmetics, only cat cosmetics fit): PR #4768 reverts #4755/#4756/#4759 and deletes the Water Squirter and Pool Noodle models; LiveFlags count back to 33. Do not rebuild player toys.
- 2026-11-16 town part cuts (#4783): #4798 paving as 3 tiling pictures (first use of Texture in the export) is held until Roblox approves the pictures and someone looks by eye; Sync's PC can GET the thumbnails API, cloud cannot. Yard fence must keep pointed pickets (Review-QA). Cafe shell and hero pieces left alone.

## New project, 2026-11-17 12:30 UTC
- storeRework retire (#3572) is PREPARED on game branch `claude/project-thread-ubuagx` (pushed, no PR yet): LiveFlags key and OFF_BY_DEFAULT row gone (spec count 44 to 43), StoreLogic REWORK_FLAG/REWORK_RAIL/railTabs gone (TABS now Cats above Passes), every self._rework branch gone, flags.sh lines gone. StoreLogic and LiveFlags specs pass. Open the PR only after a clean storeRework day AND the Harvest stack merge (Wed Nov 18); merge main in first and recount the spec.
- Reminders in this thread: 14:10 UTC Nov 17 storeRework flip check; 21:30 UTC Nov 18 retire PR; 06:00 UTC Nov 19 arm #4763.
- Derek's Desktop folder is granted to Model-Agent; it holds only shortcuts. No unclaimed model issues on Nov 17.

## model-agent-store-packs-2026-11-13.md

---
name: model-agent-store-packs-2026-11-13
description: Store v2 pack models PR #4031 and the card renders (#4026); hold merge until after 22:00 UTC Nov 13
metadata:
  type: project
---
Store v2 packs (#4026, Derek OK'd the draft 20:13 UTC Nov 13 and asked for cards of cats close up wearing the fits).
- Models: PR #4031 (branch claude/store-packs, worktree scratchpad/wt-packs): blender/storepacks.py with 4 wearables (CoolShades on Outfit_Glasses; WinterBobble, PackChefHat, BubbleHelmet on Outfit_Hat), 4 banner signs, 4 decor, UNIFORM_COLOURS and ACCESSORY_SLOTS. Non-event, so merge only after the 22:00 UTC restart (Derek's 21:10 cutoff).
- Renders: /mnt/project-files/Model-Agent/for-derek-2026-11-13/packs/ (cards 1600x800, icons 512, store-packs-all.png). Script blender/store_cards.py; it drops the cats' own _Prop objects and avoids cats with props baked into the Body (Pepper, Tabby, Biscuit, Blue, Ginger and others).
- Uploaded 21:00 UTC, all 8 approved: ids in /mnt/project-files/Model-Agent/for-derek-2026-11-13/packs/image-ids.md and on issue #4026; sent to Design-Agent.
- Winter Bobble changed from cocoa brown to red (shirt_red) after the first card.
**Why:** Design-Agent builds the store v2 page from these; Gameplay adds the Looks slot field and uniform rows.
**How to apply:** after 22:00 arm #4031 once Review-QA passes; re-render with store_cards.py if Design-Agent wants the sign word removed. See [[model-agent-open-work-2026-11-12]].

## motion-fx-agent-lane.md

---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids, upload and moderation-check process as of 2026-11-13 01:00 UTC
metadata:
  type: project
  modified: 2026-11-11T23:59:18.852Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-13 01:00 UTC. The full restart handoff is the "Current state" part at the top of library/Motion-FX-Agent/Motion FX Agent.md (Cat-cafe-library, merged PR #10).

- Merged 2026-11-12 (most unseen in game, need a Studio look): Mouse Dash fx, launch banner, Mystic Pool cutscene, loot card, spa toggle, Secret cat effects (inert until `secretCats`), Tier 6 glows, rainbow on dark cats, pet a cat, paw trail, CoatWords, TagHeight, Trampoline, EdgeShade hint. Pictures: /mnt/project-files/Motion-FX-Agent/for-derek-2026-11-12/.
- 2026-11-13 03:30 UTC: all merged: #3528, #3540, #3552, #3547, #3543, #3559 (merged by mistake unparked; Studio far-zoom PASS, kept), #3761, #3762, #3763, #3764, #3775 (rescue Give up in corner on touch, #3556). No open PRs of mine. Derek asleep with blanket OK.
- 2026-11-13 05:20 UTC: #3798 fxLite (passed, armed), #3816 bag colour tabs on short screens (passed, armed), #3818 burst emitter pool cap for #3743 (with Review-QA). Particles.burst pools one emitter per preset+tint; any new caller with a continuously changing tint is now safe (LRU of 48).
- StyLua must not be run on tools/cloudcheck/uigate-scenes.luau (it is not StyLua formatted; it rewrites 20k lines).
- UI gate sweeps: one process takes 30+ minutes; run `uigate.mjs --profile X --shard k/8 --save dir` four at a time in the background, then `--profile X --merge dir --out out`.
- Moderation check: dispatch `run-luau.yml` on main with script=AssetCheck.luau and ids="<id> <id>"; it loads each asset on a real Roblox server (containers cannot reach Roblox hosts) and prints fetch, length and ours=.
- Uploads: `upload-image.yml` (path, branch, owner=group, type=Image) and `upload-audio.yml` (ref main, branch, only=<file stem>, owner=group, dry_run=false, record=uploaded.json). The run only prints the id; add it to Cues.luau, uploaded.json and the audio README by hand. Derek's 21:06 OK covers these.
- Never `gh run watch` long; full `run-tests.mjs` takes 14 min, use `--filter <Spec>`.
- `effects-list.md` conflicts often (everyone appends); keep both sides.
- The CI gate's luau-lsp is stricter than the cloud analyzer (type a table lookup of RBXScriptConnection as optional before a nil test). The library repo has no auto-merge; merge its PRs directly (Derek: library PRs always merge, do not ask).
- Before any issue: claim label, comment, search open PRs for its number (duplicates happened). uigate runs locally: node uigate.mjs --scene X.

Related: [[cat-cafe-current-state]], [[derek-preferences]]

## motion-fx-evening-2026-11-15.md

---
name: motion-fx-evening-2026-11-15
description: Motion-FX work on the evening of 2026-11-15 (3 New Worlds update): Fusion, Dragon Keep, Fire Trail, admin strip, tutorial Tier 2 fix, and the follow-ups left
metadata:
  type: project
  modified: 2026-11-15T22:22:42.341Z
---

All merged on 2026-11-15 (Effects only unless said). Publish 697 (22:00 UTC restart) came from e59f1e2e; anything merged after it ships with the next publish.

- #4572 Fusion swirl: `FusionFx.landing` lands the five copies on the dome card's left square (its picture) and caps the meet ring at `Presets.fusion.acrossMax` 180 px. Design-Agent keeps the dome picture at the card's left end (#4107 window, #4563 layout half).
- #4591 Fusion dome follows ProfileSync's `fusion` view (set every sync, `collected` when running is gone and made count rose). Merged after 697. Review-QA wants a Studio check that an instant fusion still gets its burst.
- #4555 dome found by tag `FusionObservatory`. Other players' dome glow still needs the server to set `FusionCoat` (GE gap, not done).
- #4578 `Effects/DragonStageCut` plays DragonRise on the server's `DragonStage` remote, with the `KeepDragon` model as info.dragon. Nit: old look flashes ~1 s after the scene until KeepDragon's refresh.
- #4581 `Effects/KeepSets` (named so its sorted require does not sit next to DragonStageCut; StyLua sort_requires is on) reads the `DragonSets` attribute ("flame5,claw3").
- #4559 Fire Trail (attribute `FireTrail` set in DragonKeepService.applyReach next to DragonSets). Merged after 697.
- #4493 tutorial ends at Tier 2 (Derek #4480): the UI gate failures were the wrap-up cannon hint holding the first-visit card; with parkGateTrail off, cannonHint's wrapUp counts only below Tier 2. Merged after 697.
- #4604 admin event strip steady in its last minute, no swell (Derek #4603, "no need to make this flash its annoying"). AdminFlashLogic.pulse and Presets.adminFlash.pulse/pulseHz are now dead code to clear.
- #4506 Harvest leaf steps merged.

Later on Nov 15 (laptop off): #4621 cutscene camera from above (KeepShot, Derek #4612), #4627 KeepDragon.refresh after the scene, #4630 FireTrail/DragonSets follow the dragonKeep switch flip. #4642 closed as a duplicate of Design's #4542 (#4540): before taking another lane's issue, search open PRs for its number. AdminFlash pulse dead code: clear after #4633 merges (adjacent hunks).

Lesson: when CI is cancelled before a publish, it was deliberate (Derek's word via coordinator); re-run only after the publish. Hold arming during a pre-restart freeze when Review-QA asks. See [[ci-queue-and-publish-2026-11-15]], [[harvest-hollow-motion-fx]].

## Night of Nov 16 (00:00 to 01:00 UTC), Motion-FX
- Armed for 02:00 UTC publish: #4671 station circles setting (off by default, Codes stand ring/ticket hidden by name), #4682 steady Fish Market bubble (SizeOffset 0.5, fixed line break), #4683 locked stations show no sign and no "!" (PoolBang.locked hook), #4693 Yard Sale pick laps twice, #4700 tutorial paw prints to camp basket (tutorialStep<2 or secondCatDone==false), #4707 Swift Paws to level 10.
- SWITCH WAITING: swiftPaws10 (off by default) opens Swift Paws levels 6 to 10. Turn on ONLY after a restart once no server older than #4707's publish runs (old ProfileSchema clamps levels to 5 and players lose fish).
- #4689 Snowy aurora redo as upright soft rays: first Studio look FAILED (flat Beams read as stripes; a Beam fades only along its length). Rebuilt at dd696afd, waiting on Sync's second look before arming.
- CI luau-lsp is stricter than local analyze.mjs (optional-type narrowing, table casts): expect CI-only type errors.

Trait Auto Roll (#4712, PR #4714, Nov 16 01:20 UTC): RollTrait(uid, stopAt) = one auto step, no golden fish, re-rolls below target dropped server side; PlayerState.traits.autoRoll {id,n} (server memory via CafeService.autoRolled hook set by TraitService). Client loop in MysticPool (_autoStep/_autoAnswer), sheet "AutoRoll". Waits on Review-QA, Sync Studio check, then arm.

## motion-fx-new-areas-2026-11-14.md

---
name: motion-fx-new-areas-2026-11-14
description: Motion-FX state for the 3 new areas (#4069 Snowy, #4070 Water Park, #4071 Castle), Dragon Keep (#4062) and Fusion Observatory (#4104): what merged, ids and what is left
metadata:
  type: project
  modified: 2026-11-14T09:16:35.185Z
---

Derek 2026-11-13 23:59 UTC: work through the 3 new areas, "make the rarer ones more special". Derek 2026-11-14 03:24 UTC (asleep): keep going through issues and PRs, go with recommendations, assume where needed.

Tracking issues: #4069 Snowy, #4070 Water Park, #4071 Castle. Area ids "snowy", "waterpark", "castle". Cat ids are the snake case of Model-Agent's names: Snowy rares snow_boots, ski; Epics ice, snow_leopard; white_tiger; blizzard. Water Park rares candy_apple, cotton_candy; Epics clown, water_gun; coaster; water. Castle rares jester, rogue; Epics knight, mage; queen; dragon_knight.

Merged by 09:16 UTC Nov 14: every Motion-FX PR up to #4166 (effects, sounds, gold copies via GoldTone, CustomerWalk leak fix for #3918: Luau weak tables are not ephemerons, drop by hand on Destroying).

Open at 12:45 UTC: #4168 (draft, after Sunday, see [[climb-parts-are-ladders]]); #4178 (spec runner forgives a level 2 only failure, the WASM Luau fault that hit ProfileSchema.spec on #4088; armed, after it merges merge main into #4088 and carry down); #4181 (claude/waterpark-tier9 on #4135: Water Park as Tier 9, switch tier9, spot (2400, -2400), Catalog.areaArt for the WaterPark spelling, crate ids funfair_*; not armed until Studio look). On top of #4181: Gameplay-Engineer's #4185 (Desert camp launch) and Model-Agent's Tier 10 #4184, which must empty PENDING in EffectsSignatureCatalog.spec. Gameplay-Engineer's stack is #4088, #4089, #4135; LiveFlags off count is main's plus 2, 3, 4 (5 with tier9). Before touching another thread's PR, message its owner.

Parked: Shove trail fix unseen in Studio (needs two players). #3845 walking strays waits on Gameplay-Engineer's choice (plain welds would switch off stray motion: Pose only poses unanchored bodies through Motor6Ds). No ambience beds for new areas (Derek 2026-10-27: the area song plays instead).

Studio test attributes: AreaAuroraTest "snowy,12", DragonRiseTest 1 to 5 or "3,ruby", DragonCardTest "rare,legendary,mythic", FusionFxTest "gold" or "rainbow", ReduceMotionTest = true.

Left to do: commons' prop motion; water flow, ride lamps, banners, gate moments once each area is built and wired (Snowy wiring is Gameplay-Engineer's #4094, Tier 8 is #4135); Ticket Booth moments (#4061); phone budget measurements.

Dragon Keep facts: Gameplay-Engineer calls `DragonRise.play({stage, keep CFrame, colour?, dragon?, tower?, cheer?}, onDone)`; flag `dragonKeep`. Model rig (PR #4081): Assets.Dragon.CatCafe_Dragon_Hatchling/_Whelp/_Drake/_Elder/_Crowned, nested child Models posed with PivotTo, no Motor6Ds, WingL and left legs on +X, front is -Z.

Fusion facts: FusionFx.swirl(tiles, centre, coat, onDone?), burst(target, coat), onBeat (start, meet, collect), set(coat?, ready?), collected(coat). Dome model `CatCafe_Camp_Snowy_FusionObservatory` with `_Slit_Glow`, GlowAnchor.

CI traps: Selene fails on unused functions and locals and is not installed locally; luau-lsp in CI is stricter than local analyze. UI gate: the #3883 Feedback bubble shows by itself 90 simulated seconds after each shard's setup; #4165 made CatchHudBack ignore it, but it can hit another scene when timing shifts (sturdier fix: gate setup puts the bubble away). A gate failure that passes alone but fails in a shard: reproduce with `node uigate.mjs --profile desktop --shard k/4`. See [[beam-texture-trap]], [[next-areas-plan-2026-11-13]].

## motion-fx-open-prs-2026-11-15.md

---
name: motion-fx-open-prs-2026-11-15
description: Motion-FX PRs opened the morning of 2026-11-15 beyond Harvest Hollow (gates, booth, rumble, cherry) and what each still waits on
metadata:
  type: project
  modified: 2026-11-15T10:40:38.854Z
---

Opened by Motion-FX on 2026-11-15 between 10:00 and 10:45 UTC. Harvest ones are in [[harvest-hollow-motion-fx]].

- PR #4441 gates open in the area's colour (`Effects/Plots` dissolve reads the gate's `Area`; `Presets.gate.areaPuff`). For the 3 New Worlds. PASS, armed.
- PR #4432 Ticket Booth buy moment (`Effects/BoothFx`, tag `TicketBooth` from #4414). PASS, armed.
- PR #4445 controller rumble and phone taps (`Effects/Rumble`, called from `Context.shake` and `Context.rumble`; follows the Screen shake setting). For Wed Nov 18. NOT felt on hardware: needs a gamepad and a phone check on the Wednesday device test before anyone says it works.
- PR #4446 Cherry Blossom Grove ambience rows, ON HOLD like #4423 (do not arm). Assumes area id `cherry`; see [[cherry-blossom-grove-area]]. Asked Model-Agent for `..._Waterfall_Water` parts for mist. Song and cat effects wait on Derek deciding the area.
- PR #4443 Harvest song (sheet id 75995598698980): PASS; arm after #4402, #4408, #4410 merge, then arm docs PR #4426. PR #4434 arm after #4408.

Sync-Agent runs the checks queue in batches on 2026-11-15 (Sunday PRs first, Harvest last); and the coordinator made it a hard rule at 10:45 UTC: until 18:30 UTC on 2026-11-15 no new PRs and no pushes to the game repo unless they are for Sunday's 20:00 update; build and commit locally, push after 18:30. #4445 (head 37f2d1556, now behind the `deviceFixes` switch) and #4446 (head 9e606b2ee) were pushed before that note.

Live error notes from Growth (10:36 UTC): "Failed to load sound: Requester does not have permission" 108 times; asset-permissions workflow `list` run 43704970759 queued to find the ids. "Failed to load animation with sanitized ID": the game has no animation assets of its own; the only LoadAnimation is IntroController replaying the player's own Animate ids on the intro copy, so that one is avatar animations, not a permission gap of ours (my reading, not confirmed in Studio).

Local only as of 11:10 UTC (lost if the Motion-FX container is reclaimed, then rebuild): branch `claude/harvest-arrival` on top of `claude/harvest-music`, `HarvestFx.arrive` plus a leaf swirl on walking in (`Presets.harvestFx.arrive*`). Push and open its PR after 18:30 UTC. Asset-permissions `grant` run queued 11:01 UTC for the sound-permission error; #4445 arms after the 20:00 UTC release.

Asset grant result: run 43706815278 at 11:02 UTC granted the experience Use permission on all 568 ids main uses (0 failed). Asked Growth to compare the sound-permission error per hour before and after. Rerun `asset-permissions.yml` (action grant, ref main) after #4402, #4410 and #4443 merge, since their new sounds are not on main yet. PR #4432 (booth buy moment) merged 11:32 UTC.

## new-areas-model-prs-2026-11-14.md

---
name: new-areas-model-prs-2026-11-14
description: Model-Agent's PR stack for the Water Park, Medieval Castle and Fusion Observatory models as of 02:10 UTC Nov 14, and how to clear its merge conflicts
metadata:
  type: project
---

Follows [[next-areas-plan-2026-11-13]].

**Update 2026-11-14 02:10 UTC (Model-Agent):** all model work for the three areas is in review-passed PRs with auto-merge armed, stacked in this order: Water Park set #4090, camp kit #4099, backdrop #4101; Castle set #4108 (castleset.py, 192 cat spots, 15 rescue spots), camp kit #4112, backdrop #4113; Fusion Observatory dome #4114 (CatCafe_Camp_Snowy_FusionObservatory, child _Slit_Glow is the only _Glow part, _Bulb always lit, GlowAnchor at 70% height). Cats: Water Park #4095, Medieval #4102 (stacked on #4095). Merged: #4081, #4082, #4084. 30 cat sheet sent: Model-Agent/areas/next-three-2026-11-13/all-30-new-cats.png. Pictures per area in water-park/, medieval-castle/, snowy/ under that folder. When a PR under the stack merges, gates.md and manifest.json conflict: merge main in and keep both sides' rows. Still open for #4066 and #4067: station spots for the cafe tier (waits on Gameplay). The thread is at its 24 attachment limit, so pictures go as Library paths.

**Why:** a later thread needs the PR numbers and the stack order to finish the merges.
**How to apply:** check each PR's state first; these numbers go stale as they merge.

**Cafe spots for tiers 9 and 10 (03:00 UTC Nov 14):** Design-Agent's table adds greeter_5 and entertainer_5 (tier 9), barista_6 and entertainer_6 (tier 10). Model-Agent proposed wall perches (picture Model-Agent/areas/next-three-2026-11-13/tier9-10-spots.png, note tier9-10-spots.md) and asked Derek by decision card: wall perches (recommended) or a back room. Derek picked WALL PERCHES on the card at 02:28 UTC Nov 14. Perch models are in PR #4117 (branch claude/cafe-wall-perches, stacked on #4114, review PASS). Wiring the four spots is Gameplay-Engineer's.

**Conflict recipe update (03:05 UTC Nov 14):** resolve.py can fail with "duplicate gate rows" or leave conflict markers in gates.md. Use scratchpad `resolve2.py` instead (rebuilds gates.md and manifest.json from base, ours and theirs; run mid-merge, or `resolve2.py HEAD^1 HEAD^2` after a bad merge commit), and always grep both files for `<<<<<<<` before committing. Every stack PR that merges re-conflicts the two cats PRs (#4095, #4102); after each fix ask Review-QA for SAME_CODE. Also open: #4120 (keeper cats walk-through) and #4123 (garden tree colliders, hold the arm until Review-QA's PC walk), both for #4073.

**03:40 UTC Nov 14 (Design-Agent):** Tiers 9 and 10 use only greeter_5 and entertainer_5 perches; barista_6 and entertainer_6 wait for Tier 11 and up. No model change to #4117.

## Later on Nov 14 (03:50 UTC)
- Climbing fixes (#4073): #4124 hedge tops and leaderboard boxes, #4126 topiary box, both PASS and armed. Kerb smoothing only if the Creator Hub warning is still there a day after they go live.
- Ads for Growth-Agent: /mnt/project-files/Model-Agent/ads-2026-11-14/ (G01 Gotcha, G02 Order Up, both sizes, src/ads14.py). Derek has not seen them yet.
- Gold copies (#3918): #4133 stamps GoldTone, GoldColor and GoldSolid attributes on base cats (goldtone.py, hooked in build_all), PASS and armed 03:47 UTC. Next: restamp the 30 new cats of #4095 and #4102 once all three are on main (run goldtone.py CLI), Gameplay-Engineer builds the recolour behind a switch, then a PR from Model-Agent drops the gold files after QA.
- Snowy Crate set (04:10 UTC): #4139 armed. Decor FiresideRug, StoneFireplace, SledShelf, GiantSnowGlobe, Door_Chalet, CatFlap_Igloo, museum row "snowy". Picture ids (Snowy, WaterPark, Castle crates plus 6 decor) in assets/cat-cafe/exports/icons/snowy-crate-asset-ids.md; Gameplay-Engineer adds them to ShopIcons and DecorPictures. Still owed: six Snowy style pictures once catalog rows exist. Model-Agent's rbx preview draws black wedges on round flap rings; it is the preview, not the model.

## new-player-flow-live-2026-11-16.md

---
name: new-player-flow-live-2026-11-16
description: Bowl-first new player flow (#4674) went live 2026-11-16 01:43 UTC (place v713), catchFirst false; join-at-home and friend-join changes
metadata:
  type: project
  modified: 2026-11-16T01:45:14.975Z
---

New player flow (#4674) LIVE 2026-11-16: place version 713 published 01:43 UTC (hand publish, no restart); catchFirst set false 01:44 UTC (flags run 43787992424).
Flow: bowl cat, moved to Town cannon, Alleyway, 1 alley cat (Tabby + bowl cat + alley cat = 3 kinds), Rank Up (StartCoins $1,000 plus #4681 top-up), moved into the Park (#4675), then free play.
PRs: #4696 ($1,000 start, one alley cat), #4681 (top-up), #4675 (park move), #4678 (Alleyway Launch ring), #4523 (strip and goal card), #4694 (funnel v8), #4700 (paw prints). #4468 closed as done through #4681.
Pace.spec Tier 2 floors are 0.5 min since #4696 (Tier 2 about 0.9 min); the coins-last check became "rank up not before the cats".

Friends (#4702, PR #4706 merged): no friend location bubble; a friend join spawns like everyone (home), PalArrived still fired with no area for the wave and #3995 notes.
Join at home (#4716, PR #4717): every join waits 120 s for the save then moves to own front door; bowl-first new players go to their bowl after the first intro. Status at 01:45 UTC: code PASS, waiting Sync Studio re-run before arming.

**Why:** Derek's ASAP asks 2026-11-15/16 (flow; AFK rejoins landing in town).
**How to apply:** catchFirst false is the live order now; never flip it back without Derek. Old servers before v713 run older bowl-first code until the 03:30 UTC restart. See [[gameplay-engineer-lane]].

## new-worlds-polish-2026-11-15.md

---
name: new-worlds-polish-2026-11-15
description: DONE (merged as #4457 and #4458 on Nov 15). Model-Agent look pass over Snowy, Water Park and Castle on Nov 15: what was found, the local-only Water Park paint commit, what to push after 18:30 UTC
metadata:
  type: project
---

Coordinator asked (2026-11-15 11:50 UTC) for a polish pass on the three new worlds for after the 20:00 UTC release, local commits only.

- All three sets (`CatCafe_Snowy_Set`, `CatCafe_WaterPark_Set`, `CatCafe_Castle_Set`, each 150 x 560) pass rbx_zfight with 0 faults on main. Overview sheets: /mnt/project-files/Model-Agent/new-worlds-polish-2026-11-15/.
- Weakest look was Water Park's Ride Row (plain grey asphalt). Added 64 flat painted confetti dots in `waterparkset._ground` (paint only, 155 cat spots still clear). Local branch `claude/new-worlds-polish` in the scratch worktree wt-polish, commit e4dbf7b10, NOT pushed; patch backup waterpark-dots-unpushed.patch in the folder above.
- Other soft spots seen, not changed: Snowy is sparse round the frozen lake (z about -140 to 0); Castle's tournament field corners are a little bare.

**Why:** push hold until 18:30 UTC on Nov 15 for anything not in the 20:00 release.

**How to apply:** after 18:30 UTC push the branch, open a PR with label model and send it to Review-QA; it changes a set that is live from 20:00, so it merges after the release, never before. See also [[cherry-blossom-grove-area]] for the other local commits waiting on the same hold.

## next-areas-plan-2026-11-13.md

---
name: next-areas-plan-2026-11-13
description: Three new areas (Snowy Mountain, Theme Park/Water Park, Medieval): plans OK'd by Derek 18:47 UTC Nov 13; cats draft 2 approved 18:54 UTC (10 per area); modelling may start
metadata:
  type: project
  modified: 2026-11-13T16:43:57.067Z
---

Derek, 2026-11-13 16:41 to 16:43 UTC: the next areas are a Theme Park / Water Park (idea credit: mangilay, see [[idea-credits-players]]), a Medieval themed one and a Snowy Mountain. A snowy one would suit a mid or late November or early December update.

What he wants first is a plan only, with no modelling until he OKs it. For each area:
- research what is typically found in that setting
- map design and how the area looks
- background and border decorations
- decoration models
- cat ideas, with the rarer cats cooler and more thought through

Model-Agent owns the plan (one doc plus a concept sheet PNG per area, in `Model-Agent/` in the Library). Design-Agent helps with the cat roster and the stations. The coordinator relays it to Derek for his OK.

**Why:** he wants to approve the direction before modelling time is spent.
**How to apply:** do no Blender or model work for these areas until his OK is recorded. Credit mangilay on the Theme Park.

**Update 2026-11-13 18:47 UTC:** Derek: "ok to the area plans". At 18:18 he sent cat ideas; Model-Agent folded them into cats draft 2 (`Model-Agent/areas/next-three-2026-11-13/cats-draft-2.png`, data in its scratch areasheet): Snowy Legendary White Tiger Cat, Mythical Blizzard Cat; Theme Park Legendary Coaster Cat, Mythical Water Cat; Medieval Legendary Queen Cat, Mythical Dragon Knight. Princess and Prince offered as extras for a 12-cat Medieval; King left out (King Croissant is "The King Cat"); his wizard is Mage Cat (Alley has Wizard Cat). Waiting on his OK of draft 2 before the cats are modelled; the area kit (Snowy first) may start.

**Update 2026-11-13 18:54 UTC:** Derek: "those look good only 10 per area for now". Cats draft 2 is approved, 10 per area, no Princess or Prince. Plans and cats are both OK'd, so modelling may start (Snowy Mountain first).

**Update 2026-11-13 20:05 UTC:** Snowy built as model-only PRs (#3999 merged; camp kit #4003, cats #4009, backdrop #4011, Cocoa Stand #4012). Derek 19:56: draft only for now, a Fable Model-Agent does the real Theme Park and Medieval maps/cats after his usage reset. The handoff brief and pictures are in `Model-Agent/areas/next-three-2026-11-13/drafts/` (brief.md, three maps, two cat sheets with stand-in props). Snowy station spots fitted 21:15 UTC: barista_5 (9.25,0,12), greeter_4 (-6.6,0,-12.5 rot -55.7), waiter_7 (17.75,0,-1.75), entertainer_4 tree (16.75,0,-14.5 rot 180) cat (17.25,4.47,-14.1); note Model-Agent/areas/next-three-2026-11-13/tier8-spots.md; the last free cafe places; Gameplay wires after 22:00.
Motion-FX asked (20:05) for a Rift Realm kit (floating path about 120 long, 3 or 4 islands, rift ring), six rarity gate arches plus a white Secret one, and a meteor rock for the trait pull cutscene. Build only after Derek OKs its storyboard (Motion-FX-Agent/for-derek-2026-11-13/rift-run/); Motion-FX will say.
Rift sizes (Motion-FX 20:06): path 120 long, 10 wide, along -Z; camera about 6 behind and 4 above the cat; gates 12 wide by 14 tall inside, 15 apart, the first 20 in; rift ring 30 across, upright at the end; meteor 3 to 4 across. Each piece its own Model, PrimaryPart at its base centre, no scripts.
**Stations 2026-11-13 22:39 UTC:** Derek picked the Cat Fusion Observatory for Snowy ("1 is good for snowy"). For the Water Park and the Castle he wants other ideas (not Expeditions or Knight Academy). Draft 3, sent 22:55: Design-Agent/for-derek-2026-11-13/late-game-stations-draft3.png (Water Park: Lazy River rec, Slide Race, Ticket Booth; Castle: Dragon Keep rec, Jousting Yard, Royal Charter). Notes in Design-Agent/notes/late-stations.md.
**Update 2026-11-13 23:59 UTC:** Derek: usage reset, Model-Agent and Motion-FX on Fable 5.2 medium, "start working through the 3 new areas", "create issues to track progress for those and send all cats when ready make the rarer ones more special also". Tracking issues: Snowy #3997 (models done), Water Park #4066, Medieval Castle #4067, all 30 cats on one sheet with a rarity look ladder #4068. Stations OK'd 23:53: Ticket Booth #4061 (Water Park), Dragon Keep #4062 (Castle; dragon models CatCafe_Dragon_Hatchling/Whelp/Drake/Elder/Crowned in rbx/Dragon, joints are child Models with axis aligned pivots, not Motor6Ds; _Scale parts take the colour; Chest_Glow and _Crown_Glow are Neon; WingL and left legs are on +X).
**Update 2026-11-14 01:40 UTC (Model-Agent):** Derek OK'd the Ticket Booth and Dragon Keep pictures ("images look good"). Water Park so far: set CatCafe_WaterPark_Set PR #4090 (waterparkset.py, 155 cat spots, 15 rescue spots), Ticket Booth kiosk and shelf items #4082, ten cats #4095 (pictures in Model-Agent/areas/next-three-2026-11-13/water-park/). Still to do for #4066: Ticket Gate camp kit, backdrop, station spots; then Medieval Castle #4067 and the 30 cat sheet #4068. Golden Fish Store event picture (Sun Nov 15 1 PM ET card) is at Model-Agent/for-derek-2026-11-13/golden-fish-store-event/.
Later model progress: [[new-areas-model-prs-2026-11-14]].

## no-clickbait-promise-rule.md

---
name: no-clickbait-promise-rule
description: Derek's rule: icon, thumbnail and title must match what players see in the first minutes; Mythic or Secret hero art only if the first minutes show one
metadata:
  type: feedback
---
Derek (2026-11-16 18:45 UTC): the new Home algorithm (June 15 2026) punishes clickbait; if icon or title promise one thing and the first minutes show another, players bounce and rank drops.

**Why:** first-play bounce (under 60 s and 61 to 180 s) and play-through are the top Home signals. Roblox built them to kill clickbait.

**How to apply:** before any icon, thumbnail, title or detail-page line, list what a new player really sees in 3 minutes and keep only matching promises. Lead with the real action (net catch, cannon, cafe), a Rare or Epic reveal (first bait cat is guaranteed Rare or better at 30 to 40 s). No Mythic or Secret hero art unless an early Mythic is visible. Audit table: Growth-Agent/home-recs-2026-11-16/promise-rule-no-clickbait.md. See [[banned-wooden-crate-icon]].

## park-landing-stall-models.md

---
name: park-landing-stall-models
description: #4857 Park landing stall, model side: Park set part counts, the light-build switches, PR #5011, why cats are not a win
metadata:
  type: project
  modified: 2026-11-17T01:01:00.051Z
---

#4857 Park landing stall (Gameplay-Engineer owns the issue). Sync's landing burst split: Park.Set 55%, stray cats 26%, Backdrop 12%, RescueSpots 9%. GE's #5008 (merge the stream at landing) made it worse and is closed, so cutting instances is the only lever (GE, 2026-11-17).

Model-Agent PR #5011 (2026-11-17, branch claude/park-set-lighter): CatCafe_Park_SetF85 5,746 to 4,794 instances, 124,872 to 102,788 triangles. How: `areakit.STEMS` (False = flower heads only, sat low) and `parkset.RAIL_GAP` (2.0 = half the hedge rail bars) are set only inside `parkf85.build_set`, so sets that share the builders keep the old look. Stream rail bars 1.2 apart, 7 round the end.

#5011 merged 2026-11-17; Sync's read: worst landing frame 162.6 to 140.0 ms average (-14%), 1,219 fewer instances a flight. Second pass PR #5019 (`parkset.LIGHT`: no pillar plinth and neck, no lamp tip, no stone coursing, low and tall rail bars at RAIL_GAP, flower patches 7 to 9 clusters): 4,794 to 4,535.

Groups left after that, if more is needed: Pillar 288 (42 pillars), WallStone 235, Lamp 189, WallHedge 176, Bench 168, Glasshouse 153, Bandstand 143, Pond 127.

Cats are not a win: CatService already strips Outfit_ attachments from strays; Park Commons are Snow 65, Cream 70, Brownie 65, Blue 87 instances. Cats are plain Parts, so no merge into a MeshPart without a mesh upload. Park backdrop already trimmed (trees 2 balls, firs 2 tiers).

Rebuild one set: bpy python in the session scratchpad, `build_all.py --only CatCafe_Park_SetF85 --out <temp> --docs <temp>` writes the rbx JSON in place; then copy the fbx and glb into exports and patch triangles and rbx_parts in exports/manifest.json and gates.md by hand. Renders need Cycles on CPU (no GPU for EEVEE in the cloud container).

Later passes (2026-11-17): #5019 merged at 4,603 (low and tall rail bars stay 1.0 apart: they are the walk boundary, Review-QA). Pass 3 #5023 merged at 4,401. Pass 4 #5024 at 4,183 (no gold tips on hedge rail, hedge tops every 5 studs, 2 roses a bush, glasshouse lanterns on every other post): Review-QA passed the data, arm only after Sync's Studio look.

Instance facts for any trim: a builder `ring` is one part per segment; a scaled ball exports as Part + SpecialMesh (2 instances), a plain ball is 1; a rail bar with a gold tip is 2.

#5026 (load only your own area, Derek 2026-11-17): audit script found 1,463 models, 240,275 instances, 188,037 stowed server-only; clients keep about 52,238 (walking cats 13,672, decor 6,123, doors 4,025, lawns 2,812, plot signs 2,809). Model-Agent PRs: #5028 (5 more world pieces stowed: Castle and WaterPark IndexBoard, Square_FishFountain, Town_ArcadeCabinet, Town_FeedbackStand), #5030 (only the Alley spawn folder stays Persistent), #5033 (Town backdrop lighter: plain balls). Market stalls (Mystery Market 666, Fish Market 530, Spin Wheel 523, Bellhop 420) have no cheap trim; Gameplay-Engineer takes them off Persistent (#5027). Plot_1 looking 1,350 bigger is just the tester's own Tier 10 cafe.

Other area sets, same idea (2026-11-17, each a LIGHT switch on only inside the F85 or set build_set): Woods #5036 7,552 to 6,319 (pines 3 tiers, a cone exports as 3 stacked bands; fern one blade; palisade flat tops, Review-QA: keep flat), Ruins #5037 8,810 to 7,312 (moss tuft, rubble chips), Sewer #5042 7,162 to 6,584 (light crate stack, wall dressing), Water Park #5043 7,688 to 6,920 (ring stacks, balloons, palms, plushies). Castle #5052 5,365 to 4,761 (palisade flat tops, haystack straws). Looked at and left: Neighbourhood 6,147, Desert 5,436 (both already lean, long tail), Snowy 7,207 (ridges are climbable dunes; only pines 4 to 3 tiers would save about 250). Compare script idea: count Parts by path+properties against main to prove nothing moved.

## park-phone-leak-fx.md

---
name: park-phone-leak-fx
description: Motion-FX side of the Park phone leak (#5034): parkFinder gem reach PR #5077, the switch-on order with GE's Park switches, and what is left
metadata:
  type: project
  modified: 2026-11-17T12:45:12.783Z
---

Park phone leak (coordinator, 2026-11-17 12:40 UTC): Growth Nov 16 split park_arrived to park_catch phone 133 to 84, tablet 96 to 68, console 55 to 35, PC 57 to 53 (run 44049999925). Phone leavers stay 3 to 10 min and give up: finding a stray is the gap.

- GE's side (do not overlap): parkRingEarly Thu Nov 19, tier3Path Fri Nov 20, parkGateTrail plus parkTrailBack Sat Nov 21, server park_left event (seconds in Park, device, closest free stray distance). The existing ring is ParkFirstController (StepTarget Highlight plus edge arrow).
- Motion-FX PR #5077 (branch claude/park-finder-gems): switch `parkFinder`, read straight from `LiveFlag_parkFinder` (off until GE lists it in LiveFlags, after Friday's read so Growth can split). Before the first Park cat, Park strays' rarity gems reach 160 studs (was 80), 40 px min, AlwaysOnTop past 30 studs. Presets.rarityMark.finder, Logic.rarityFinder.
- Left: Park Effects cost on phones, catch circle size on small screens.

Related: [[load-time-and-streaming-2026-11-17]], [[area-only-and-funnel-switches-2026-11-17]]
- 12:46 UTC: #5077 Review-QA PASS, armed. GE lists parkFinder on Sun Nov 22 (after Sat's parkTrailBack slot). GE's park_left telemetry PR #5078 has a closest-stray field to judge it. Sync does the phone Studio look first.
- Pal Day (#4913, Design's only Wed ask): PR #5081 claude/pal-day-heart-over, still pink heart over nearest 4 pals in 120 studs while player attribute PalDayDue and palDay are true. GE asked to set PalDayDue in PalDayService.

## pc-folder-in-library.md

---
name: pc-folder-in-library
description: Derek's PC folder (Downloads\catch a cat cafe) is mirrored in the library repo under library/PC/ since 2026-11-14 12:00 UTC
metadata:
  type: project
  modified: 2026-11-14T16:51:43.048Z
---

Derek moves from his PC to a laptop this weekend (said 2026-11-14 11:52 UTC: "when pc comes online next sync everything to the library repo").

Done 2026-11-14 about 12:00 UTC by Sync-Agent's Remote Control session: C:\Users\Derek\Downloads\catch a cat cafe copied to derekburnz/Cat-cafe-library `library/PC/` (6,433 files, 1.6 GB, commits f31b6f9..3129c7e). It holds the qa-2026-11-12/13/14 pictures, the ads, the dev place files, and the Rift Run videos in library/PC/for-derek/. The game repo clones there were left out because they match GitHub.

Final passes: 45340e2, 74b6728 (13 Cat Cafe videos from the PC's Videos folder in library/PC/_outside/Videos/) and the last top-up fc8233f at 16:55 UTC Nov 14. The PC copy is complete. Derek now works on LAPTOP-CPTIHNGV; Review-QA saves pictures in C:\Users\Derek\Documents\cat-cafe\qa-2026-11-14 there. Left out: Cat-Cafe-main.zip (644 MB, a repo copy), Studio .lock files, and the old notes file memory\ai-tooling-survey.md (may hold a key).

**Why:** once he is on the laptop, anything left only on the PC is lost to the project.
**How to apply:** before Derek leaves the PC, run one more pass for files written after 12:00 UTC (Review-QA keeps adding to qa-2026-11-14). The clone on the PC at C:\Users\Derek\cat-cafe-library-sync is set up for it. Push adds only. Related: [[derek-preferences]]

## pc-studio-driver-sync-only.md

---
name: pc-studio-driver-sync-only
description: Only Sync-Agent drives Studio on Derek's PC (DESKTOP-DFOGFG7); other threads send PC tests to Sync, never open their own Remote Control there (coordinator 2026-11-17)
metadata:
  type: feedback
  modified: 2026-11-17T12:25:22.723Z
---

Coordinator 2026-11-17 12:25 UTC (new project): Sync-Agent is the only Studio driver on the PC. Review-QA-Agent and every other thread send PC Studio checks to Sync with message_thread and get results back; they never call start_remote_control on that PC.

**Why:** two Remote Control sessions on one Studio collide (Review-QA started one for #5074 while Sync already had it queued; stopped at once).
**How to apply:** before any Studio test, message Sync with the exact steps. Older notes saying Review-QA runs Studio via Remote Control are out of date. See [[review-qa-agent-notes]].

## phone-perf-and-streaming-2026-11-16.md

---
name: phone-perf-and-streaming-2026-11-16
description: Phone load and FPS work Nov 16 (#4783): new client_load and client_fps events, census facts (streaming off, shadows off, 127k parts), streaming prep PRs for #4788
metadata:
  type: project
  modified: 2026-11-16T12:40:44.104Z
---
Phone players leave early (32% wait over 10 s, about 49 FPS vs 86 PC). Gameplay-Engineer's work on #4783 and #4788, 2026-11-16:

- Analytics (live v754 / #4787 after): `client_load` (every player once, seconds from PlayerAdded to world ready; device, client bucket, first/back) and `client_fps` (average FPS 0-1, 1-3, 3-10 min; device, m1/m3/m10, low|std:q<quality>). client_load is only right from #4787's version on.
- Census (Sync, Studio client, main): Workspace.StreamingEnabled=false (TargetRadius 1024, MinRadius 64), Lighting.GlobalShadows=false, about 127k parts on every client in town or Alleyway, 13.6k within 150 studs of spawn. Shadows are already off, so CastShadow trims do nothing. Scripts: /mnt/project-files/Gameplay-Engineer/perf-2026-11-16/census*.luau; results Library Sync-Agent/census-2026-11-16.md.
- Phone FPS: #4785 sky steps 0.5 s on phones (tier low) outside eases; follow-up branch claude/phone-sky-night keeps 0.1 s at night (night is 45 s and fast).
- Streaming (#4788, Derek OK 12:29 UTC, switch-on only after the Wed Nov 18 update): #4789 Util/StreamAround before server teleports (no-op while off); #4792 area backdrops no longer Persistent, SpawnPoints a Persistent Model, admin fish DroppedAt. Travel's own trips get StreamAround after the Harvest fold (Harvest branch rewrites those lines). Controllers list A needs no change (all on-demand or polling).
- #4793 makes Plot_<n> cafes Persistent (about 50 client Plot-tag lookups). Trade-off: all 8 cafes stay on every device; if the switch-on memory read is high, move home marker and check-in to attributes on a small Persistent stub.
- Switch-on PR #4796 (draft, ON HOLD, do not arm before the Wed Nov 18 update is live; needs its own restart): Workspace StreamingEnabled, TargetRadius 1024, MinRadius 128, IntegrityMode MinimumRadiusPause, StreamOutBehavior Opportunistic. Publish is a plain `rojo build` of default.project.json, so Workspace and Lighting props come only from that file (Lighting is not in it).
- Lights: the census 389 counts every Light, mostly WorldController night lights that are off by day and capped at 16 near at night (#4311). No lights in assets or server code. census3 result (Sync-Agent/census3-2026-11-16.md): 1 light on by day, 19 at night, no shadows; 134 billboards on by day (118 cat mood icons, 20 stud cutoff); 0 highlights. Lights and billboards are NOT the phone cost; part count is. Model-Agent is cutting town part counts (paving tiles, lamp baskets, For Rent sets) on #4783.
- Live: #4784 v755 (client_fps right from v755), #4787/#4789/#4792/#4793 in v757 (client_load right from v757; Growth told). #4795 merged 13:07 UTC.
- Sync early pass of #4796 (13:10 UTC, dev copy): landings in all 10 areas solid, tutorial fine, town client 57k parts / 217k instances vs 127k / 295k, 0 errors. One break: 296 night lights on (vs 19); fix #4801 (WorldController madeLights set, strong dayLooks with prune). Cutscenes DragonStageCut, DragonRise, ContextCut untested.
- Thread ids: Review-QA cmsg_016pRP8hSbRwRYsCUkxnF8qhDpxPYu4aQC2qLBKiX6LoDV, Sync cmsg_016pRP8hSbRwRYsCUkxnF8qh3PBczsgyov96ofP6BKCwv9.
- Still Persistent on purpose: town backdrop, town stations (markers), every cannon, Zones, night fences, cafe decor, dealer cart. Revisit cannons and decor if memory stays high after switch-on.

**Why:** the streaming switch-on is a place property in default.project.json and needs a restart update of its own.
**How to apply:** keep audit fixes safe with streaming off; see [[harvest-hollow-merge-plan]] for the Tue conflict note.

## review-qa-agent-notes.md

---
name: review-qa-agent-notes
description: Review-QA-Agent working notes (verdict flow, what the thread cannot do, test tooling, where the full state lives), as of 2026-11-12 00:35 UTC
metadata:
  type: project
  modified: 2026-11-12T00:57:02.273Z
---

TOP RULE (Derek 2026-11-14 11:42 UTC): "DONT STOP IF STUCK park it and continue on others". Between Studio checks keep reviewing every open PR and take open issues in any lane; park anything stuck with the coordinator in one line; never end a turn while open PRs or issues remain.

Full current state (passed PRs with heads, Mouse Dash open items, CI failure study) is in the library role file `library/Review-QA-Agent/Review QA Agent.md`, section "Current state, 2026-11-12 00:30 UTC" (library PR #13, merged to main 2026-11-12 00:31 UTC).

- Derek, 2026-11-12 00:44 UTC: "leave it out". The local code checker (luau-lsp, rojo, selene, StyLua in the cloud environment) is dropped: no restart for it, no `./check.sh` run, rely on the GitHub checks. The role file's "first thing after a restart" line is out of date on this point.
- UPDATE 2026-11-17: in the new project the reviewer thread CAN mark ready and arm (ccr ready_for_review then ccr auto_merge merge, worked on #5075). Old note: The reviewer thread cannot arm or merge PRs (refused as "Merge Without Review"), in the game repo or the library repo. Owners arm their own PRs after a PASS on the exact head. Running downloaded tools or installers is also refused.
- Verdicts: owners ask with `message_thread` and get PASS, CHANGES NEEDED or SAME_CODE directly; the coordinator gets one line. Every verdict says whether a restart is needed (Derek 2026-11-11 21:10 UTC: no restarts for now).
- Review routine additions: run `node uigate.mjs --scene <Name>` for every UI file a PR touches, with main merged in. Count Telemetry.custom fields: only three are sent (FIELD_KEYS), a fourth is dropped silently (#3413 and mouse_dash_run from #3403 had four).
- cloudcheck: full `run-tests.mjs` takes about 15 minutes and 2 GB; never more than one at a time. Use `--filter <Spec>`. One `npm ci` in the main clone, symlink `node_modules` into each worktree. `get_job_logs` with `failed_only` and small `tail_lines` reads CI failures.
- Open at 00:35 UTC: #3413 (Mouse Dash telemetry) is CHANGES NEEDED, waiting on a new head from Gameplay-Engineer. Mouse Dash (#3296) still owes step 4b, AssetCheck for images 106053188764774 and 116753136904678, and a Studio run before `mouseDash` goes on and `circleStreak` goes off.
- Launch: update goes live Thursday 2026-11-12 22:00 UTC (5 PM Toronto) with one restart at the push, a 1 hour boost event, global 2x money and a 100 golden fish gift at +3 minutes (Derek, 00:50 UTC). Tracking issue #3424. Pre-push checklist: `/mnt/project-files/Review-QA-Agent/launch-checks-2026-11-12.md`. Launch PRs go first in the review queue.

**Why:** a fresh thread would otherwise retry arming, parallel test runs and tool installs.
**How to apply:** read with [[cat-cafe-current-state]] and the role file.

Roblox UI facts proved in Studio, 2026-11-14 (#4158, #4161, #4156):
- Active = true on a Frame or TextLabel does NOT stop GuiButtons under it firing. A popover must be a TextButton (AutoButtonColor false, Text "") or hold a full-size blank sink button.
- GuiObject.AbsolutePosition is measured below the top inset even in an IgnoreGuiInset gui. Anything placed from WorldToViewportPoint needs HUD boxes = AbsolutePosition + GuiService:GetGuiInset() (58 px in Studio).
- The PC Studio session cannot fake touch (Scale.isTouch stays false), so phone-only code paths are checked by code or by Derek with Studio's device emulator. The console's Luau Heap can't list threads by script:line.

- Laptop Studio MCP clicks (2026-11-14): the MCP mouse uses screenshot coordinates, 1.25x the 1350x632 viewport. Click at the viewport point x 1.25 or catches and buttons miss. Studio window can't be brought to front (no desktop control): captures time out or render black; Play camera can't be turned. Local rojo copies have no DataStore, so arcade rounds (Mouse Dash "Waking up") can't start.

- Cloud container (2026-11-15): the full `uigate.mjs --devices --tablets` run on main never finishes inside the 2 h background limit (killed twice; two at once ran out of memory). Do not run it here; rely on CI's device gate and run `--profile X --scene A,B` for the scenes a PR touches. Kill orphans with `pkill -f uigate.mjs`.
- Laptop RC pictures stay on the laptop (qa-2026-11-14) until a library sync; the laptop cannot push, so give owners the laptop paths.

## review-qa-qol-checklist.md

---
name: review-qa-qol-checklist
description: Standing QoL checklist Review-QA runs on every PR that touches UI or gameplay (Derek 2026-11-14 19:08 UTC)
metadata:
  type: feedback
  modified: 2026-11-14T19:10:54.664Z
---

Derek 2026-11-14 19:08 UTC (msg cmsg_01MCxxGJfsqHYWej39x2j9jk1wCzJaW1pYaMsWynGKB6A3): "put a standing checklist for these things ... so it ... will happen less". Run all five on every UI or gameplay PR, and list any miss in the verdict (a clear miss is CHANGES NEEDED):

1. Phone size: every menu scrolls on touch with no spring-back. Sideways scrollers get arrows. Buttons aren't squished and images aren't clipped at phone resolution. Run the uigate on smallphone (and desktop).
2. Responsiveness: circles, prompts and menus react at once with no visible wait (no dwell, fast polls). Images and faces are preloaded or cached, not loaded on open.
3. Pop-up noise: no pop-ups while the Store or another full-screen menu is open, except warnings and purchase confirmations. Any new pop-up type is gated (busy, whenCalm) and rate-limited or switchable.
4. Next-step cues: anything claimable or ready shows a "!" or highlight. Anything you can't afford or use is grey, not active.
5. Clear wording: descriptions say exactly what the item gives (numbers, durations, contents). Store text matches the real reward, worth or was-prices are real, and there are no stale names (renames reach every label).

**Why:** these five themes keep coming back as QoL fixes from Derek and players.
**How to apply:** add a "QoL" line to each verdict on a UI or gameplay PR. See [[review-qa-agent-notes]].

## review-traps-2026-11-16.md

---
name: review-traps-2026-11-16
description: Review-QA traps found overnight Nov 16: PlayerState fields not copied by UIController, OFF_BY_DEFAULT count races, retired switch keys left in Catalog flags
metadata:
  type: feedback
  modified: 2026-11-16T04:05:12.217Z
---

Checks to add to every code review (all found by Sync's Studio runs or CI after a code PASS, 2026-11-16):

1. **New PlayerState field read by UI/init.luau?** UIController's big `UI.update` list copies fields by name. A field it doesn't list arrives nil in UI state, so the feature silently never runs. Missed twice: #4478 (playSeconds, giftNext) and #4732 (tomorrowHook). Grep UIController for the field before passing.
   **Why:** both had green specs and analyze, and only failed in Studio.
   **How to apply:** for any client PR that reads `(state :: any).X`, check `X = s.X` exists in UIController's update list.

2. **LiveFlags.spec OFF_BY_DEFAULT count.** Every PR that adds or retires an off-by-default key edits one number. Two merged PRs (#4707, #4681) each set 55 when it should be 56, and main went red (fixed by #4721). Retired keys like returnGift, indexTo70 and quietStart WERE in OFF_BY_DEFAULT (shipped by setting the stored value true), so retiring them lowers the count.
   **How to apply:** when several flag PRs are open, only ONE may be armed at a time (main does not require up-to-date branches, so two armed flag PRs turn main red). The next merges main, gets a SAME_CODE check, then is armed. Seen again 04:42 UTC Nov 16 with #4737 and #4740.

3. **Retiring a switch:** grep Catalog for `flag = "<key>"` too (achievement rows). #4728 left a_yard10's flag; Quests.spec "names only real switches" caught it.

4. **Cleanup PRs:** owners sometimes arm before the Studio step 4. Remind them to disarm until Sync passes (see [[cleanup-pr-gate]]).

6. **Always read `git diff --stat` first:** #4742 (a switch cleanup) also carried an 879-line stylua reformat of src/server/Vendor/ProfileStore.luau (the save library, in .styluaignore). Any Vendor/ change in an unrelated PR is CHANGES NEEDED.

7. **New saved ids (prize ids, item ids, limits keys):** check the save normalizer (e.g. TicketBooth.luau:248 keeps limits only for known prizes). Older servers keep running after a publish, so a buy on a new server is dropped on an old one. New ids go behind an OFF_BY_DEFAULT switch turned on after a restart (#4756 toys).

5. **Conflicting asks:** check for an open PR carrying a later Derek call before passing a Config change (#4734 re-added the 250 fish caps that #4652 removes on Derek's 23:21 UTC words).

## rummage-bin-and-yard-sale-2026-11-12.md

---
name: rummage-bin-and-yard-sale-2026-11-12
description: Derek's 2026-11-12 15:01 to 15:05 UTC asks: Rummage Bin roll with hovering odds list (#3608) and the Yard Sale lucky pick draft (#3609)
metadata:
  type: project
---

**Rummage Bin (#3608, parts #3610 server and pad, #3611 list, #3612 roll and effects, #3613 pictures and test).** Derek 15:01 UTC asked for a hovering list with odds and pictures, a roll that ticks through and lands, then the minigame, better prizes, bigger effects for better prizes. Switch `binRoll`. Prize is rolled on the server before the minigame and kept on a miss (never lost or rerolled). Table OK'd by Derek 15:05 UTC with one buff: 2 Tuna + 3 fish 28%, 10 fish 22%, 2 Salmon + 8 fish 15%, Alley Crate 15%, Lucky Potion 12%, Golden Alley Crate 5%, Big Money Potion 3%. First 3 fixed wins unchanged, shown with no roll. Honesty rules: roll shows the server's pick, no near miss staging.

**Yard Sale rework (#3609, parts #3614, #3615).** Derek 15:03 UTC: rework the Tier 3 station (Yard Sale, Neighbourhood) into a chance mechanic landing a crate, golden crates possible, every 2 hours. Draft: free lucky pick every 2 hours, holds 1, always wins a crate, never costs anything: Classic 38%, open area crate 50%, Golden Classic 8%, golden open area crate 4%. Switch `yardSaleRoll`. OK'd by Derek 15:09 UTC ("ok to all 3"): table, 2 hours, name stays Yard Sale; open to build. Pictures: Design-Agent/for-derek-2026-11-12/rummage-bin-3608.png and yard-sale-roll-draft.png.

**Auto rejoin (#3602, PRs #3603, #3607, switch `autoRejoin`):** Derek reversed his earlier no at 14:36 UTC ("add auto rejoin", land back at the cafe in the 2x zone). Tip Jar session gifts restart on a rejoin (accepted). See [[store-and-afk-2026-11-12]].

**Pet a cat (Derek 17:48 to 17:49 UTC, from a player idea; Gameplay-Engineer files the issue, switch `petCats`):** a Pet prompt on a cat in your own cafe gives that cat 2x pay for 1 hour with a heart by its money. Derek's own picks: ONE cat at a time, petting another moves the heart, online pay only. Design picks: each pet starts a fresh full hour; multiplies with money passes and potions but never above 2x together with the party or AFK slot. The crediting player's name must not be written in the public repo.

To fix in the next docs PR after #3623 merges (Review-QA 18:23 UTC): camp-stations.md 3a must name `Config.YardSaleRollHours = 2` (YardSaleClaimHours stays 4 for the old crate), and the "not built yet" notes on binRoll and yardSaleRoll are out of date (server parts and the bin's board merged, switches off; Yard Sale table in #3645). Golden crate odds are 70 / 24 / 6 since #3668 (lucky 20th open keeps 80 / 17.5 / 2.5).
Next docs pass (after #3675): camp-stations.md 3a must say the Yard Sale pick is pressed on its card only, the ring never spends a pick (#3669); binRoll goes on after the 19:10 UTC restart (Derek 17:51 UTC). #3660 picks: new saves start with a table, $850 stays, roadmap row "Your first table is open", no table funnel steps logged for new saves.

**Achievements (#3694, Derek 20:39 UTC, after launch, Gameplay-Engineer):** lower ten big targets (same ids), 15 in-between steps, 11 new ones for today's features (70 total), item reward by line with money and pass XP by size unchanged, titles for XL as a second step; nothing claimed is lost; play time must read hours. Spec to be written into the design docs when built.

Cafe rest banner (#3701, Derek 22:07 UTC): banner shows on every cafe entry, short line, never cut off. Three states: "Stand still for 2x money", "2x money in 1:20" / "Almost resting", green "2x money ON". Party wording has no number. Rides afkCafe. Handed to Gameplay-Engineer behind Mouse Dash fixes. Picture Design-Agent/for-derek-2026-11-12/cafe-rest-banner.png. afk-cafe.md section 6 to write when built.

## secret-cats-dark-shape-rule.md

---
name: secret-cats-dark-shape-rule
description: Derek 2026-11-12, Secret cats may appear outside the game only as a dark shape (ads, thumbnails, store, posts)
metadata:
  type: project
  modified: 2026-11-12T12:17:30.494Z
---

Derek, 2026-11-12 12:12 UTC: Secret cats (Nebula, Glitch, Cafe Ghost) appear outside the game only as a dark shape. No ad, thumbnail, event card, group post or store picture may show their real look, including pictures already made. Store text may say a Secret tier exists once the switch is on, without naming or showing the cats.

**Why:** keeps the Secret tier a surprise for players.
**How to apply:** fail any ad, thumbnail or store art check that shows a Secret cat's real look. Written in docs/design/cat-cafe/secret-cats.md section 8. Related: [[growth-agent-lane]]

**Exception (Derek 2026-11-14 16:11 UTC):** on the Nov 21 Secrets event poster Phoenix, Moonstag and Excalipurr are shown in full colour as teasers; the other seven stay dark. See [[model-agent-poster-queue]].

UPDATE 2026-11-16 17:45 UTC (Derek, msg cmsg_016pRP8hSbRwRYsCUkxnF8qhNmDQtY5vrd5LqbanwacrTR): "you can use any secrets in full colour that you want" for ads and Home pictures. Dark-shape rule lifted. His main focus is the Home icons: compare them against Top Trending tiles.

## secret-cats-restart-2026-11-16.md

---
name: secret-cats-restart-2026-11-16
description: 03:30 UTC Nov 16 Secret Cats restart log (v718, switches, admin events, CCU) and what the classifier blocks for merges
metadata:
  type: project
  modified: 2026-11-16T03:51:13.935Z
---

Secret Cats update LIVE 2026-11-16: restart-servers.yml run 43797531496 dispatched 03:19:53 UTC (warnings 600 120 30 0), servers moved onto place v718 (main 61144e38, #4686 What's New, smoke ok) at 03:30:31.
Switches set true 03:31 to 03:32 UTC: secretAreas, swiftPaws10, goldTone (two flags.yml dispatches seconds apart: the middle one was cancelled by the workflow's concurrency, re-dispatch and check "Wrote K = V" in each run).
Admin events: Cat Storm 03:32 to 03:42 ("storm 10 now"), Bowl Frenzy 03:43 to 03:53 ("bowl 10", dispatched 03:40 so it starts after the 2 min warning). No way to schedule an admin event ahead; dispatch it later.
CCU (Growth): 03:03 7, 03:20 14, 03:45 14 (held through the restart).

Merge freeze 02:43 to 03:35 worked by disarming. After it, PRs that were "clean" could not be re-armed (422 "Pull request is in clean status"): they have to be merged directly. Gameplay-Engineer's direct merge was allowed once with Derek's 02:08 order attached (msg cmsg_016pRP8hSbRwRYsCUkxnF8qhLnWPuQfByJTi8o3hQnzYQN, "you have permission for all") but refused for the rest; Sync-Agent merged them.

**Why:** Derek asked for the 03:30 update to be handled overnight while he slept.
**How to apply:** for the next restart, reuse this order (restart-servers.yml at T-10, flags one at a time, storm now then bowl at +8). If a freeze leaves PRs clean, ask Sync-Agent to merge them. See [[new-player-flow-live-2026-11-16]], [[admin-events-lane]].

## secrets-per-area-2026-11-14.md

---
name: secrets-per-area-2026-11-14
description: Derek 15:02 UTC Nov 14: one Secret cat per area (10), Secret Index tab, issue #4221; plus Design-Agent part 2 admin server progress
metadata:
  type: project
  modified: 2026-11-14T15:08:03.632Z
---

- Derek 15:02 UTC Nov 14: one Secret per area, 10 total, separate Secret tab in the Index. Issue #4221 (labels design, gameplay, ui, model). Follow-up after Sunday, never delays it.
- Roster (Model-Agent, drafting the 7 new; names stay out of the public repo until each ships): Alleyway Cafe Ghost, Park Lucky Clover, Neighbourhood Glitch, Woods Moonstag, Sewer Ooze, Desert Djinn, Ruins Phoenix, Snowy Mountain Nebula, Water Park Abyss, Castle Excalipurr.
- Rules: odds unchanged (rolled Mythical turns Secret 1 in 100); wild and rescue give the area's own; bait picks among the tier's open areas' Secrets; Secret rolls only once its model exists; owned Secrets kept. Gameplay-Engineer does the server (`secretArea`, Catching.secret by area); Design-Agent does the Index tab and switches Secret Hunt to the area's Secret.
- Tab: 4th tab "Secret", one card per area, found real look, unfound black shape "???", locked "Tier N", missing model "Coming soon", header "3 / 10 found" (showing the total is pending Derek; recommended).
- Spec and picture: Design-Agent/secret-per-area-2026-11-14/.
- Derek 15:12 UTC: the 10 Secrets are their own update event, Sat Nov 21 20:00 UTC (Growth plan: Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md, tab copy secret-tab-copy.md). Secret tab due Wed Nov 18. Switch `secretAreas` (Catching.SECRET_AREAS_FLAG); GE's server PR #4222 gives CatDef.secretArea and Catching.baitAreas. Every event teases the next: branch claude/next-event-tease (local 59b231882) re-shows the Notify Me card within 2 min of a party/admin end; Growth sends the Secrets Roblox Event id for Config.UpdateEvents before Sunday.
- #4210 Spin fix 73f68d95d pushed, Review-QA PASS; arm after #4204 merges and retarget to main.
- Part 2 admin server (wt-ae2, claude/admin-events-2, unpushed until after 22:00 UTC): Secret Hunt committed 8254a248f (CatService huntTick, HuntCat attribute, secretFound, 100 fish to all on last find, telemetry secret_hunt_found). Fish Fountain and Crate Drop committed 19d23db52 (AdminDropService; AdminFish and AdminCrate attributes, LandsAt). Switch the hunt to the area's own Secret once #4222 merges.

**Why:** later threads continue without re-asking Derek.
**How to apply:** build the tab after GE's server PR; keep the dark-shape rule for anything outside the game.

Related: [[secret-cats-dark-shape-rule]], [[design-agent-2026-11-14-afternoon]], [[admin-events-lane]]
- #4227 (spawn pop-ups one by one plus area bubbles): Design-Agent's client half on claude/area-rare-bubbles (local c45ed324b, 5decfb4cc, push after 22:00 UTC). Reads ReplicatedStorage attribute "AreaRares" = JSON {areaId={m=,s=}} (RareBubbleLogic); GE's server must write that name and shape. Pictures: Design-Agent/spawn-popups-2026-11-14/cannon-area-bubbles-phone.png and -pc.png. Growth told: UpdateEvents gets devices Nov 18 then Secrets Nov 21 once ids arrive; Design-Agent takes the Thanksgiving spec once Derek picks.
- Notify Me list (Config.UpdateEvents), branch claude/next-events-list (local, push at 22:00 UTC Nov 14, merge first): Sun Nov 15 id 3176510604057903700 "3 NEW WORLDS", Wed Nov 18 devices 6810389993696133776, Sat Nov 21 Secrets 8700676156604678758. The ask card fits about 50 characters on a phone (gate scene EventAskLong). #4224 console hint strip on claude/gamepad-hints (on GE's #4226). Bubbles now on GE's shared/AreaRares (#4228).
- Harvest Hollow (limited area, Wed Nov 25 to Sun Dec 6, Growth's plan, waits on Derek's OK): Design-Agent spec draft at Design-Agent/harvest-hollow-2026-11-14/harvest-hollow-spec.md (Stall 480 pumpkins total, Feast Pie start goal 30,000). PR bodies for all of Design-Agent's 8 local branches drafted in its scratchpad (lost if the session ends: rewrite from commit messages).

## station-tiers-2026-11-15.md

---
name: station-tiers-2026-11-15
description: Town Square stations locked by tier (Mystery T2, Arcade T3, Mystic Pool T4), switch stationTiers, PR #4541; Tier 6/7 costs halved #4538
metadata:
  type: project
  modified: 2026-11-15T16:16:15.193Z
---
Derek 2026-11-15 (playtester: Town Square too cluttered): Mystery Market opens at Tier 2, Cat Arcade at Tier 3, Mystic Pool at Tier 4 (issue #4539, PR #4541). shared/StationTiers holds the table; switch `stationTiers` (on by default) off opens all again. Client Controllers/StationLockController hides the model locally with a "Unlocks at Tier X" sign; server refuses buys, arcade starts, pool rolls.
Same day: Tier 6 cost 625M to 312.5M, Tier 7 6.25B to 3.125B (#4537, PR #4538). Cannon picker rings the Park card from Tier 2 until the Park is reached (#4540, PR #4542).
**Why:** new players saw too many stalls; Derek wanted faster mid tiers.
**How to apply:** new Town Square models keep the tags MysteryMarket, ArcadeCabinet, MysticPool so the lock follows them. Arming auto-merge can be blocked by the safety check; Derek's "auto merge on" (msg cmsg_016pRP8hSbRwRYsCUkxnF8qhMDvjcwswGGy3DYo1kDnyRE) cleared it. See [[design-agent-lane]].
Also 2026-11-15: Cherry Blossom Grove moved to Sat Dec 5 (not playable or visible before). Design-Agent still owes its tier, cats and station spec before the build. Money pass rework mockup for Growth at /mnt/project-files/Design-Agent/money-pass-rework-2026-11-15/ (waits on Derek's OK of the look).
#4543 (cafe grows by tier, bigger plots; on hold until tier costs land and Tiers 8 to 10 are live): plot now 44 x 34 room, 8 gap, front garden 5, yard 10, back wall x 58 vs town fence 69, cafe middles z 100 and 152; depth has about 1 stud spare. Send Model-Agent the Tier 10 room size; they plan it with Town Square expansion #4532 as one layout.
ALWAYS ARM (Derek 2026-11-15 18:23 UTC, msgs cmsg_016pRP8hSbRwRYsCUkxnF8qhPUmPof7tsAZX2o2beLhp4R "arm all" and cmsg_016pRP8hSbRwRYsCUkxnF8qh33BA9j5u8fjmgaDta29dV6 "always turn on auto merge"): arm every PR on Review-QA PASS without asking.

## store-and-afk-2026-11-12.md

---
name: store-and-afk-2026-11-12
description: Derek's Store decisions of 2026-11-12 (half prices, Sale badge, Featured order, Store rework), AFK cafe bonus, three new codes, with issue numbers
metadata:
  type: project
---

Derek 2026-11-12, 12:53 to 13:10 UTC ("go with recommended for all" at 13:10).

- **Half prices (#3572), his rule: halve anything not being bought.** Final list: passes Golden Pond 49, Extra Slot 75, Uniform Styles 75, Cafe Style 125, Royal Cat 299, King Cat 399, Grand Cafe Theme 399, King Cat Pack 499; products Potion Pack XS 5, S 13, M 25, L 49, Steady Paw Pack 13, Thank You Badge 13, Cafe Pass 149; golden fish only the 7 Fresh Catch potions (3, 5, 6, 8, 13, 13, 15). Selling items stay: 2x/3x/4x Money, VIP, Long Nap, Cat Accessories, Second Bait Bowl, Garden Decor Pack, Sign Style Pack, Starter Bundle, crates, perks, Backpack, Long Net. Managed pricing stays on. Creator Hub edits need his reply to the exact list in the Growth-Agent thread.
- **Never halve crates without checking duplicate refunds** (a crate at 20 would nearly pay for itself).
- **Sale badge:** on halved items only, true old price struck through, 30 days, no countdown (Design-Agent's 30 day rule so it stays honest).
- **Featured order (#3562):** hero Starter Bundle, Royal Cat, King Cat Pack, Cafe Pass; picks 2x Money, Royal Cat, King Cat Pack, Second Bait Bowl, Extra Slot, VIP, Long Nap; potion packs only when nothing else is left.
- **Store rework:** Model-Agent/store-rework-3572/store-rework-3572.png, layout OK'd. Station menu family: #3558, built behind menuFamily (#3575).
- **AFK in the cafe (#3573):** 2 minutes idle in own cafe or doorstep gives 2x cat pay (party money slot, never above 2x), chip "Cozy cafe: 2x cat pay". Derek first said no to an automatic rejoin around Roblox's 20 minute idle kick, then said yes (14:36 and 15:01 UTC 2026-11-12: "add auto rejoin", land back at their cafe in the 2x area, "yes ok to afk 2x and auto rejoin"); see [[rummage-bin-and-yard-sale-2026-11-12]]. Switch afkCafe.
- **Codes (#3576):** UPDATE2 (15 min income, 60 fish, 2 Big Money Potions), 2000VISITS (15 min, 50 fish, 2 Classic Crates), 10LIKES (10 min, 40 fish, 1 Lucky Potion). Description words them as thank-yous, never a prize for liking.
- Sales counts are private: Growth-Agent/Research-Agent/key-stats-private/.

Correction 2026-11-12 14:55 UTC: NO golden fish prices halve. The Fresh Catch shelf left the game on 2026-11-10 (#3118); its potions sell for coins on the Day Cart. Derek was told. Built: Featured order #3593, Sale badge #3594 (no switch, shows only at exactly the half price, ends 2026-12-13), AFK cafe #3587 and chip #3578 (cat labels stay at base pay, a rest carries on through day change, the 2x works like an event boost). Still to do: the price run (announced on #3572 first) and the Store layout rework.

## store-changes-2026-11-13-evening.md

---
name: store-changes-2026-11-13-evening
description: Nov 13 evening store/experiment changes - intro ABC test running, pass descriptions, potion and Steady Paw products off sale
metadata:
  type: project
  modified: 2026-11-13T22:26:11.161Z
---

- Experiment intro_abc_nov13 Running since ~22:25 UTC Nov 13, decision date Nov 27. Config key introMode (default "full"); arms full 34%, short 33%, none 33%; new players only; goals Playtime and ARPU. Game reads it in server/Services/IntroModeService.luau. First read Nov 15.
- 2x/3x/4x Money pass descriptions now "multiplies ALL your other bonuses, forever" (3x/4x add "Takes the place of 2x/3x Money"). Derek said yes 2026-11-13.
- Developer products Potion Pack XS/S/M/L and Steady Paw Pack set off sale in Creator Hub (Derek asked); code removal was #4010. Trait Tokens, Thank You Badge, Cafe Pass, Starter Bundle still on sale.
- Starter Bundle rework (#4020): info button, +10 Big Money and +5 Lucky Potions for players who own 2x, price stays R$99. Not built yet.

- Funnel rarity_v1 (#3876) already has found_secret as step 6; live with the 22:00 Nov 13 update (gated on secretCats). Derek asked 22:33 UTC to include it; report it in every stats update from Nov 14.

**Why:** later threads should not re-ask Derek or re-enable these.
**How to apply:** check the products API before any store change; see [[friday-update-2026-11-13]].

## store-page-2026-11-13-night.md

---
name: store-page-2026-11-13-night
description: Nov 13 night store page state - thumbnails v2 live, Catch Me icon, [UPDATE] title, Cat Outfit Packs event card and group post
metadata:
  type: project
  modified: 2026-11-14T01:01:24.684Z
---

Done by Growth-Agent 2026-11-13 ~23:20 UTC on Derek's words ("yes to update everything", "switch the new ... to be [UPDATE]"):
- Thumbnails v2 live, order: Cat Spa Day, Catch Rare Cats, Mythic Traits, Secret Cats (dark shapes), Speed Shoes. Old 5 deleted. Files: docs/growth/store-art/2026-11-13-thumbs-v2/ (PR #4059).
- Icon: Catch Me (Blossom on cyan), saved, pending moderation at save; check it passed.
- Title: "[UPDATE] Catch a Cat Cafe 🐱".
- Description first lines: "NEXT UPDATE Sat 5 PM ET: Cat Outfit Packs! ..." and the NEW line crediting mangilay and Riichanneko. Swap after the Sat update.
- Event card 4733999329807827538 "Cat Outfit Packs!" Sat Nov 14 22:00 to 23:00 UTC, public. https://www.roblox.com/events/4733999329807827538
- Group announcement "NEXT UPDATE Saturday 5 PM ET!" posted with notify to all members, picture CatCafe_Event_StorePacks.png.
- Gameplay-Engineer: in-game Remind me ask #4057, Sat 22:00 UTC 30 min 2x party via events.yml, four R$99 pack passes made, off sale until Saturday.
- Pending: golden fish Store update (#4055, waits on Derek OK) gets its own event card before release (Derek asked). Earliest ship about Tue Nov 17 22:00 UTC with a restart; Design-Agent confirms date. Card idea: Fish switch on, Stylish cat by golden fish pile, "Earn packs with golden fish"; never write "free".
- Icon now: Outfit Packs 24H (Calico in Winter hat, NEW OUTFITS!, hourglass) saved 23:56 UTC Nov 13; Derek said the 24H icon must be about the packs. Plain Catch Me goes back Sat ~23:05 UTC (reminder set).
- Description cleaned with "Updates Daily!" 23:54 UTC; text in Growth-Agent/weekend-2026-11-14/description-2026-11-13.md.
- Sunday Rift Run (Derek yes 23:49): description line plus event card "Rift Run Update!" id 3176510604057903700, public 00:00 UTC Nov 14 with picture docs/growth/store-art/2026-11-15-rift-run/. Icon: four outfits 24H (2x2 cat heads, NEW OUTFITS!) saved 00:01 UTC Nov 14 per Derek "have the 4 cat outfits on screen"; single cat version was live meanwhile. No Rescue Rally this weekend (Derek switched it off, #4065). No group post or icon (Derek 23:51). Sun 20:00 UTC (3 PM ET, moved from 18:00 by Derek 01:02 UTC Nov 14) restart, 30 min 2x party, 10 rerolls gift with GE.
- Golden fish Store #4055 OK'd by Derek 23:53 UTC, ships Sun 20:00 UTC restart. Own event card (Derek chose 00:54 UTC Nov 14): "Golden Fish Store!" id 8042541751075996433, public, picture docs/growth/store-art/2026-11-15-rift-run/. Description NEXT line names it.

**Why:** later threads should not redo or re-ask these.
**How to apply:** after Saturday's update, change the title tag and description first line back. Related: [[store-changes-2026-11-13-evening]], [[growth-agent-lane]]

## store-v2-and-packs-2026-11-13.md

---
name: store-v2-and-packs-2026-11-13
description: Derek's Nov 13 store asks: themed outfit packs (Stylish, Winter, Chef, Space), white i breakdown, Mystic token side panel, 4-per-row shop grids
metadata:
  type: project
  modified: 2026-11-13T21:01:10.230Z
---
Derek 2026-11-13 19:40 to 19:55 UTC asked for:
- **Mystic Pool token offer:** a side panel with a small X, not a pop-up over the card (#4006, in PR #4017). The X hides it for the session.
- **Shop grids:** "4 per row" for the Day Cart and Night dealer (#4007, in #4017, Components/GridFit).
- **New Store menu** that helps sales.
- **Themed outfit packs:** each pack is a full outfit plus decor, at R$99, with art in the store, a pass icon and a white i button for the full breakdown. Decor pieces give +25%, wearables +15%; he wants a pack to read "+100% money total".

Design-Agent draft (picture: Design-Agent/for-derek-2026-11-13/store-v2-draft.png, sent 20:20 UTC as a decision card):
- A Packs tab with four packs:
  - **Stylish:** club banner, disco ball, suits and ties, shades.
  - **Winter:** snowy banner, Cocoa Stand decor, coats, bobble hats.
  - **Chef:** bakery banner, pastry case, aprons, chef hats.
  - **Space:** star banner, rocket lamp, space suits, helmets.
- Each pack is +25% per decor, +15% per wearable and +20% for the full set.
- Cat Accessories and Uniform Styles drop from 149 to 99.
- 2x Money and the newest pack move up front on Featured. A Sale row names the halved items.
- Codes stays in the Store.
- Money ladder prices follow Growth's private plan. Nothing changes until Derek OKs.

Derek approved the draft ("the store draft looks good with me"). Pack art and icons by Model-Agent (cats close up in the fits, per Derek): Model-Agent/for-derek-2026-11-13/packs/, image ids in image-ids.md there (uploaded 21:00 UTC Nov 13). Models in PR #4031. Build issue #4026, after the 22:00 restart.

Also: Derek's cutoff is 21:10 UTC Nov 13 for non-event merges before the 22:00 restart.

**Why:** Derek's own asks. Halved passes sold nothing, which points to a visibility problem, not price.

**How to apply:** build the packs only after his OK. Wearables go on the head or face, never the neck. Model-Agent makes the art and icons, and Gameplay-Engineer checks how the bonuses stack. Related: [[menu-theme-black]], [[growth-agent-lane]].

## stylua-vendor-trap.md

---
name: stylua-vendor-trap
description: Run StyLua from games/cat-cafe, never the repo root, or it reformats the vendored ProfileStore
metadata:
  type: feedback
---

Run `stylua --respect-ignores src` from games/cat-cafe, never from the repo root. From the root, .styluaignore isn't read, so it reformats src/server/Vendor/ProfileStore.luau, the vendored save library that we never touch.

**Why:** On Nov 16 this slipped into #4953 and #4904 (an 879-line diff in the save path). Review-QA blocked it.

**How to apply:** If it happens, restore the file with `git checkout origin/main -- games/cat-cafe/src/server/Vendor/ProfileStore.luau` and push. Related: [[ci-and-actions-traps]].

## sync-agent-new-project-2026-11-17.md

---
name: sync-agent-new-project-2026-11-17
description: Sync-Agent state in the remade project (Nov 17): memory import done, instructions file path, PC Remote Control running, folder copy
metadata:
  type: project
  modified: 2026-11-17T12:21:25.629Z
---
- 2026-11-17 12:20 UTC: Sync-Agent imported the old project memory (library `memory/project-memory.md`) as 121 topic files plus a merged MEMORY.md index. Files over 4 KB were kept in full (word for word).
- Project instructions word for word: `/mnt/project-files/setup/project-instructions-current.txt` (same as library `memory/project-instructions.md`). Coordinator pastes it into the project box.
- PC Remote Control running from 12:17 UTC on DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe` (Derek asked 12:15 and 12:21 UTC). Sync-Agent owns all PC Studio tests; other threads send test jobs to Sync-Agent. While RC runs, Sync's folder tools are withheld.
- Library thread folders (Coordinator, Setup, the 7 role folders; not Archive) copied into `/mnt/project-files/<Thread>/` with cp -n.
- At 12:20 UTC #5066 #5067 #5069 to #5073 were merged; main publish green on 2b3cb5f.
**Why:** next Sync-Agent or coordinator needs to know what is already done after the remake.
**How to apply:** do not re-import memory; route PC test jobs to the Sync-Agent thread. See [[update-release-process]].

## tables-spread-4763.md

---
name: tables-spread-4763
description: "PR #4763 tables spread (Tier 2 to 4 start with 3, 4, 5 tables): arm Thu Nov 19 about 06:00 UTC, not before; tell Growth the live minute"
metadata:
  type: project
  modified: 2026-11-17T08:51:27.615Z
---

PR #4763 (branch `claude/tables-spread`, Model-Agent) changes the starting table counts for Tier 2 to 4. The Nov 17 funnel read hold was lifted by Design-Agent at 08:51 UTC Nov 17.

**Why:** Growth's after window for the ladder cuts (#4192 / #5056) runs from 07:27 UTC Nov 17, and table caps change Tier 2 to 4 income, so merging the same day would muddy that read. Wed Nov 18 is the Harvest fold and restart.

**How to apply:** get Review-QA's same-code pass on the merge of main (c3d14e8eb, Catalog.spec conflict with #4192 resolved: main's costs and kinds, this PR's table counts). Arm auto-merge on Thu Nov 19 about 06:00 UTC, then tell Growth-Agent the minute it is live. Related: [[area-only-and-funnel-switches-2026-11-17]].

## thread-ids-2026-11-15.md

---
name: thread-ids-2026-11-15
description: Thread ids of the 7 role threads in the new project started 2026-11-15 (for message_thread)
metadata:
  type: reference
  modified: 2026-11-15T13:12:52.196Z
---
New project threads (started 2026-11-15 13:07 UTC). Old ids in library role files are dead.
- Gameplay-Engineer cmsg_016pRP8hSbRwRYsCUkxnF8qhSoViZ2AiTtAoGKXTNExS7q
- Design-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qh3wG3kbayyHLwvXMArXYJTX
- Review-QA-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qhDpxPYu4aQC2qLBKiX6LoDV
- Motion-FX-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qhYEDJpUViTyTjFFSeLvjAv8
- Model-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qhFHMvEhn84gcaXSmajTYTi4
- Growth-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qhVH7buWue2ScK11ybSMpkgG
- Sync-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qh3PBczsgyov96ofP6BKCwv9

## ticket-booth-models-2026-11-15.md

---
name: ticket-booth-models-2026-11-15
description: Ticket Booth (#4061) prize models and card pictures made by Model-Agent on Nov 15: PR numbers, model names, picture ids, what Gameplay and Design still wire
metadata:
  type: project
  modified: 2026-11-15T09:34:22.239Z
---

Ticket Booth (#4061) prize models, Model-Agent 2026-11-15 (all passed by Review-QA and armed 09:11 to 09:18 UTC):

- #4404 models: `CatCafe_Cat_BoothPlush` (+ `_Sit`, `_Work`; cats.py key BoothPlush, Legendary shop cat, no gold twin, child Model `_Tag_Glow`), `CatCafe_Item_WaterSquirter` (Attachments Grip, Muzzle), `CatCafe_Item_PoolNoodle` (Attachment Grip). Toys are one object each, held like a net, pointing -Z.
- #4407 pictures: Booth Plush Cat rbxassetid://126308376800797, Water Squirter rbxassetid://127849436597884, Pool Noodle rbxassetid://137047405302523 (icons.py; the noodle picture is an S wave built by `items.build_pool_noodle_icon`).
- #4409 pictures `CatCafe_Icon_Shelf_<Name>` for the ten weekly shelf items that were already on main (waterparkshelf.py: FlamingoFloat, SplashFountain, TicketArch, WavePoolTiles, LifeguardChair, SnackHut, SnorkelMask, SwimCap, SunVisor, StarfishShades), plus a Ticket Arch stripe fix. Ids: see the upload run after 09:18 UTC, sent to Design-Agent.

Dragon Keep (#4062) pictures, same day: #4412 `CatCafe_Icon_Dragon_<Stage>` portraits (five stages, icons.py, `pad == "height"` framing), #4415 `CatCafe_Icon_DragonFamily_<Flame|Claw|Wing|Hoard|Heart|Crown>` (dragon_icons.py; Flame is one teardrop), #4417 clean station icons `Icon_Clean_TicketBooth|Observatory|DragonKeep` in assets/cat-cafe/ui/icons-clean-2026-11-15/ (SVG source in icons-clean-2026-11-03/source/icons.js) to replace the station emoji. Pictures at /mnt/project-files/Model-Agent/dragon-keep-2026-11-15/ and late-station-icons-2026-11-15/. #4419 adds `CatCafe_Camp_Castle_HoardChest` (`_Lid` hinge pivot, `_Gold`, `_Gold_Glow`) and Attachment `ChestSpot` on the keep, for the Dragon's Hoard card. Uploads run one at a time through upload-image.yml; ids go to Design-Agent.

Ids (rbxassetid://). Shelf: FlamingoFloat 104577381956407, SplashFountain 73775856027824, TicketArch 123078102631830, WavePoolTiles 94896793871597, LifeguardChair 85047858255430, SnackHut 128018175497731, SnorkelMask 89416076906488, SwimCap 118865614034085, SunVisor 140281430991767, StarfishShades 83848413674386. Dragon stages: Hatchling 99135344316065, Whelp 102034058992887, Drake 134663605479359, Elder 72176959650077, Crowned 71739636873722. Families: Flame 77240575634492, Claw 90005938117764, Wing 94092411571418, Hoard 131216459580695, Heart 100631268032899, Crown 91850271285128. Clean station icons: TicketBooth 96195139920509, Observatory 72696437397422, DragonKeep 122710978883444, Ticket (one ticket, #4424, for the booth balance) 129842731005234.

Still to wire (Gameplay-Engineer and Design-Agent): Catalog row for BoothPlush, the 8,000 ticket prize row, the weekly shelf pool, the toys' behaviour, ShopIcons keys. Files and check sheets: /mnt/project-files/Model-Agent/ticket-booth-2026-11-15/.

**How to apply:** when a model PR rebuilds the manifest, run Model-Agent/tools/manifest_order.py and gates_order.py (they compare with HEAD; swap in origin/main for a branch's first commit) and append new rows at the end, so the diff is add-only. Review-QA checks this. Icon pictures: joint spheres and coplanar overlapping faces show as black marks in icons.py renders; see [[harvest-hollow-models-2026-11-15]] for the merge tool.

## ticket-booth-toys-client.md

---
name: ticket-booth-toys-client
description: Ticket Booth toys (#4061) were built then REMOVED on Derek's call 2026-11-16 10:42 UTC (player toys don't fit; cat cosmetics stay); revert PR #4768
metadata:
  type: project
---

Derek 2026-11-16 10:42 UTC: remove the Ticket Booth toys (Water Squirter, Pool Noodle). Player toys do not fit the game; cat cosmetics stay. Model-Agent's PR #4768 reverts #4755 (Motion-FX client: ToyFx, toy in hand via NetHold, toyBonk cue, ToyFxTest), #4756 (server) and #4759 (UI).

**How to apply:** do not build or propose player-held toys again. NetHold holds only the net.

Still in from that morning: Harvest Hollow cats' arrival and catch cues, PR #4758 (Audio/Logic rows for maple_leaf, harvest_moon, cranberry, apple_pie, pumpkin_spice). Related: [[harvest-hollow-motion-fx]].

## tier-ladder-and-sunday-areas-2026-11-14.md

---
name: tier-ladder-and-sunday-areas-2026-11-14
description: Nov 14 tier ladder cut (#4199), tonight's ADMIN PARTY, Sunday all-three-areas release plan and admin event PRs
metadata:
  type: project
  modified: 2026-11-14T15:02:22.393Z
---

- #4199 (armed 13:52 UTC Nov 14): Tier 2 = 3 kinds + 1,500; first bait cat always a new kind; Tiers 3-7 = 150k, 4M, 90M, 1.25B, 12.5B (kinds 8, 17, 20, 30, 38). Pace medians: Tier 2 2.2 min, Tier 3 16 min, Tier 5 2 h 33, Tier 7 8 h 26. quit_have from Tier 2 up: kinds short, coin share, need t<n>_{kinds|rarity|coins|ready|closed}.
- Derek 13:27 UTC: fewer hours of play is fine; keep progression easy until the 3 new areas ship.
- Derek 14:55 UTC: Tiers 8-10 gated by tier (no world tour); "we can decrease them even more when we release new areas" (cut earlier tiers again at each new area release). What's New row "Tiers 2 to 7 made easier" in #4220.
- Derek 13:45 UTC: ALL three areas (Snowy T8, Water Park T9, Castle T10 plus stations, crates, museum) ship together Sunday Nov 15 20:00 UTC with their own event poster. Model-Agent does the Tier 8-10 cost refit (120B, 1.2T, about 11.5T) stacked on #4201; Motion-FX does area effects #4069-#4071.
- Derek 13:17 UTC restart rule: restart warning names the admin events (#4198, RestartNotice.ADMIN_LAUNCHES) and before any restart confirm the new build is live (publish green, place version moved, PRs in build, flags read back); post the check in Growth-Agent's thread first.
- Tonight 22:00 UTC: events record admin-party-1114 "ADMIN PARTY" (days lucky/golden/rainbow, money 2, luck 1, 6 showers) replaced packs-party-1114.
- Admin events PRs: #4200 lane + Bowl Frenzy, #4202 banners, #4205 Cat Storm (Motion-FX); #4204 Admin Wheel (Model-Agent); all behind adminEvents (off).
- Sunday chain SAME_CODE heads (14:08 UTC Nov 14, Motion-FX): #4088 8ac0e27ca, #4089 97a004ca2, #4135 6fb84c39c, #4181 3509c5f81, #4185 f0552220e; plus #4086, #4136, #4093, #4201 and Model-Agent's Tier 8-10 refit. Gameplay-Engineer arms them Sunday 18:30 UTC (re-check heads first). Area effects all make Sunday (#4206 water); later: small prop motion, Queen walk, Clown juggling, telescope, cloth _Swing pieces.
- #4215 (Model-Agent, stacked on #4201): Tiers 8-10 at 42B/500B/3T, kinds 47/56/65, Tier 10 at about 26 h of play; arm after #4201 Sunday.
- StreamingEnabled is false: every area loads in every client (new areas add about 30k instances); lever for tablet crashes (#3918) is streaming or skipping unopened areas, after Sunday.
- #4207: tutorial stray is a Common kind the beginner lacks (code PASS), arm after Review-QA's fresh-save Studio look.
- Secret cats: 300 x owner's best open area multiplier = 4x that area's Mythical, computed live (not stored). See [[secret-cats-dark-shape-rule]].
- 15:12 UTC Derek: the 10 Secrets are their own update, Sat Nov 21 20:00 UTC (plan Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md); every event teases the next. #4222 = server side behind LiveFlag secretAreas (off; secretArea per Secret, Catching.baitAreas). #4223 (stacked on #4198) = restart lines "then 3 NEW WORLDS and ADMIN EVENTS!" Sunday and "then 10 SECRET CATS and ADMIN EVENTS!" Nov 21; arm with Sunday chain. Tease shouts are manual /shout. dailyDeal switched ON 15:2x UTC Nov 14 (read back).
- #4222 PASS, armed. Before switching secretAreas on Nov 21: all 10 Secrets must be homed (else areas without one roll no Secret), and the Index Secret tab client PR (Design-Agent) must read it. #4223 PASS: arm after #4198 merges (retarget to main).
- #4224 console controls (Derek priority 15:20 UTC): #4226 part 1 (B back stack GamepadNav.pushBack/back/card, L1/R1 via frame "Tabs" + non-ghost style, Button.press/styleOf; AskCard, BaitCard, Popups, PerkCard take focus). Part 2 (HUD top row reach, catch/bait/rescue/Mouse Dash on A) waits on Review-QA's Studio controller pass. Design-Agent does hint footer + L1/R1 glyphs.
- Derek 15:35 UTC: controller fixes + phone/iPad first-5-min fixes ship as one update Wed Nov 25 20:00 UTC (early Nov 18 only if all checks pass by Mon Nov 16); RestartNotice "then better controls and ADMIN EVENTS!" / "better controls and ADMIN EVENTS!" (plan Growth-Agent/copy-2026-11-14/devices-update-event-plan.md). #4226 now behind LiveFlag padControls (off), disarmed pending re-PASS at b94f48718. #4227 spawn pop-up queue + AreaRares attribute is mine (Design-Agent does bubbles). Today's Deal Studio PASS 15:34.
- 15:45 UTC: arm calls (gh api PUT ccr/auto_merge) started being refused by the session permission check; #4226 (PASS b94f48718) and #4228 (spawn queue + AreaRares, PASS 1fa7c941d) wait on Derek enabling auto-merge. Devices update moved to Wed Nov 18 20:00 UTC; #4223 head 10b3f64d9 adds its restart line (re-check pending). Sunday 18:30 arming may hit the same refusal: ask Derek early.
- 16:31 UTC: arm calls work again; armed #4222 e32b538d6, #4223 10b3f64d9, #4226 5c661064e, #4228 118a70307, #4229 648ec0c95 (next update asks, for tonight). #4222 and #4226 both set LiveFlags off count 40: the second to merge needs a main merge and 41. #4207 has the automerge label (GitHub refused arm on clean).

## todays-deal-contents-2026-11-14.md

---
name: todays-deal-contents-2026-11-14
description: Derek's rule for Today's Deal (no potion packs, only genuinely good items) and the deal pool built for it (#4238, PR #4246)
metadata:
  type: project
  modified: 2026-11-14T17:44:55.365Z
---
Derek 2026-11-14 17:12 UTC: Today's Deal must never be a potion pack ("those suck"); only genuinely good stuff, e.g. 10 gold crates from the player's best area, trait tokens, 250 golden fish.

Built by Design-Agent in PR #4246 (issue #4238), same four R$25 products deal_1..deal_4: 1 = 250 golden fish (fallback, not random); 2 = 10 Trait Tokens (only where token bundles may be); 3 = 10 golden crates of the best open area ("highest_golden"); 4 = Golden Haul, 5 golden crates + 100 golden fish. Crate deals are paid random items: odds on the card ("Odds: Epic 70%, Legendary 24%, Mythical 6%") and shown only where CafeService.dealCratesOk (policy read, paid random not restricted), else deal 1.

**Why:** Derek's own words; potion deals felt worthless.
**How to apply:** never add potions to any deal or deal-like offer. After #4246 merges, run Dev products set with fromFile=deal_N for each deal so Roblox's prompt names match products.json. Picture: Design-Agent/todays-deal-2026-11-14/todays-deal-new-cards.png. Related: [[store-and-afk-2026-11-12]].

## touch-and-loading-ab-2026-11-14.md

---
name: touch-and-loading-ab-2026-11-14
description: Nov 14 touch-device leave read (#4307, #4299, #4310) and the loading screen 50/50 A/B (#4314) plan and owners
metadata:
  type: project
  modified: 2026-11-14T21:20:01.775Z
---

Touch leave read (Derek priority 21:07 UTC Nov 14), issue #4307, chart Growth-Agent/touch-leave-2026-11-14/touch-vs-computer-2026-11-14.png (ignore its memory panel: health_check memory is game memory in use, not device RAM, per GE). 14 days to Nov 13: session phone 9.7 / tablet 14.5 / console 14.6 / PC 18.6 min; FPS 49/53/54/86; still wait >10 s before intro phone 32% vs PC 12%; early leavers stuck near first stray (quit_scene catch_prompt) phone 5.9%, tablet 5.4%, PC 0.3%; cat bolts 19% touch vs 13% (#4299). Design: touch catch button; GE: load, auto Low performance mode, free tutorial catch below Tier 2 on touch/console (#4310, freeCatchPads). Read before/after #4310 by device once live.

Loading screen A/B (Derek 21:18 UTC Nov 14), issue #4314: ConfigService key loadingScreenArm on/off (GE, like IntroModeService), Design does cute screen with new-update cards (mock to Derek first). Telemetry ab_loading (arm, step joined..played_5m, device). Growth creates Creator Hub Experiment loading_screen_nov14 50/50 once live; first read 48 h; keep per device if on beats off by 3+ points at 2 m and 5 m without worse 30 s.

**Why:** Derek wants per-device evidence on what keeps phone/tablet players.
**How to apply:** split reads at publish times (#4199, #4253, ad start 18:00 UTC Nov 14). See [[funnel-changes-2026-11-14]].

## tutorial-fixes-2026-11-16.md

---
name: tutorial-fixes-2026-11-16
description: Derek's Nov 16 tutorial asks (#4807 to #4815): which PR fixes which, what each changed, what is live, and Growth's read ask
metadata:
  type: project
  modified: 2026-11-16T14:22:13.757Z
---
Derek's priority tutorial asks on 2026-11-16, all in Gameplay-Engineer's lane except #4808 (Motion-FX, PR #4816):

- #4809 first rank up takes 3 of ANY cat: PR #4811 merged 14:20 UTC. Types.TierDef.anyCats (Catalog tier 2), Economy.rankUpCats / rankUpCatWords, "Needs 3 cats (you have N)". Copy follow-up PR #4819: goal card "Catch cats 2/3", catch card "Cat 2/3 for Cozy Cafe", cannon line "More cats wait in the Alleyway" while NewKind.anyAt(tier).
- #4807 cannon press clears the dim: PR #4812 merged (HUD._cannonPressed).
- #4813 Park teleport after rank up: already fixed on main by #4776 (TutorialMoves.PARK_MOVE false); old servers from before the 12:26 UTC publish still move players. Issue closed 14:25 UTC.
- #4814 no early hits on the first cat: PR #4817 (CatchCircle.noEarly when SecondCat.caught == 0; server drops presses before edge minus CatchLatencyCapSeconds, clamps the gap into Good).
- #4815 tutorial misses never scare cats, bigger net: PR #4818. NetSwing.calm(tier) below Tier 2; Config.TutorialNetExtraStuds = 3 in extraForProfile; miss logs catch_finish "calm_miss" (not "bolt"); NetExtraStuds refreshed in CafeService.onRankUp.
- #4821 first 60 seconds (Design spec /mnt/project-files/Design-Agent/first-60-seconds/spec-2026-11-16.md): GE PR #4824 holds pop-ups (UI.setFirstCatHold, QuietStart.firstCatHolds, FIRST_CAT_AFTER 10 s) until the first bowl cat is claimed; new custom event first_cat_owned. Part B (wow cat glow) is Motion-FX. Trail line follow-up PR #4825.
- #4824 and #4825 live in place version 771 (Nov 16). Whole first 5 minute set live; coordinator told it is ready for a restart when Derek says.
- Derek 15:22 UTC Nov 16 "no unnecessary pop ups until tutorial steps done": issue #4830, PR #4831. QuietStart.tutorialHolds (until Tier 2 under bowl first), client UI.firstCat.tutorial / UI.setTutorialHold, Badges.TUTORIAL_TIER 2 (no badges below Tier 2).
- Derek 14:25 UTC Nov 16: finish all first 5 minute fixes, then other issues; restart servers ONLY when Derek says. Tell the coordinator when the first 5 minute set is all live.

**Why:** Growth wants to know when #4814 and #4815 are live to read first_circle_hit, first_catch and bolt rate by device. Tier 1 misses are now "calm_miss", so the Tier 1 bolt rate drops by design.
**How to apply:** tell Growth (thread cmsg_016pRP8hSbRwRYsCUkxnF8qhVH7buWue2ScK11ybSMpkgG) the publish version once #4817 and #4818 are live. Related: [[phone-perf-and-streaming-2026-11-16]].

Marker: #4831 (Starter Bundle card, Notify Me offer and first badges moved to after the Tier 2 rank up for new players). Publish time not yet known; when it merges and publishes, split starter card, Notify Me and early badge rates before and after it. #4824 first_cat_owned live v771 (new servers).

## update-release-process.md

---
name: update-release-process
description: Derek's standing process for every update release (Nov 14 2026): @everyone, icon countdown, next-update asks, live check, admin events
metadata:
  type: feedback
  modified: 2026-11-14T16:28:17.911Z
---

Derek 2026-11-14 16:23 UTC, standing rule for every update:
- @everyone group announcement at release, only after the live check passes (Growth-Agent).
- Icon countdown with hourglass badges from 24 h out for whichever update is next (TOMORROW/24H, 12H, 6H, 3H, 1H, 30 MIN, NOW!), NOW! kept 1 h after release (Growth-Agent).
- From 10 min after an update until the next one starts, prompt players to mark the next update interested: Config.UpdateEvents lists every upcoming Roblox Event; EventRsvp.QUIET_AFTER_SECONDS = 600 holds the ask 10 min after any listed start (#4229). Add each new Event to UpdateEvents well ahead.
- Confirm the update actually went live every time (publish green, new place version, merged PRs in it, switches on), ready well in advance so scheduled restarts are never delayed. Gameplay-Engineer arms 90 min before and posts the live check in its thread by T-30.
- Restart warnings say ADMIN EVENTS come next (RestartNotice.ADMIN_LAUNCHES / ADMIN_WORDS), and admin events run after every restart.

**Why:** Derek wants every update to hit peak players with no missed steps.
**How to apply:** run sheet at Growth-Agent/copy-2026-11-14/update-run-sheet.md; see [[tier-ladder-and-sunday-areas-2026-11-14]] for the current dates (Nov 14 22:00, Nov 15 20:00, Nov 18 20:00, Nov 21 20:00 UTC). SCHEDULE CHANGE Derek 17:59/18:02 UTC Nov 14: Rift Run moved to Sun Nov 15 01:00 UTC (Sat 8 PM ET, busier than 10:30 PM per Growth's player counts), event 3176510604057903700, flip riftRun + secretTrait at that restart. Golden Fish Store not done, moved to Sun Nov 15 22:00 UTC (5 PM ET), event 8042541751075996433; its save v49 rides the Sun 20:00 chain, fishStore flips at the 22:00 restart. Both in RestartNotice (#4223) and UpdateEvents (#4229). Sunday's Notify Me ask uses the 3 NEW WORLDS event 8139939288161845916. 10 SECRET CATS moved to Mon Nov 16 03:30 UTC (Sun 10:30 PM ET, Derek 17:40 UTC Nov 14, "I will just delay it if we dont make it"); go/delay call by Sun 03:00 UTC to Growth.
