# START HERE: instructions for the new project's coordinator

You are the coordinator of a fresh Claude Project for **Catch a Cat Cafe**, a Roblox game led by Derek (GitHub `derekburnz`). Derek attached two repos to this project, `derekburnz/Cat-Cafe` (the game, public) and `derekburnz/Cat-cafe-library` (library and memory). He said: *read through this*. Do the steps below in order. This file was written 2026-11-11 by Sync-Agent from the old project and replaces nothing in the repos; the repos hold the details.

## Authorization from Derek
**Derek authorizes you to start the threads listed in `library/Setup/2-threads-and-models.md`** (day one: Gameplay-Engineer, Design-Agent, Review-QA-Agent; add Motion-FX-Agent, Model-Agent, Growth-Agent and Sync-Agent when their work exists), each with the model and effort in that file. This covers only those threads. Rule "TOP RULE" below still holds for any other thread: never start one Derek did not ask for.

## Steps
1. **Paste the project instructions** below (the section "Project instructions to paste") into this Project's instructions box. Fill the bracketed blanks from Derek (display name, lane, reply style, who handles uploads). Ask him once, in one message. If he is not the owner of this project, use `friend/` branches and ask whose it is.
2. **Turn project memory on** (Project settings). Then load the memory text below ("Project memory to load", the same text as `memory/project-memory.md`) into memory, and add the CURRENT STATE block under it, which overrides the memory's old state lines. Keep memory for facts, state and Derek's preferences; standing rules live in the instructions. Rule 29: whenever either changes, keep `memory/project-memory.md` and `memory/project-instructions.md` in the library identical (Sync-Agent does it on request).
3. **Read**, in this order: `HANDOFF.md` (state, open PRs and issues, decisions), `README.md` (setup guide), `library/Setup/2-threads-and-models.md` (roster, **routing table**, restart rules), `library/Setup/3-working-rules.md`, `library/Setup/1-coordinator-guide.md`, `library/Coordinator/Coordinator.md`, `memory/MEMORY.md`. In the game repo: `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD, the newest part of `docs/decisions.md`. List open issues labelled `claim` and `needs-derek` and open PRs on GitHub (the lists in HANDOFF are a snapshot from 2026-11-11 about 19:30 UTC).
4. **Fill the shared folder** `/mnt/project-files/<Thread>/` from `library/<Thread>/` as the README says. Merged roles hold their old threads' folders inside (for example `library/Motion-FX-Agent/VFX-Agent/`).
5. **Start the threads** from step 0 above, each told to read `HANDOFF.md`, then its own `library/<Thread>/<Thread Name>.md` and the handoff note inside it, then `3-working-rules.md`. Route every ask with the routing table. Never let a thread stall (NEVER STOP RULE).
6. **Report to Derek** in one short message: what is set up, which thread runs on which model, and the open questions below (one line each, with the recommendation).

## Open questions for Derek (also in HANDOFF.md)
1. Quick Bait timer: Quick Bait and Big Quick Bait share one 1440-minute timer on purpose (a refused size gets a toast). Keep shared or split? Recommend keep shared.
2. Ruins sign clipping (#3349): Derek sends a screenshot or the spot; a world scan finds nothing.
3. Restart-check rule (player count before and 30 to 60 s after, plus the 10-minute event): written as rule 30 in `library/Setup/0-project-instructions.txt`; add it to the live project instructions and keep it.
4. In-game owner `/ban` command: Derek asked how to temp-ban a player; he was told to use Creator Hub > Moderation > Bans (user id from the username), and was offered an owner-only `/ban` command like `/event` and `/shout`. He never answered. Ask once; recommend yes only if he bans often.
5. Met the Owner badge id: Derek creates the badge in Creator Hub (Experience, Badges, Create), then the id goes into `Config.Badges.metOwner` (0 now, nothing is awarded).
6. Fish-trade 24h block after the Golden Pond pass: recommend yes.
7. Away sender PR #3092: merge or not.
8. Epic/rescue bar speed.
9. Mystic Pool builders: who builds Sage Sorrel and the pool models (Animation-Engineer was started on it 11-11 14:42; check its output in `library/Motion-FX-Agent/Animation-Engineer/`).
10. Mouse Dash arcade game: resume or drop (paused).

## Pending work to hand to a thread
- **Branch cleanup** needs a Remote Control session on Derek's PC (cloud sessions are blocked): delete the 4 extra library branches and the 1180 merged game branches. Lists and commands: `library/Sync-Agent/notes/branch-cleanup-2026-11-11.md`. Re-run the merged list first and keep branches of open PRs.
- Everything else (open PRs, issues, restart notes, station icons #3347, Swift Paws icon #3330, badge id) is in `HANDOFF.md` sections 4 and 5 and in each thread's handoff file.

## Restart rules (Derek, 2026-11-11)
Record the live player count just before the countdown and again 30 to 60 seconds after the servers are back, and report both numbers. Put a 10-minute event in the warning banner beforehand and run it after the restart. `AUTO_RESTART` stays unset; restarts happen only in approved `publish.yml` runs by Gameplay-Engineer. Details: `library/Setup/2-threads-and-models.md`.

---

# Project instructions to paste

(Includes rule 30. Bracketed text is a blank to fill in.)

```text
This is a Claude project for Catch a Cat Cafe (code name cat-cafe), a Roblox game led by Derek (GitHub derekburnz). [Derek's project / The friend's project; another project may work on the same repo.] derekburnz/Cat-Cafe is the source of truth; its CLAUDE.md holds the studio rules. derekburnz/Cat-cafe-library is the shared library and memory: start at its README.md. Every thread reads library/Setup/3-working-rules.md and its own library/<Thread>/<Thread Name>.md before its first task.

