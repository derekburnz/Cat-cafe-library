# Catch a Cat Cafe: project memory (Derek's project, set up 2026-11-11)

Word-for-word copy of the project memory files (rule 29), as of 2026-11-15 12:10 UTC (final copy before the project restart).

## MEMORY.md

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
- [funnel-changes-2026-11-13](funnel-changes-2026-11-13.md), [funnel-changes-2026-11-14](funnel-changes-2026-11-14.md)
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
- [new-worlds-polish-2026-11-15](new-worlds-polish-2026-11-15.md): Nov 15 look pass on Snowy, Water Park, Castle; local-only Water Park paint commit to push after 18:30 UTC
- [ci-stuck-required-checks](ci-stuck-required-checks.md): green PR blocked with required checks "expected" (re-arm auto-merge), StyLua --respect-ignores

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

## cherry-blossom-grove-area.md

---
name: cherry-blossom-grove-area
description: Cherry Blossom Grove future area (#4386): where the concept and the on-hold blockout PR #4423 are, and what waits on Derek
metadata:
  type: project
  modified: 2026-11-15T09:46:18.506Z
---

Cherry Blossom Grove is a future area from a player's idea (Derek saved it 2026-11-14; on 2026-11-15 08:56 UTC he said "will worry about when it should come later"). No date, tier, cats or station yet.

- Issue #4386 (needs-derek). Concept sheet and views: /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/.
- Blockout of the real set: PR #4423, branch `claude/cherry-grove-blockout`, label on-hold, NOT armed. `assets/cat-cafe/blender/cherryset.py` builds `CatCafe_Cherry_Set` (150 x 120, about 20,600 triangles, wall ring barrier, 14 spawn spots, a nook by the waterfalls, player_spawn). Gates, z-fight and spot_clear pass. Overview render in the folder above under blockout/.
- 2026-11-15 11:20 UTC: third pass on the key models (pagoda, tea house, koi, wishing tree) is commit 50a06a430, and the waterfall split (`_005_Waterfall_Water`, for Motion-FX PR #4446) is eaff71fe6. Both are LOCAL ONLY until the 18:30 UTC push hold ends; backup patch in the folder above under blockout/cherry-unpushed-commits.patch. 27,054 triangles, 1,987 parts. Four close views with cats at blockout/cherry-set-pass3-*-with-cats.png.
- Growth asked (11:11 UTC) for Better on Every Device art by Tue Nov 17 20:00 UTC: brief in /mnt/project-files/Growth-Agent/launch-2026-11-18/better-on-every-device-launch-pack.md section 5 (event picture, four 1200 ads, countdown set).
- Cannon area card draft (512 x 256, not in the repo, not uploaded): /mnt/project-files/Model-Agent/areas/cherry-blossom-grove-2026-11-15/Area_cherry_draft.png. When the area gets a date, add it as assets/cat-cafe/ui/area-pictures/Area_cherry.png and upload.
- Left for later: a second look pass (roof curves, water edges, props), moving pieces, a gate or portal model, then cats and station once Design has a tier.

- Trap found 2026-11-15: a new area prefix must be added in four places or the set is not solid and the checks pass against nothing: `gates.CATEGORIES`, `rbx_export.COLLIDE_PREFIXES` and `OUTDOOR_PREFIXES`, `spot_clear.SETTLE`. After a build, confirm `spot_clear.parts()` returns collidable parts (Cherry: 1,024).

**Why:** the coordinator asked for the blockout to be started early so the area is not built in a rush once Derek picks a date.

**How to apply:** do not arm or merge #4423 until Derek gives a date or a yes; merging would add a 1,500 part model to the place for nothing. When main moves, merge main into the branch and re-append its manifest and gates rows.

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
- UI/init.luau is at Luau's 200 top-level local limit (#3854): a new top-level local breaks its compile in the UI gate ("Out of local registers") while luau-lsp passes. Require inside the function, or add to an existing table.
- LiveFlags.spec counts the off-by-default switches (`expect(count).to.equal(N)`): a branch that adds a switch and a main that adds another auto-merge to the wrong N with no conflict. After any main merge on a branch with a new switch, run `run-tests.mjs --filter LiveFlags` (Design-Agent, 2026-11-14).
- UI gate scenes share one UI state in file order (CI runs all 421 in shards), so a `--scene` subset can pass or fail differently: a rank up in an earlier scene leaves "The Park is open!" up for CannonLogic.OPENED_HINT_SECONDS. A scene that reads the tutorial strip should advance past that first.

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

Still to do: open the song PR once the id is in, stray voices, and a Studio look of all of it once #4397 and #4428 are in the dev copy.

Also found 2026-11-15: the Ticket Booth and Dragon Keep models are not placed in the world on main and their window PRs #4096 and #4103 were stale; told the coordinator. The booth's buy moment is PR #4432 (`Effects/BoothFx`, reads the `TicketBooth` tag from #4414).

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

## model-agent-countdown-icons.md

---
name: model-agent-countdown-icons
description: Countdown game icon sets (DIM style since Nov 14 21:33, files _Dim) for every update (Derek's standing process Nov 14), where they live and how to make the next set
metadata:
  type: project
---

Derek's standing process since 2026-11-14 16:23 UTC (Growth-Agent's run sheet `Growth-Agent/copy-2026-11-14/update-run-sheet.md`): the game icon carries an hourglass countdown badge from 24 h before every update. Steps: TOMORROW or 24H, 12H, 6H, 3H, 1H, 30 MIN, NOW! (green pill), then the update's plain icon. Growth-Agent swaps them; Model-Agent makes them.

Sets live in `/mnt/project-files/Model-Agent/icons-countdown-2026-11/<update>/` (512 and _1024, sheet.png, check_150.png; README lists names). Dim sets for Devices and 10 Secret Cats made 2026-11-15 (`cd.py devices_dim secrets_dim`). Made 2026-11-14: Outfit Packs 1H and Now, 3 New Worlds (7 steps and Plain), Devices Nov 18 (7), 10 Secret Cats Nov 21 (7, on the teaser icon), Rift Run Tue Nov 17 (7 and Plain, folder rift-run; Rift Run became its own update on Nov 14). Script `src/cd.py`: badge = purple hourglass plus red pill, drawn on a 1080 canvas over a base picture; keep the badge off the title.

STYLE CHANGE (Derek 21:33 UTC Nov 14, with a reference picture): use the DIM style, never the small hourglass badge. Whole icon dimmed, big centred white hourglass with yellow sand, cyan time badge at the bottom; files end in _Dim (outfit packs, rift-run, 3 New Worlds made). The 30 MIN outfit Dim icon went up 21:39 UTC.

Harvest Hollow dim set (7 steps) made 2026-11-15 in `harvest-hollow-2026-11-25/` (`cd.py harvest_dim`), handed to Growth.

**How to apply:** for each new update make the plain icon first, then the 7 steps, at least a day before the countdown starts. See [[model-agent-poster-queue]].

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

## new-worlds-polish-2026-11-15.md

---
name: new-worlds-polish-2026-11-15
description: Model-Agent look pass over Snowy, Water Park and Castle on Nov 15: what was found, the local-only Water Park paint commit, what to push after 18:30 UTC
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
- The reviewer thread cannot arm or merge PRs (refused as "Merge Without Review"), in the game repo or the library repo. Owners arm their own PRs after a PASS on the exact head. Running downloaded tools or installers is also refused.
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
