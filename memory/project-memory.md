# Catch a Cat Cafe: project memory (Derek's project, set up 2026-11-11)

Word-for-word copy of the project memory files (rule 29), as of 22:07 UTC 2026-11-11.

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

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]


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


## model-agent-lane.md

---
name: model-agent-lane
description: Model-Agent open work, PRs, tools and gotchas in Derek's project as of 2026-11-11 21:40 UTC
metadata:
  type: project
---

Model-Agent thread (Derek's project, started 2026-11-11 20:59 UTC, runs on Fable 5.2 medium by Derek's temporary ask 21:11 UTC). Role file: library/Model-Agent/Model Agent.md (written by the friend's project; PR attribution here is login derekburnz, "Requested by **Derek**", branches claude/).

State 2026-11-11 21:40 UTC:
- Sage Sorrel and the Mystic Pool model were already merged in #3329 (friend/mystic-pool). Polish pass (moon arch, _Runes_Glow, _Lantern_Bulb, crystals, kerb) is PR #3371, reviewed PASS by Review-QA-Agent, auto-merge on. Behind the `traits` flag.
- Met the Owner badge icon (#3324): badge 22 "MetOwner" in badge_icons.py, pushed on branch claude/met-owner-badge-icon (no PR; Gameplay-Engineer stacks the badges.sh row and creates the badge).
- #3349 Ruins sign: the clip is the Index Board standing inside the gate dressing in all six gated areas. Fix is Layout.indexBoards z -4 to -7 (Alleyway stays -4) plus the Alley crate x = AO - 3.5. Handed to Gameplay-Engineer (Layout.luau is theirs); details in the issue comment.
- #3347 station ring icons belong to Motion-FX-Agent (coordinator, 21:01).
- Next in lane: #2834 Desert and Ruins detail-props pass; #2734 and #2917 wait on Derek's look.

Tools and gotchas learned:
- Cloud bpy: `uv venv -p 3.13 /home/user/.venv-bpy && uv pip install -p /home/user/.venv-bpy/bin/python bpy numpy` takes about 2 minutes (bpy 5.3.0).
- After any build, revert files that only change by timestamp: exports/CatCafe_Palette*.png, CatCafe_VFX_ShinySparkle.png, docs/concepts/cat-cafe/sheet_*.png.
- tools/merge_qa.py is not in the game repo; add the asset's row to exports/toolkit_qa.md by hand from the --out file.
- worldscan.mjs runs out of memory in its checks with seven areas, but writes world-parts.tsv first. library/Model-Agent/tools/worldshot/ renders that list in Blender with real colours and has true turned-box overlap tests (README there).
- Review-QA-Agent cannot arm auto-merge (permission check); the author thread arms it after the PASS.

Related: [[cat-cafe-current-state]], [[derek-preferences]]

Update 2026-11-11 22:00 UTC: PR #3377 (gate dressing clips, art half of #3349) passed review and has auto-merge armed. PR #3381 adds CatCafe_Prop_MoneyBag (+ _Glow) for #3360, 480/500 tris, pivot base centre, front -Z; waiting on Review-QA-Agent, then arm auto-merge (MERGE). Gameplay-Engineer told the asset name. Met the Owner badge icon sits on branch claude/met-owner-badge-icon (no PR, Gameplay-Engineer uses it). Renders in /mnt/project-files/Model-Agent/renders/.


## motion-fx-agent-lane.md

---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids and upload process as of 2026-11-11 21:15 UTC
metadata:
  type: project
  modified: 2026-11-11T21:15:06.845Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-11 21:15 UTC.

- PR #3364 (closes #3347): six station ring icons drawn in the clean style (source `assets/cat-cafe/ui/icons-clean-2026-11-03/source/icons.js` batch 4, render with `iconshot.cjs`), uploaded group owned by `upload-image.yml` run 43100302103. Review-QA-Agent passed it; auto-merge on. Sheet: /mnt/project-files/Motion-FX-Agent/VFX-Agent/station-icons-3347/.
- PR #3370 (part of #2687): station reveal fanfare id 119242621398873 (`upload-audio.yml` run 43101011410). Needs review, then auto-merge.
- Derek, 2026-11-11 21:06: "OWNER_KEY from public repo for anything" = OK to run uploads through the game repo's Actions (owner=group). 21:10: no server restarts on publish for now; keep working issues without his input. 21:11: all threads temporarily on Fable 5.2 medium.
- Review-QA-Agent cannot arm auto-merge; the PR's own thread arms it after the PASS.
- Reviewer's non-blocking note: station icon ids live twice (client ShopIcons, server WorldBuilder literals); a shared table would stop drift.
- Next in lane: Garden Nursery tab icons (first tab sits under the Roblox menu on small phones), Arcade follow-ups #3359, Mystic Pool rarity check once Gameplay wires the menu (#3314).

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