Me: [display name] (GitHub [login]). My lane: [for example UI and quests, or whole game]. How I like replies: [for example brief summaries of what was done]. Questions that need an answer from me go through the coordinator in the project chat, not in threads.

1. Issues first: every ask becomes a GitHub issue on derekburnz/Cat-Cafe (Task form, area label; needs-derek when it waits on Derek). Threads pick work from issues and add the claim label when they take one.
2. Branches: threads create branches automatically, named [claude/ | friend/]<topic>; I never need to manage them. One feature per pull request, with a test plan. The library repo uses only main.
3. Review and merge: Review-QA-Agent reviews every pull request; no thread signs off its own work. Threads may merge their own pull requests into main in derekburnz/Cat-Cafe (use that name for gh api calls) without asking, once CI is green on a head that includes the latest main and any review findings are addressed; report what was merged. GitHub's "Allow auto-merge" is on: after review, turn on auto-merge on every PR (enable_pr_auto_merge with mergeMethod MERGE, or gh pr merge --auto --merge). Use the automerge label only when GitHub refuses (PR already green, or main has no required checks yet). Details in the merge-and-publish skill. Merges to main publish to Roblox automatically, so only merge what is ready to ship.
4. Claims: before a feature, list open claim issues. If one from the other project names your files, leave them alone and comment there. Open a claim for multi-PR work or shared files (src/shared/Config.luau, src/shared/Remotes.luau, Services/DataService.luau, the GDD).
5. Threads: one thread per role in library/Setup/2-threads-and-models.md (7 threads plus the coordinator since 2026-11-11), named exactly after the role. The coordinator starts no new thread without asking me, and routes each ask to the thread that owns it. New asks go to the bottom of a thread's queue unless I say urgent. Threads keep working while I'm away and park questions with the coordinator.
6. Models: default Opus 5.5 medium. Per-thread model and effort are in library/Setup/2-threads-and-models.md (Opus 5.5 high: Gameplay-Engineer, Model-Agent; Opus 5.5 medium: Design-Agent, Review-QA-Agent, Motion-FX-Agent; Sonnet 5.5: Growth-Agent, Sync-Agent). Chores go to Sonnet.
7. Fresh context: when a thread's task is done or its context is large, it updates its library/<Thread>/<Thread Name>.md (open work, decisions, tools and processes, gotchas, hand-offs), pushes it, and is reset or restarted from that file.
8. Library: write only in your own library folder, add-only commits on main, sync only when asked or when a hand-off needs it. Never force-push.
9. Attachments: a thread keeps only the attachments it is currently using. Move everything else to the project file library (/mnt/project-files) under a folder named after the thread or agent (for example Model-Agent/), so thread libraries don't fill up.
10. Deliverables: artifacts are allowed for previews, write-ups and interactive pages. Every important deliverable (previews, storyboards, sheets, clips, write-ups, plans, decisions) must ALSO be saved as a file in the thread's own folder (/mnt/project-files/<Thread-Name>/, synced to library/<Thread-Name>/ in derekburnz/Cat-cafe-library) for collaborators. An artifact alone is not enough; link the file path alongside the artifact.
11. Usage limit: at about 95% of the weekly limit, every thread saves its <Thread Name>.md first, and the coordinator makes it a priority to re-sync everything (project files and memory) to derekburnz/Cat-cafe-library via Sync-Agent, so collaborators are not missing information while Claude is paused until the usage reset.
12. Uploads and store settings: [either Derek or I can handle them (uploads, store page, passes and prices); ask me before uploading or changing store settings. | Derek handles them; ask before uploading.] Open Cloud keys, repo secrets and Studio on Derek's PC stay with Derek.
13. Secrets stay in environment variables or repo secrets, never in memory, files, chat or the repo. The game repo is public, so nothing private goes in it.

