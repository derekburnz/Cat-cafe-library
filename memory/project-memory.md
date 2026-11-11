# Catch a Cat Cafe: project memory (Derek's project, set up 2026-11-11)

Word-for-word copy of the project memory files (rule 29), as of 23:51 UTC 2026-11-11.

## MEMORY.md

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
- Derek 2026-11-11 21:10 UTC: NO server restarts on publish for now (lots of players on), until he says otherwise. Threads keep working through the issues and PRs they can do without his input.
- Derek 2026-11-11: all threads and the project default model are temporarily on Fable 5.2 medium (he has 2 Fable usage resets). Switch back when he says so: Opus 5.5 high for Gameplay-Engineer and Model-Agent; Opus 5.5 medium for Design-Agent, Review-QA-Agent, Motion-FX-Agent; Sonnet 5.5 for Growth-Agent and Sync-Agent; project default claude-opus-5-5[1m].
- Derek 2026-11-11 23:51 UTC, Mouse Dash (#3296): he OK'd the fixed art (v2, #3400) for upload, then said "Swap this in for the current arcade game and vault the other one" and "make sure the rewards/leaderboard stuff still works". Read as: Mouse Dash replaces Circle Streak outright (no side by side), Circle Streak is vaulted (out of play, code and assets kept), and daily prizes, leaderboard and Arcade Legend title must keep working through the swap. Gameplay-Engineer builds, Design-Agent updates the spec.
- [growth-agent-lane](growth-agent-lane.md): Growth-Agent open work, standing duties and reminders as of 2026-11-11
- [motion-fx-agent-lane](motion-fx-agent-lane.md): Motion-FX-Agent open PRs, asset ids, upload OK and next work as of 2026-11-11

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
description: Design-Agent thread's open work and thread ids in the 2026-11-11 project (rich money bags #3360 spec and what waits)
metadata:
  type: project
  modified: 2026-11-11T20:54:21.610Z
---

Thread ids (project chan_01MCxxGJfsqHYWej39x2j9jk, prefix cmsg_01MCxxGJfsqHYWej39x2j9jk): Design-Agent ...PLZP7qMpebFMmjtM1UJtJw, Gameplay-Engineer ...RceKfPpTMbdcBeJfbWjUPf, Review-QA-Agent ...5SFFx6iyzrxqoPEvMMm1p5, setup thread ...Ecp1oR3DmQDkuH7RPeBGow.

2026-11-11 21:00 UTC: #3360 rich money bags spec written (docs/design/cat-cafe/rich-money-bags.md, copy in /mnt/project-files/Design-Agent/notes/rich-money-bags-3360.md). Root cause of short timers: RichTipService.open clamps expiresAt to dusk. Spec: bag 180 s from drop, no dusk clamp, up to 3 per plot, owner only, missed bag pays nothing. Sent to Gameplay-Engineer. PR #3363 (docs only, branch claude/project-thread-gmf5up) opened 21:02 UTC, review asked of Review-QA-Agent. Branch prefix for this project is claude/ (Derek 20:58 "go with whatever you recommend").

#3359 arcade part 4 numbers given to Gameplay-Engineer 21:05 UTC: start shrink 0.60, step every 5, MAX_STEP 20, shrink step 0.96, window step 0.97, floor 0.30 s, gaps unchanged. To do after it merges: update new-activities.md section 2 to match.

21:20 UTC: #3363 merged 21:23 UTC (issue #3360 stays open for the Gameplay-Engineer build). #3336 re-passed at de4c87ec and is armed. #3336 (rank chat titles, branch friend/rank-titles) was dirty; merged main in as de4c87ec (comment-only conflict in LeaderboardService.luau), asked Review-QA-Agent for a re-pass, then arm auto-merge (could not subscribe to its PR events, so check it by hand). Next open design issues with no work waiting: #3162 blocked until the Nov 12 tutorial read, #2834 waits on live walk and QA, #3298 Lucky Charm and #3296 Mouse Dash wait on Derek.

21:38 UTC: #3360 build made the Pace check "Tier 5 over 2 h with 4x Money" fail (median 1 h 59). Design call: raise Tier 5 cost 370M to 385M if median is then 2 h 02 or more, else 390M; never relax the floor or cut the bag. Gameplay-Engineer records it in decisions and economy-ladder section 3.

21:57 UTC: #3360 build is PR #3382 (Gameplay-Engineer) with Tier 5 cost 370M to 390M (4x Money median 2 h 02, free 4 h 16). After it merges, check the spec's as-built notes.

22:35 UTC: #3336 rank chat titles merged 21:36 UTC. Design-Agent has no open PR. Main's strict type check was red until fix #3388 (Layout.spec too complex); merge main again after it lands if a PR goes red on that check.

22:45 UTC: Derek's calls on Mouse Dash and Mystic Pool sent to the coordinator with pictures in /mnt/project-files/Design-Agent/for-derek-2026-11-11/ (rule: every ask for his OK needs a picture). PR #3391 (docs: Circle Streak spec matches #3359 build) open on claude/project-thread-gmf5up, review asked; arm auto-merge after the pass.

23:22 UTC: PR #3391 merged. Design-Agent has no open PR. Waiting on Derek (via coordinator): Mouse Dash, Mystic Pool model and restart.

23:35 UTC: Derek approved the built Mystic Pool model (purple pool, moon arch, cream stones; /mnt/project-files/Model-Agent/for-derek-2026-11-11/mystic-pool-model-3314.png) over the pink concept. PR #3398 updates trait-station.md section 1; review asked, arm auto-merge after the pass. CORRECTION: the Mystic Pool needs NO restart; the trait save step is version 48 (#3335), live since the 19:13 UTC restart. Only the `traits` LiveFlag gates it (UI, effects, Pace gate first). The library handoff's "Mystic Pool restart publish" item is stale.

23:31 UTC Derek on Mouse Dash: "build mouse dash if making it high enough quality it honestly should replace the current game". Unpaused #3296; writing the full spec with a replace-Circle-Streak plan, then hand to Gameplay-Engineer (art asks to Model-Agent, effects and sound to Motion-FX-Agent). Arcade save is its own DataStore (no profile version step, no restart).

23:45 UTC: Mouse Dash v2 spec written (docs/design/cat-cafe/mouse-dash.md; copy /mnt/project-files/Design-Agent/notes/mouse-dash-spec-3296.md; mockup for-derek-2026-11-11/mouse-dash-v2-concept.png). Nine holes, 3 hearts, golden mouse +3, napping kitten, 100 wins, milestones SHARED with Circle Streak (existing CatCafe_Arcade save), own store CatCafe_MouseDash, flags mouseDash and mouseDashMain (LiveFlags are boolean only), no restart. Handed to Gameplay-Engineer (build), Motion-FX-Agent (5b), Model-Agent (sheet, needs Derek's OK before upload). DONE 23:50 UTC: #3398 merged; the spec is PR #3402 (head 768f11c4f, review asked; arm auto-merge after the pass). Build is #3401 (Gameplay-Engineer, as-built readings in spec 4a), art is #3400 (Model-Agent, notes in 5a; upload waits on Derek's OK of /mnt/project-files/Model-Agent/for-derek-2026-11-11/mouse-dash-art-3296.png).

23:47 UTC: #3402 passed review and is armed. Next Mouse Dash spec edit (after #3402 merges, new PR) must add to 4a: golden window = max(0.75 x window, 0.40 floor); a missed golden mouse does not break the heart-back streak (only a grey escape or a tapped kitten). Gameplay-Engineer told.

23:50 UTC: Derek on the Mouse Dash art: "looks good" but the top-left backdrop symbol is too close to a spawn hole and distracting, and some kittens/things look off centre. Both rules plus the two review follow-ups are written into the spec on LOCAL branch mouse-dash-followup (and the shared copy). TO DO: when #3402 merges, restart claude/project-thread-gmf5up from main, merge mouse-dash-followup, push, open a PR, ask Review-QA-Agent, arm.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]


## gameplay-engineer-lane.md

---
name: gameplay-engineer-lane
description: Gameplay-Engineer open PRs, what waits on what, and CI gotchas as of 2026-11-11 22:30 UTC
metadata:
  type: project
---

State 2026-11-11 22:30 UTC. Full notes: Cat-cafe-library library/Gameplay-Engineer/HANDOFF.md (updated 22:00 UTC).

Merged today: #3368 Met the Owner badge, #3372 arcade cabinet spot, #3373 arcade background.
Armed after Review-QA-Agent PASS, waiting on slow CI: #3365 crates (closes #3362), #3366 arcade feel (then close #3359), #3367 Lost and Found, #3375 analytics field clean, #3376 Index Boards (part of #3349), #3382 money bags, #3383 arcade reset and arcade_v1 funnel, adopted friend/ PRs #3357 #3337 #3311 #3310.
Waiting: #3384 new feature events (PASS at 57d6a6d8, arm only after #3383 merges and its head has main with green CI). #3385 money bags follow-up (collect any bag, total line, bag model, fade), in review, stacked on #3382.
After #3383 is live: write the reset time on issue #3378 and tell Growth-Agent and the coordinator.

Arcade reset is a board store rename plus `epoch` on the arcade save (Arcade.BOARD_EPOCH 2). Never rename a save store while old servers run: daily prizes would pay twice (Review-QA-Agent finding).

CI gotchas: CI luau-lsp is stricter than local analyze (no `pcall(fn, args)` on a function returning nothing, no `tbl[key] == nil` on Model or Vector3 values). UI timing changes need the uigate scene updated. Intro.luau copies Layout's Index Board numbers. decisions.md appends conflict between PRs, merge main and keep both. Library repo has no GitHub auto-merge: merge library PRs directly (Derek: always merge, do not ask). Full local uigate takes over 10 minutes; run single scenes.

Related: [[cat-cafe-current-state]], [[derek-preferences]]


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

Open: #3400 Mouse Dash art (#3296), branch claude/mouse-dash-art: 16 CatCafe_Icon_Arcade_* pictures from assets/cat-cafe/blender/arcade_icons.py (rendered by icons.py, objects tagged fit_only only frame the camera) plus CatCafe_Sheet_Arcade_MouseDash.png/.json (pack_arcade_sheet.py, system python3 with Pillow). Derek 23:45 UTC: looks good, but keep floor decoration away from holes and centre every sprite; fixed in the second commit. Derek OK'd the upload of the v2 art at 23:50 UTC; Gameplay-Engineer uploads the sheet and Backdrop once #3400 merges and swaps the stand-ins.

Derek's decisions: Mystic Pool keeps the built look (purple pool, moon arch, cream stones), 23:29 UTC. Anything he must OK needs a picture in project chat (22:07 UTC): pictures live in /mnt/project-files/Model-Agent/for-derek-2026-11-11/ (rare-decor-2734, thumbnails-2917-contact-sheet, clip-fixes-3349, money-bag-3381, mystic-pool-model-3314, mouse-dash-art-3296-v2). Show models with a cat for scale.

Still waiting on Derek's look: #2734 rare decor, #2917 thumbnails (upload folder holds only file 1 of 5, Growth-Agent to fill), #3349 clip fixes, money bag size (2.4 studs, taller than a sitting cat).

Other: Met the Owner badge icon is on branch claude/met-owner-badge-icon (no PR, Gameplay-Engineer uses it). Minor audit leftovers not worth a PR: Woods cannon step under a palisade post, Alley crate stack 0.45 into a Warehouse step (Layout, Gameplay's).

Thread ids: Gameplay-Engineer cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf; Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5; Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw; Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2.

Gotchas: after build_all.py revert the timestamp-only files (exports/CatCafe_Palette*.png, CatCafe_VFX_ShinySparkle.png, docs/concepts/cat-cafe/sheet_*.png); add toolkit_qa rows by hand; worldscan runs out of memory, use PARTS_ONLY and /mnt/project-files/Model-Agent/tools/worldshot/ (README there); a cat built with cats.build_cat may carry a _Glass piece that renders opaque, drop it for pictures.

Related: [[derek-preferences]], [[cat-cafe-current-state]]


## motion-fx-agent-lane.md

---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids, upload and moderation-check process as of 2026-11-11 23:15 UTC
metadata:
  type: project
  modified: 2026-11-11T23:08:06.305Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-11 23:15 UTC.

- Merged: #3364 station ring icons (closed #3347), #3370 station reveal fanfare id 119242621398873, #3380 AssetCheck tool.
- Arcade background tile: rbxassetid://103715872453589 (transparent, 512 px seamless), wired by Gameplay-Engineer in #3373. Id 113459447086139 is an unused opaque version.
- PR #3392 (closes #3389): Mystic Pool sounds, sheet `CatCafe_Sheet_Pool` id 86210298933711, cues poolDrop, poolStep, poolReveal, poolMythic; `Effects/MysticPool.onBeat` feeds `Audio`. Reviewed, auto-merge on.
- PR #3387: money bag effect `Effects/MoneyBag.luau`, stacked on Gameplay's #3382 (rich money bags). Reviewer PASS at 01c0e7ad3. After #3382 merges: merge main in, wait for green CI, send the new head to Review-QA-Agent for SAME_CODE, then arm auto-merge. No new bag sound needed (drop plays richArrive, collect plays richTip).
- PR #3395 (closes #3394): AssetCheck takes ids from the `ids` input of `run-luau.yml`. To check that an upload passed moderation once this merges: dispatch `run-luau.yml` on main with script=AssetCheck.luau and ids="<id> <id>"; it loads each asset on a real Roblox server (containers cannot reach Roblox hosts). Before it merges, edit IDS on a branch instead.
- Uploads: `upload-image.yml` (path, branch, owner=group, type=Image) and `upload-audio.yml` (ref main, branch, only=<file stem>, owner=group, dry_run=false, record=uploaded.json). Derek's 21:06 OK covers these.
- Actions runners can queue 10+ minutes when many threads push; never `gh run watch` in the foreground for long.
- After a merge with conflicts, check the result before `git add -A` (conflict markers were pushed once to docs/decisions.md).
- Review-QA-Agent cannot arm auto-merge; the PR's own thread arms it after the PASS.
- Reviewer's non-blocking note: station icon ids live twice (client ShopIcons, server WorldBuilder literals); a shared table would stop drift.
- Leftovers: Garden Nursery tab icons (first tab sits under the Roblox menu on small phones; needs a layout fix), Mystic Pool rarity check once Gameplay wires the menu (#3314), Arcade win plays the borrowed `indexReward` jingle (candidate for its own sound).

Related: [[cat-cafe-current-state]], [[derek-preferences]]


## review-qa-agent-notes.md

---
name: review-qa-agent-notes
description: Review-QA-Agent working notes for this project (how verdicts flow, what the thread cannot do, test tooling limits), from 2026-11-11
metadata:
  type: project
---

Review-QA-Agent (thread started 2026-11-11) notes that the library role file does not have:

- The reviewer thread cannot arm auto-merge: the session permission check refuses it ("Merge Without Review") when the reviewer arms a PR it reviewed. Owners arm their own PRs after a PASS on the exact head. The old `ccr/auto_merge` commands in the role file do not work from this thread.
- Verdict flow (coordinator, 2026-11-11): owners ask for reviews directly with `message_thread` and get the verdict directly; the coordinator gets only a one-line verdict to post for Derek.
- Derek, 2026-11-11 21:10 UTC: no server restarts on publish for now (many players on). Every review states whether the PR needs a restart; flag any that only works after one.
- cloudcheck in a cloud thread: the full `run-tests.mjs` takes about 15 minutes alone and about 2 GB. Never run more than one full suite at a time (five in parallel hit the memory limit, crashed batches and made Stress.spec fail on time). Use `--filter <Spec>` for the PR's own specs plus Stress, and leave the full suite to CI. One `npm ci` in the main clone, then symlink `node_modules` into each git worktree.
- GitHub job logs returned 502 on 2026-11-11; reproduce locally instead.
- Old friend/ PRs with no owner thread (#3357, #3337, #3311, #3310) were handed to Gameplay-Engineer to merge main in and re-arm; all four passed review on code.

**Why:** a fresh thread would otherwise retry arming and parallel test runs.
**How to apply:** read with [[cat-cafe-current-state]] and the role file `library/Review-QA-Agent/Review QA Agent.md`.

