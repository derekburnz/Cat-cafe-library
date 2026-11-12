# Catch a Cat Cafe: project memory (Derek's project, set up 2026-11-11)

Word-for-word copy of the project memory files (rule 29), as of 2026-11-12 01:45 UTC.

## MEMORY.md

- #1 RULE (Derek 2026-11-12 00:24 UTC): the coordinator makes NO new thread unless Derek says in his own words to make one. "A blanket go ahead does not count", and neither does a short reply like "test", "yes" or "ok" to an option the coordinator offered (he deleted a test thread started that way). If work needs a new thread, say so and wait. Now the first rule in the project instructions.
- [derek-preferences](derek-preferences.md): Derek's standing preferences for the project and how to talk to him
- Derek 2026-11-11: write everything in the project chat as if he is impatient: simple, brief and easy to read. Answer first, shortest plain wording, one short line per item, no long posts.
- Derek 2026-11-11: "waiting on me" messages must be brief, simple and easy to understand so he can tell exactly what is needed. One line per item: what he must do or decide, in plain words, with the options and the recommended pick. No background, no jargon, no PR numbers unless needed.
- Derek 2026-11-11 22:07 UTC: anything he is asked to OK or say "looks good" on must come with a picture shown to him in the project chat. Threads make the picture (render or screenshot), save it in the project Library and give the coordinator the path; the coordinator links it in the chat with the ask. Do not ask him to go look in game when a picture can show it.
- Derek 2026-11-11 21:47 UTC: library repo PRs (derekburnz/Cat-cafe-library) are "always auto merge", do not ask him. Arcade leaderboard: reset after #3366 is live, and set up a funnel for the arcade and the new features (Gameplay-Engineer with Growth-Agent). Branch cleanup: go (Sync-Agent). Asset moderation checks: Claude checks status itself instead of asking him.
- [cat-cafe-current-state](cat-cafe-current-state.md): game state, flags, ids, open PRs and open Derek decisions as of 2026-11-11
- [cat-cafe-setup-2026-11-11](cat-cafe-setup-2026-11-11.md): how this project was set up from START-HERE, roster with models, what is pending
- [design-agent-lane](design-agent-lane.md): Design-Agent open work, thread ids, #3360 money bag spec state
- Derek 2026-11-11 (project chat): "OWNER_KEY from public repo for anything". Read as: threads may use the OWNER_KEY secret of the public game repo (through Actions, never printed or copied) for uploads and similar owner-only steps. Also: Ruins sign (#3349) clips at the top of the sign; Met the Owner badge is to be created by Claude using Claude in Chrome (routed to Gameplay-Engineer).
- Project instructions were applied by the coordinator on 2026-11-11 from setup/project-instructions-filled.txt (NEVER STOP, TOP RULE, rules 1 to 25 and 27 to 30). All 7 role threads exist; no new threads without Derek saying so.
- Derek 2026-11-11 21:10 UTC: NO server restarts on publish for now (lots of players on), until he says otherwise. Threads keep working through the issues and PRs they can do without his input. Only exception: the one restart at the update push on 2026-11-12 22:00 UTC (see the update line below).
- Derek 2026-11-11: all threads and the project default model are temporarily on Fable 5.2 medium (he has 2 Fable usage resets). Switch back when he says so: Opus 5.5 high for Gameplay-Engineer and Model-Agent; Opus 5.5 medium for Design-Agent, Review-QA-Agent, Motion-FX-Agent; Sonnet 5.5 for Growth-Agent and Sync-Agent; project default claude-opus-5-5[1m].
- Derek 2026-11-11 23:51 UTC, Mouse Dash (#3296): he OK'd the fixed art (v2, #3400) for upload, then said "Swap this in for the current arcade game and vault the other one" and "make sure the rewards/leaderboard stuff still works". Read as: Mouse Dash replaces Circle Streak outright (no side by side), Circle Streak is vaulted (out of play, code and assets kept), and daily prizes, leaderboard and Arcade Legend title must keep working through the swap. Gameplay-Engineer builds, Design-Agent updates the spec.
- Derek 2026-11-12 00:10 UTC (Growth-Agent thread): every stats update includes six benchmark tiles (average playtime, day 1 retention, day 7 retention, payer conversion, revenue per paying user, qualified play-through) with our value, percentile, change and genre 50th and 90th, plus the new funnels. Baseline page: Growth-Agent/Research-Agent/dashboard/dashboard-2026-11-12-0015.png. Real values need his screenshot of Creator Hub > Analytics > Benchmarks.
- Derek 2026-11-12 00:19 UTC: he changed the project default cloud environment (code checker setup script, for new sessions only). Running threads stay on the old one; testing it needs a session started after the change.
- Derek 2026-11-12 00:44 UTC: "leave it out". The local code checker is dropped: no thread restarts, no replacement threads, no check.sh run needed. Threads rely on the GitHub checks. Do not raise it again unless he does.
- Derek 2026-11-12 00:50 UTC, UPDATE LAUNCH: release "tomorrow at 5 pm" = Thursday 2026-11-12 5:00 PM Toronto (22:00 UTC). Contents: cat traits wizard, pool station, Mouse Dash and any other big change he is missing. Wanted: tracking issues; a drafted picture and description; a scheduled Roblox event that shows the hourglass countdown on the tile ("5h", "1h", "Now"); a group announcement with the same picture and text; at the push, restart servers (his go-ahead for that one restart), then a 1 hour event with our boosts, a global 2x money booster for the hour, and 100 gold fish to everyone 3 minutes after the restart with an announcement banner. Also draft new thumbnails and game images to add to the page list, and draft new ads left with Growth-Agent as an issue. Lanes: Gameplay-Engineer leads and holds the tracking issue; Design-Agent spec; Model-Agent pictures; Growth-Agent description, event and announcement setup, ads issue; Motion-FX-Agent banner; Review-QA-Agent launch checks. Derek sees the picture and text in the project chat before anything is scheduled or posted.
- Derek 2026-11-12 00:51 UTC: "ok to 1,2,3,4" = rare decor (#2734) ok, phone thumbnails (#2917) ok to upload, clip fixes (#3349) ok, money bag (#3381) ok at current size. Routed to Model-Agent. Studio test: he said "yes to all" in the Review-QA-Agent thread, read as one Studio sitting for pool, Mouse Dash and money bags once main is ready (Review-QA-Agent posts the steps).
- UPDATE LAUNCH state (2026-11-12): tracking issue #3424 (Gameplay-Engineer); #3416 picture, #3417 thumbnails, #3418 ad drafts, #3419 banner, #3420 spec, #3421 event text and scheduling, #3422 new ads, #3423 measure launch hour, #3430 Mystic Pool first visit cutscene (Derek asked for it; PR #3433, after launch). Derek OK'd: event picture (Model-Agent/for-derek-2026-11-11/update-event-picture-3416.png), event text (Growth-Agent/launch-2026-11-12/event-text.md; Roblox refused the long text, so the card uses "Card version B", cuts only, shown to Derek 01:34 UTC), banner ("click to dismiss or after 3-5 seconds"), thumbnails and ads (Model-Agent/store-and-ads/update-2026-11-12/out/). Derek also asked: record the player count a couple of minutes before the restart (Growth-Agent, readings 21:47 to 23:01 UTC, table to him after 6 PM Toronto), and make sure publishes are not force restarting servers (they are not: restart is hand-started only; auto restart needs a save version change plus repo variable AUTO_RESTART 'true', which no thread can read). Launch restart: workflow started 21:50 UTC gives a 10 minute warning, restart at 22:00 UTC. Features not through review by 20:00 UTC stay off. The launch gift runs on the clock (22:03 UTC), so a slipped push needs the time changed first.
- Derek 2026-11-12 01:44 UTC: "can control pc if needed". Growth-Agent has a session on his desktop PC (also how Ads Manager numbers are read, view only). Used for, with OK'd content only: creating the launch event card by hand if the script create keeps failing (exactly one card, coordinate with Gameplay-Engineer), adding phone thumbnails 2 to 5 now (Growth-Agent/Research-Agent/thumbnails/2026-11-10-phone-set/upload/, keep picture 1, leave the Home Page tab alone) and Cat Traits plus Mouse Dash thumbnails at launch, and posting the group announcement after the event exists. Not to touch ad campaigns or budgets. Coordinator posts screenshots of each result to Derek. Roblox refuses thumbnail adds from our key, and the events script has never created a card (Nov 9 card was by hand).
- Derek 2026-11-12 01:22 UTC: new game icon = option C (Model-Agent/store-and-ads/update-2026-11-12/out/CatCafe_Icon_I_MysticPoolUpdate.png, PR #3438). He sets it himself now ("I will add it now"); we do not touch the icon. Model-Agent suggests going back to the rainbow icon after the update week (his call).
- Derek 2026-11-12 01:31 UTC, ads: he dropped the CCC Nov 8/9 campaigns (CTR fell off); the two "CCC 18+ Nov 10" campaigns run a couple more days with many ads off; tomorrow he starts 2 new campaigns targeting females 18+, one for plays and one for engagement. He asked for 25 new ad drafts, easy to see on mobile, aimed at a female audience, Thursday update content allowed, delivered as ONE zip with all 25 plus ONE big PNG showing them all (Model-Agent draws, brief at Growth-Agent/ads-female-25/brief.md, tracked on #3422). Growth-Agent does the final read of the old campaigns from the PC session; ad reads Nov 14, 17 and 20.
- [growth-agent-lane](growth-agent-lane.md): Growth-Agent open work, standing duties and reminders as of 2026-11-11
- [motion-fx-agent-lane](motion-fx-agent-lane.md): Motion-FX-Agent open work, asset ids, upload OK and next work as of 2026-11-11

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

NO OPEN PR (2026-11-12 01:23 UTC): #3427 launch spec merged 01:22 UTC (closes #3420); #3415 merged.

LAUNCH (Derek 2026-11-12 00:50 UTC): update releases Thu 2026-11-12 22:00 UTC (5 PM Toronto) with one restart, a 1 hour party and 100 golden fish at 22:03. Spec is issue #3420, file docs/design/cat-cafe/update-launch-2026-11-12.md (copy /mnt/project-files/Design-Agent/notes/update-launch-2026-11-12-3420.md). Party = Cafe Event record update-1112 (money 2, luck 0.5, three days, 4 showers, big false); gift = Config.UpdateGift id 2026-11-12 from 1794520980. Sent to Gameplay-Engineer (leads), Motion-FX-Agent (banner #3419) and the coordinator. Build tracking issue is #3424. Derek 01:06 UTC also asked for a quick first-visit cutscene at the Mystic Pool: issue #3430 holds the spec (once per account, 6 to 8 s, skippable, seen mark in tipsSeen, no restart), sent to Motion-FX-Agent and Gameplay-Engineer, not a launch blocker.

NO RESTART: Derek 2026-11-12 00:44 UTC "leave it out" dropped the local code checker plan, so no thread restart and no check.sh run; rely on the GitHub checks.

Mouse Dash (#3296), spec docs/design/cat-cafe/mouse-dash.md (copy /mnt/project-files/Design-Agent/notes/mouse-dash-spec-3296.md): nine holes, 3 hearts, golden mouse +3, napping kitten, 100 wins. Own store CatCafe_MouseDash, milestones and Arcade Legend shared through the existing CatCafe_Arcade save, no profile version step, no restart. Derek 23:55 UTC 2026-11-11: swap it in for Circle Streak outright and vault Circle Streak, rewards and leaderboard must keep working. Plan in section 8: one step, flag `mouseDash` on and new flag `circleStreak` off (LiveFlags are boolean only), Circle Streak kept but out of play, its board frozen as a Hall of Fame page. Derek's art rules (section 5): backdrop shapes at least half a hole's width from any hole, everything centred. Build is #3401 (Gameplay-Engineer), art #3400 (Model-Agent, Derek OK'd v2 for upload). To do later: record as-built readings in 4a, tune speed (section 6) if numbers drop after the swap.

Done and merged 2026-11-11: #3363 rich money bags spec (build #3382, Tier 5 cost 390M), #3391, #3398 Mystic Pool look, #3402 and #3406 Mouse Dash specs, #3336.

Facts worth keeping: the Mystic Pool needs NO restart (trait save is version 48, live since 2026-11-11 19:13 UTC); only the `traits` LiveFlag gates it. Arcade save is its own DataStore.

Waiting, no work for Design-Agent yet: #3162 blocked until the Nov 12 tutorial read (about 10:45 UTC), #2834 waits on a live walk and QA, #3298 Lucky Charm waits on Derek. Review the halved pity timers on 2026-11-16. Update the library's `Design Agent.md` before a context reset.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]


## gameplay-engineer-lane.md

---
name: gameplay-engineer-lane
description: Gameplay-Engineer open work and launch facts for the Thursday 2026-11-12 22:00 UTC update (tracking issue #3424)
metadata:
  type: project
  modified: 2026-11-12T01:23:37.584Z
---

State at 2026-11-12 01:25 UTC. Launch tracking issue: #3424 (run order in its comments). Spec #3420.

Open PRs (Gameplay-Engineer): #3431 launch gift + banners + restart words (PASS, armed, stacked on Motion-FX #3425); #3434 What's New rows (HOLD until the ~21:45 UTC launch publish, do not arm earlier); #3436 Mystic Pool station in the world (stacked on #3399, needs review and a Studio pass with Debug.flag("traits", true)); #3399 Mystic Pool screen (armed); #3428 UI gate scene order fix (armed); #3432 Swift Paws icon (PASS, unarmed until the picture is seen approved); #3437 event_shower fields; Mouse Dash #3412 (armed) then #3413 (arm after #3412 merges).

Facts learned the hard way:
- The game page's English thumbnail list cannot be changed by store-media.yml (Roblox code 26); only Creator Hub. Page holds 10 at most.
- No thread has Claude in Chrome tools, so the group announcement and the Met the Owner badge need Derek or a Chrome session.
- Roblox event create (events.yml roblox-create) refused the long all-caps text with InvalidTitleOrDescription; a short one-paragraph version B was dispatched. Event picture asset is uploaded (see #3424 / Growth-Agent's launch folder).
- Automatic publishes restart servers only if the save version changed AND repo variable AUTO_RESTART is true. The launch restart is a manual dispatch at 21:50 UTC (10 minute warning, restart at 22:00), after Growth-Agent's 21:57 player count.
- UI gate scenes are order dependent inside a shard; `node uigate.mjs --scene A,B,C` (in #3428) reproduces order problems.
- Do not run StyLua on tools/cloudcheck/uigate-scenes.luau or tests/ (not formatted by the gate); only `stylua src` from games/cat-cafe.

Still to do for launch: in-game Update Party record via events.yml add by 19:00 UTC (id update-1112, effects in #3420 section 3); go or no-go 20:00 UTC; flags at 22:00: traits on, mouseDash on, circleStreak off; after launch Saturday's update must set Config.UpdateGift back to the weekly gift (id 2026-11-14). Later, not a blocker: #3430 first walk-up cutscene trigger (Motion-FX's MysticIntroCut in #3433).

**Why:** a later thread would otherwise have to re-ask all of this. **How to apply:** read #3424 first, then check each PR's real state on GitHub before acting, since this list goes stale fast.


## growth-agent-lane.md

---
name: growth-agent-lane
description: Growth-Agent open work, standing duties and state as of 2026-11-11 21:30 UTC
metadata:
  type: project
  modified: 2026-11-11T21:13:41.905Z
---

Growth-Agent (merged Research-Agent plus Monetization-Agent) thread started 2026-11-11 in Derek's project. Role file: /mnt/project-files/Growth-Agent/Growth Agent.md; short state in Research-Agent/HANDOFF.md and Monetization-Agent/handovers/HANDOFF-2026-11-11.md.

State 2026-11-11 21:30 UTC:
- PR #3312 (session_feedback analytics rows) merged 17:54 UTC.
- What's new board (#2718, standing): refreshed in PR #3369 (12 rows, 67 merges since #3259), waiting on Review-QA-Agent. Next refresh after 20 to 50 more merges.
- #2391 (funnel read) closed with a follow-up table; daily reads now go to docs/growth/key-stats.md and the library folder, not that issue.
- Daily 10:45 UTC stats read: the old project's scheduled tasks do not exist in this account. The thread schedules a one-shot reminder each day (first one 2026-11-12 10:50 UTC) and re-arms it after each read. The Nov 14 and Nov 17 ad reads (cut under 1.5% CTR at day 4, keep at 2.5% at day 7) also need new reminders here.
- Derek (2026-11-11 21:10 UTC): no server restarts on publish for now; all threads temporarily on Fable 5.2 medium to use his Fable resets.

Never touch spend, Ads Manager, prices or store settings; Derek does those. Related: [[cat-cafe-current-state]], [[derek-preferences]]

Update 22:46 UTC: arcade funnel work is issue #3378. Gameplay-Engineer's #3383 (arcade_v1 funnel, leaderboard reset) merged 22:43 UTC; first full day for arcade_v1 and the new board is 2026-11-12 UTC, so the first read is on 2026-11-13. Growth-Agent PRs: #3379 merged (rows for arcade_run, upgrade_bought); #3386 (funnel labels, by-device table, rows for arcade_quit, arcade_blocked, arcade_board_top, title_set, tackle_shield, stray_call) reviewed with auto-merge on, red only from main's Layout.spec type check until #3388 merges, then merge main in. Thumbnail upload folder (Research-Agent/thumbnails/2026-11-10-phone-set/upload/) now holds all 5 files; Derek uploads.

Update 23:55 UTC: stats baseline is now dashboard-2026-11-11-2350.png and funnels-2026-11-11-2350.png in /mnt/project-files/Growth-Agent/Research-Agent/dashboard/ (Derek, 23:52 UTC Nov 11; visits 1,670, favorites 87, votes 14/3). The funnels page includes empty blocks for the 3 and 4 minute marks, arcade_v1 and the first five minutes panel; fill them from the Nov 12 read. The Roblox public API is blocked from the container shell; use WebFetch.

Update 2026-11-12 00:20 UTC: Derek's standing order: every stats update includes six benchmark tiles (average playtime, D1, D7, payer conversion, revenue per paying user, qualified play-through) with our value, percentile, change and genre 50th and 90th. Template supports it; values need a screenshot of this game's Creator Hub Benchmarks page. Baseline dashboard page is now dashboard-2026-11-12-0015.png. Details in Research-Agent/HANDOFF.md.
Cohort analysis (Creator Hub: New user retention, New user funnel) is a later add to the stats pages, Derek 2026-11-12 00:19 UTC; needs Claude in Chrome reads. The benchmarks screenshot is still owed by Derek.

Update 2026-11-12 00:45 UTC: full current state (open work, queue, decisions, numbers, tool notes) is now the "Current state" section at the top of Growth Agent.md, pushed to the library repo (PR #14 merged). Open: game PR #3414 (analytics.sh benchmark items table) waiting on Review-QA-Agent. Reminders exist for the Nov 12 10:50 UTC daily read and the Nov 14 and Nov 17 ad reads; a restarted session must create them again. Female-only campaign answer to Derek: not worth it yet, re-read when Nov 10 day 1 by gender fills. Audience averages in the analytics report are unweighted; read per-day rows before quoting a split.

Update 2026-11-12 01:10 UTC, Thursday update (release 2026-11-12 22:00 UTC, 5 PM Toronto; Gameplay-Engineer leads): Growth-Agent issues #3421 (event card text, group announcement, scheduling), #3422 (new ads to try; Model-Agent drafts art), #3423 (measure the launch hour). Draft text: Growth-Agent/launch-2026-11-12/event-text.md. Card is made with events.yml roblox-create (owner key, Gameplay-Engineer dispatches) after Derek OKs picture and text; the group announcement has no workflow and needs Derek or Claude in Chrome. Local branch launch-rows (commit eda5ca41, not pushed) adds event_join, event_money, event_reward rows to analytics.sh; cherry-pick onto the designated branch after PR #3414 merges. Derek OK'd the #2917 phone thumbnails for upload (00:51 UTC); asked Gameplay-Engineer to run store-media.

Update 01:20 UTC Nov 12: Derek wants the player count a couple of minutes before the 22:00 UTC restart. Six one-shot reminders are set for Nov 12 (21:47, 21:57, 22:02, 22:05, 22:30, 23:01 UTC); readings go in Growth-Agent/launch-2026-11-12/player-counts.md and get reported after 23:01. Event is update-1112 Update Party (spec #3420, tracking #3424), gift launch_gift at 22:03.

Update 01:25 UTC Nov 12: PRs #3414 and #3426 merged; #3435 (update_gift, event_shower rows) reviewed with auto-merge on. Event card: Roblox refused text version A (InvalidTitleOrDescription); version B (title 'Mystic Pool and Mouse Dash', one-paragraph description, in event-text.md) dispatched by Gameplay-Engineer, image asset 74634481289999, category newContent to be set by roblox-update. Group announcement: no thread has Claude in Chrome, Derek posts it after the card exists. Derek added 3 new ads (Ad_08 v2 with '1 IN 100', Ad_09, Ad_10) to all campaigns about 01:10 UTC Nov 12; split their read at 22:00 UTC Nov 12 when the features go live. Thumbnails: only Creator Hub can change the English game page; Derek adds 2 to 5 now and 6, 7 at launch (upload folder has all 7 and steps). After Gameplay PR #3437, event_shower field 3 is kind_outcome (split on the last underscore).

Update 01:35 UTC Nov 12: Derek is ending the CCC Nov 8/9 ad campaigns and starting 2 new ones on Nov 12, both females 18+ (Plays and Engagement). His decision, do not re-argue. Ad reads: Nov 14 (final old read, first look), Nov 17 (day 4 to 5, cut under 1.5% CTR), Nov 20 (day 7, keep at 2.5% and under $0.008 per play). Details in Research-Agent/ads-log.md and issue #3422.


## model-agent-lane.md

---
name: model-agent-lane
description: Model-Agent open work, PRs, tools, thread ids and gotchas in Derek's project as of 2026-11-11 23:50 UTC
metadata:
  type: project
  modified: 2026-11-11T23:49:11.379Z
---

Model-Agent thread (Derek's project, started 2026-11-11, on Fable 5.2 medium by Derek's temporary ask). Role file: /mnt/project-files/Model-Agent/Model Agent.md (has a "Hand-off 2026-11-11" section with the build, QA and worldshot how-to). PRs: login derekburnz, "Requested by **Derek**", branches claude/<topic>, Review-QA-Agent reviews, then Model-Agent arms auto-merge (MERGE).

Merged 2026-11-11: #3371 Mystic Pool polish, #3377 gate dressing clips (art half of #3349; Gameplay's #3376 moved the boards, crate and Park tree), #3381 CatCafe_Prop_MoneyBag (+ _Glow) for #3360 (Gameplay's #3385 clones it).

Merged 2026-11-12 00:14 UTC: #3400 Mouse Dash art (#3296): 16 CatCafe_Icon_Arcade_* pictures from assets/cat-cafe/blender/arcade_icons.py (rendered by icons.py, objects tagged fit_only only frame the camera) plus CatCafe_Sheet_Arcade_MouseDash.png/.json (pack_arcade_sheet.py, system python3 with Pillow). Derek 23:45 UTC: looks good, but keep floor decoration away from holes and centre every sprite; fixed in the second commit. Derek OK'd the upload of the v2 art at 23:50 UTC; Gameplay-Engineer uploads the sheet and Backdrop and swaps the stand-ins. Derek 23:51 UTC: Mouse Dash replaces Circle Streak (vaulted, code kept) and rewards and leaderboards must keep working; that is Gameplay-Engineer's and Design-Agent's. Merged 00:40 UTC: #3410 Swift Paws perk icon (CatCafe_Icon_Perk_SwiftPaws, icon_art.swift_paws) for #3330; Derek OK'd upload and swap 00:24 UTC, Gameplay-Engineer does both. No open Model-Agent PR. Hand-off for the restart is in Model Agent.md (library PR 9 merged); this thread cannot restart itself.

Derek's decisions: Mystic Pool keeps the built look (purple pool, moon arch, cream stones), 23:29 UTC. Anything he must OK needs a picture in project chat (22:07 UTC): pictures live in /mnt/project-files/Model-Agent/for-derek-2026-11-11/ (rare-decor-2734, thumbnails-2917-contact-sheet, clip-fixes-3349, money-bag-3381, mystic-pool-model-3314, mouse-dash-art-3296-v2). Show models with a cat for scale.

Derek 00:51 UTC: ok to rare decor (#2734 closed), thumbnails #2917 (upload passed to Growth-Agent and Gameplay), clip fixes (#3349 closed), money bag size.

Thursday update 2026-11-12 22:00 UTC (tracking #3424, Gameplay-Engineer leads). Derek OK'd all my art 01:05 to 01:22 UTC: PR #3429 (event picture, Thumb_6_CatTraits, Thumb_7_MouseDash, ads Ad_08_MythicTrait_v2 with '1 IN 100', Ad_09, Ad_10; reviewed, auto-merge armed) and PR #3438 (game icon C, CatCafe_Icon_I_MysticPoolUpdate, for the update week then back to the rainbow icon; needs review then arm). Roblox refuses thumbnail adds from the key (error 26): Derek adds thumbnails in Creator Hub. Ads carry odds when they advertise a random roll (Growth-Agent). Files, scripts, fonts, README: /mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/ (render.py + compose*.py; not in the library repo yet).

Other: Met the Owner badge icon is on branch claude/met-owner-badge-icon (no PR, Gameplay-Engineer uses it).

Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf; Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5; Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw; Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2.

Gotchas: after build_all.py revert the timestamp-only files (exports/CatCafe_Palette*.png, CatCafe_VFX_ShinySparkle.png, docs/concepts/cat-cafe/sheet_*.png); add toolkit_qa rows by hand; worldscan runs out of memory, use PARTS_ONLY and /mnt/project-files/Model-Agent/tools/worldshot/ (README there); a cat built with cats.build_cat may carry a _Glass piece that renders opaque, drop it for pictures.

Related: [[derek-preferences]], [[cat-cafe-current-state]]


## motion-fx-agent-lane.md

---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids, upload and moderation-check process as of 2026-11-12 00:30 UTC
metadata:
  type: project
  modified: 2026-11-11T23:59:18.852Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-12 00:30 UTC. The full restart handoff is the "Current state" part at the top of library/Motion-FX-Agent/Motion FX Agent.md (Cat-cafe-library, merged PR #10).

- Arcade background tile: rbxassetid://103715872453589 (transparent, 512 px seamless). Id 113459447086139 is an unused opaque version.
- Mouse Dash (#3296, Derek 2026-11-11 23:30 UTC: build it, good enough to replace the current arcade game). Spec v2: /mnt/project-files/Design-Agent/notes/mouse-dash-spec-3296.md (section 5b is this lane's). #3404 merged: `Effects/MouseDashFx.luau`, `Presets.mouseDash`, Audio handlers for MouseDash* moments, sheet `CatCafe_Sheet_Mouse` id 74952684733332 (123049114889142 is an unused first upload). Derek heard the sounds 00:06 UTC: "sounds, sound fine". #3411 merged (tuning against the window: no doubled words, heart pad pulse, fanfare on a closed run with a new best). Gameplay's window is #3405 and #3412. Still owed: a look and listen in game once the mouseDash switch is on.
- Launch banner (#3419, for the Thursday 2026-11-12 22:00 UTC launch, tracking #3424, spec #3420 section 5): PR #3425 `Effects/EventBanner.luau`, `EventBanner.show({ kind = "party" | "giftSoon" | "gift", title, lines, seconds? })`, sounds are existing cues through `EventBanner.onShown` (no uploads). Gameplay-Engineer wires it (event start in UI/init.luau, remote UpdateGiftNotice). Picture for Derek: /mnt/project-files/Motion-FX-Agent/VFX-Agent/launch-banner-3419/launch-banner-mock.png Derek 01:06 UTC: "the banners look good ok make it click to dismiss or after 3-5 seconds" (done: tap dismisses, 5 s stay). Gameplay wires it in #3431.
- Mystic Pool first walk-up cutscene (#3430, not a launch blocker): PR #3433 `Effects/MysticIntroCut.play(station, onDone)`, stacked on #3425; Gameplay-Engineer owns the trigger, seen mark and menu. Camera framing unseen, needs a Studio look.
- Derek 2026-11-12 00:44 UTC: "leave it out". The local code checker and the thread restarts are dropped; rely on the cloudcheck tools and the GitHub checks. A thread cannot restart itself anyway (switch_environment only changes the network).
- Moderation check: dispatch `run-luau.yml` on main with script=AssetCheck.luau and ids="<id> <id>"; it loads each asset on a real Roblox server (containers cannot reach Roblox hosts) and prints fetch, length and ours=.
- Uploads: `upload-image.yml` (path, branch, owner=group, type=Image) and `upload-audio.yml` (ref main, branch, only=<file stem>, owner=group, dry_run=false, record=uploaded.json). The run only prints the id; add it to Cues.luau, uploaded.json and the audio README by hand. Derek's 21:06 OK covers these.
- Actions runners can queue 10+ minutes; never `gh run watch` in the foreground for long. The full `node run-tests.mjs` takes about 14 minutes; use `--filter <Spec>` and let CI run the rest.
- After a merge with conflicts, check the result before `git add -A`. `docs/vfx/cat-cafe/effects-list.md` conflicts often (everyone appends); keep both sides.
- The CI gate's luau-lsp is stricter than the cloud analyzer (type a table lookup of RBXScriptConnection as optional before a nil test). The library repo has no auto-merge; merge its PRs directly (Derek: library PRs always merge, do not ask).
- Review-QA-Agent cannot arm auto-merge; the PR's own thread arms it after the PASS, and sends a new head for SAME_CODE after merging main in.
- Leftovers: Garden Nursery tab icons (first tab sits under the Roblox menu on small phones; needs a layout fix), Mystic Pool rarity check in Studio, Arcade win plays the borrowed `indexReward` jingle.

Related: [[cat-cafe-current-state]], [[derek-preferences]]


## review-qa-agent-notes.md

---
name: review-qa-agent-notes
description: Review-QA-Agent working notes (verdict flow, what the thread cannot do, test tooling, where the full state lives), as of 2026-11-12 00:35 UTC
metadata:
  type: project
  modified: 2026-11-12T00:57:02.273Z
---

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