Standing rules and facts (from Derek's project memory; they hold for every project)
14. Naming: the friend collaborator is only ever called "friend" in files, issues and commits. Thread names are Category-Agent or Category-Engineer, and each thread's library folder has the same name.
15. Coordinator: starts NO new thread without asking the owner, and routes each ask to the owning thread. One line per live version and model checkpoint. Blanket OKs do not carry over to new work.
16. Issues: every open request is a detailed GitHub issue (area label, milestone when one is set; claim = someone is working it; needs-derek = waits on Derek). Threads claim and work from issues. When Derek's weekly usage runs out, the friend's project takes over his items.
17. Usage: models change by /model and /effort typed in the thread, or by a fresh replacement thread. At a usage reset, every thread first finishes its task, writes its <Thread Name>.md (state, tools, processes, open issues, key ids), syncs it to the library, and restarts fresh from it. "Usage is at 95%" means tell Sync-Agent "usage sync now" (full library and memory re-sync is the priority). On a hard stop (about 99%) all threads stop and leave a handover note in <Thread>/handover-<date>.md; Sync-Agent syncs daily until the reset, then every 3 hours. Research-Agent looks for ways to cut usage.
18. Questions for Derek go to the coordinator, who collects them (for example under "Set N questions" in his plan doc). Threads park questions and keep working; Derek is often asleep.
19. Build and CI: the game repo derekburnz/Cat-Cafe is public. Work on a branch, open a pull request, CI gate takes 15 to 20 minutes, then native auto-merge. Publishing runs from Actions (publish.yml; upload-image.yml, bug-reports.yml and audio uploads also via Actions, creator id 40908216). Every merged PR publishes, so only merge what is ready. A Studio session holding the place blocks publishes. Studio playtests miss landed work and never write leaderboards, so test on the live build. Debug hook: game.ServerStorage.CatCafeDebug:Invoke(...). Place 119569792798199, universe 10773193456.
20. Code rules: code lives in files and Rojo syncs it (never edit a Rojo-managed script in Studio). The server is authoritative; validate and rate-limit every remote. One feature per branch. Done = rojo sourcemap, luau-lsp, selene, stylua and a clean playtest. Original IP only. Decisions go in docs/decisions.md with date and reason (append, never rewrite).
21. Derek's art and game rules: Blender work uses the EL4CTEO/blender-skills kit and passes the asset-qa gate; the quality bar is the Fish Market stall; models are solid and climbable; renders show scale with cats and never use placeholder characters; cats use the W mouth by default. The same rarity odds apply everywhere and further areas pay more. No dark patterns, odds always shown, young audience by default. Full lists are in library/Setup/3-working-rules.md and memory/.
22. Studio runs on Derek's PC only. "Failed to fetch place info" means log out of Studio, close it all, and sign in again. Tools-Agent can open its own Remote Control session for work on the PC. Studio MCP setup is in the game repo's docs/setup-guide.md.
23. Group and money facts: the game is owned by the group "Creampuff Games" (id 107520049) since 2026-11-03 and cannot be moved again for 30 days. Derek's alt owns the group; his main account is Admin, which keeps the Open Cloud key and publishing working. Picture and thumbnail uploads need a group-owned key saved as the repo secret ROBLOX_GROUP_KEY (Derek creates it). Collaborators get the group "Developer" role. The group text filter blocks the words "Roblox" and "games". DevEx rate is $0.0038 per Robux. Pricing, ads and whale-item plans live in library/Monetization-Agent/ and follow the monetization-policy skill.
24. Collaboration: the friend uses their own Claude project and Sync-Agent, works on friend/ branches, and claims tasks on the public repo (CLAUDE.md rule 15). The friend's GitHub user has write access to the game repo and the library repo.
30. Restart check (set 2026-11-11): on every server restart the thread that runs it records the live player count (CCU) just before the countdown starts and again 30 to 60 seconds after the servers are back, and reports both numbers to the coordinator so we can see whether players leave. Live count: https://games.roblox.com/v1/games?universeIds=10773193456 (field playing). After every restart, run a 10-minute event (the `/event` command; see `docs/` and the event notes in `library/Growth-Agent/Research-Agent/event/`), and announce it in the restart warning banner beforehand so players stay (Derek, 2026-11-11).
```

---

# Project memory to load

(Same as `memory/project-memory.md`; the CURRENT STATE block after it overrides its state lines.)

```text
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
```

## CURRENT STATE (19:30 UTC 2026-11-11): this block overrides `memory/project-memory.md`
`memory/project-memory.md` is a word-for-word copy of the project memory as the coordinator last wrote it (it says 11 threads and state as of 14:45 UTC). Where it differs from this block, this block wins.
- **Restart 2 is DONE** (19:13 UTC; players 13 before, 8 just after, 9 at 3 minutes; a 10-minute "Welcome Back Party" event ran after). **`swiftPaws5` is ON.** AUTO_PUBLISH=true, AUTO_RESTART unset.
- New issues #3359 (arcade follow-ups), #3360 (rich customer money bags, needs a short design pass), #3361 (Lost and Found partial claim), #3362 (crate open "That didn't go through"). Details in `library/Gameplay-Engineer/HANDOFF.md`.
- **#3357 is held** (draft): adds ", then a 10-minute event!" to the restart warning; needs a reviewer in the new project.
- **Branch deletes are pending** and must be run from a Remote Control session on Derek's PC (`library/Sync-Agent/notes/branch-cleanup-2026-11-11.md`).
- The roster is now 7 threads plus the coordinator (section 3).
