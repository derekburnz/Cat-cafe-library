# HANDOFF: start here (2026-11-11, ~17:30 UTC)

Derek2 (the friend's project, display name "Meow") is deleting his threads and restarting in a **fresh project** run by his other account. This file is the entry point for that project's coordinator. Read it first, then `README.md` (setup steps), `memory/project-memory.md`, `memory/project-instructions.md` and `library/Setup/3-working-rules.md`. Each thread's own `library/<Thread>/HANDOFF.md` (where one exists) is the latest word for that lane and wins over older notes.

## CURRENT STATE (19:30 UTC 2026-11-11): this block overrides `memory/project-memory.md`
`memory/project-memory.md` is a word-for-word copy of the project memory as the coordinator last wrote it (it says 11 threads and state as of 14:45 UTC). Where it differs from this block, this block wins.
- **Restart 2 is DONE** (19:13 UTC; players 13 before, 8 just after, 9 at 3 minutes; a 10-minute "Welcome Back Party" event ran after). **`swiftPaws5` is ON.** AUTO_PUBLISH=true, AUTO_RESTART unset.
- New issues #3359 (arcade follow-ups), #3360 (rich customer money bags, needs a short design pass), #3361 (Lost and Found partial claim), #3362 (crate open "That didn't go through"). Details in `library/Gameplay-Engineer/HANDOFF.md`.
- **#3357 is held** (draft): adds ", then a 10-minute event!" to the restart warning; needs a reviewer in the new project.
- **Branch deletes are pending** and must be run from a Remote Control session on Derek's PC (`library/Sync-Agent/notes/branch-cleanup-2026-11-11.md`).
- The roster is now 7 threads plus the coordinator (section 3).

## 1. Standing rules and Derek's preferences
The word-for-word copies are in this repo: `memory/project-instructions.md` (NEVER STOP RULE, TOP RULE, rules 1-29) and `memory/project-memory.md` (Derek's preferences and current state). Highlights:
- **Never stop.** Threads never sit blocked and never wait for "continue". A needs-derek issue is parked with the coordinator and the thread takes the next open issue in any lane. Questions reach Derek only through the coordinator, one short plain line each (what is needed, options, recommendation), readable on a phone.
- **No new threads unless Derek explicitly says so.** Blanket OKs ("go ahead", "make assumptions") never cover creating threads.
- Issues first (GitHub issue, area label, `claim`, `needs-derek`). One feature per PR. Review-Agent reviews every PR; no thread signs off its own work. Close issues and PRs the moment the work merges.
- Post every important result in the project chat; Derek does not read threads.
- Never upload videos or store media without Derek; send him the finished file. Keep the tab open during a video upload (a refresh burns 1 of the 3 monthly uploads; see `memory/roblox-video-upload.md`).
- Overnight OKs (e.g. "use OWNER_KEY tonight") last only that night. Secrets never go in files, chat, memory or the (public) game repo.
- Stats asks: always give the 2-page recap compared with Research-Agent's baseline.
- GitHub throttle since the 11-11 suspension: batch API calls, no polling loops, space out pushes.
- Cats in pictures and ads are almost always a Legendary or Mythic.

## 2. Repos, publish and restart flow
- Game: `derekburnz/Cat-Cafe` (public, source of truth, `CLAUDE.md` holds studio rules). Library and memory: `derekburnz/Cat-cafe-library` (this repo, `main` only, add-only, never force-push). Branches from this project start with `friend/`.
- PRs: branch, PR with test plan, Review-Agent passes the exact head, mark ready, then GitHub auto-merge (MERGE). CI takes 15 to 20 minutes, and **main's CI queue was over an hour behind on 11-11** (a dispatched publish waited 32 minutes for a runner). Do not cancel other PRs' CI to speed it up.
- Publishing is `publish.yml` in Actions (place 119569792798199, universe 10773193456). **AUTO_PUBLISH=true** (every merge publishes to new servers). **AUTO_RESTART stays unset**: never restart servers except by the two approved restart runs below. Tools-Agent owned publish; with no Tools-Agent, Gameplay-Engineer does it. No other thread dispatches publish, restart or upload workflows.
- **Restart history and plan (Derek2: "one restart after arcade is fixed and working, one after all issues"):**
  - Restart 1 is DONE: arcade redo #3345 live 16:37, servers restarted 16:47.
  - **Restart 2 is DONE** (19:13 UTC; #3335 trait save v48 merged 18:51, run 43083226473). Players: 13 before, 8 at 45-53 s after, 9 at about 3 min. A 10-minute "Welcome Back Party" event ran 19:15-19:25. `swiftPaws5` was set true right after. Steps for the next approved restart, the publish-queue gotcha (a dispatched publish can be cancelled by a queued main CI run) and the new issues #3359 to #3362 are in `library/Gameplay-Engineer/HANDOFF.md`, which wins over this file.
- **Restart check (Derek, 2026-11-11):** on every restart record the live player count (CCU) just before the countdown and again 30 to 60 seconds after the servers are back, and report both to the coordinator to see whether players leave. Count: `https://games.roblox.com/v1/games?universeIds=10773193456` (field `playing`). Gameplay-Engineer's `HANDOFF.md` has the command. After every restart, run a 10-minute event (the `/event` command; see `docs/` and the event notes in `library/Growth-Agent/Research-Agent/event/`), and announce it in the restart warning banner beforehand so players stay (Derek, 2026-11-11).
- Roblox Ads Support ticket open about All-ages targeting on an age-restricted game; Derek is replying by email with screenshots.

## 3. Threads and merge flow
**New roster (decided 2026-11-11, reasons in `library/Setup/2-threads-and-models.md`): Gameplay-Engineer (absorbs UI-Engineer and Tools-Agent), Design-Agent (absorbs Tutorial-Agent), Review-QA-Agent (Review-Agent, QA-Planner, Laptop-Tester), Motion-FX-Agent (VFX-Agent, Animation-Engineer, Sound-Agent), Model-Agent, Growth-Agent (Research-Agent, Monetization-Agent), Sync-Agent (absorbs Planning-Manager).** The old folders now sit inside the new role folders, so `library/VFX-Agent/` is `library/Motion-FX-Agent/VFX-Agent/` and so on; the per-thread handoffs below keep their old names. The routing table is in `library/Setup/2-threads-and-models.md`. Start only the threads Derek OKs (day one: Gameplay-Engineer, Design-Agent, Review-QA-Agent).

The old project ran eleven threads (Gameplay-Engineer, VFX-Agent, Animation-Engineer, Sound-Agent, Design-Agent, Review-Agent, QA-Planner, Laptop-Tester, Research-Agent, Monetization-Agent, Sync-Agent); UI and Model threads were not live at the end: UI issues went to Gameplay-Engineer (tablet UI #3307 went to VFX-Agent).

Merge flow: owner thread builds on `friend/<topic>`, Review-QA-Agent passes the head, `git ls-remote` to check the head, draft false, enable auto-merge (MERGE). Disable auto-merge before pushing to an armed PR. If the UI gate shows a stale finding (for example "desktop TipJar tap 134x34"), re-runs reuse old shards: merge main into the branch, push, get a re-pass, re-arm (#3309 and #3312 need exactly this).

## 4. Open PRs (state at ~17:15 UTC; verify on GitHub)
- Armed, waiting on CI: #3341 Day Cart stuck buying, #3353 Park willow clip, #3323 owners off leaderboards, #3306 decisions batch, #3332 Swift Paws 5 + swiftPaws5 switch, #3302 owner /shout (live /shout only works once published), #3352 arcade leaderboard (stacked on #3327), #3327, #3316 #3322 #3325 #3331 #3337 (VFX), #3264 trait station spec, #3318 Circle Streak free daily game, #3336 rank chat titles.
- #3335 trait save v48 merged and live since restart 2; #3357 (restart warning text, draft) waits for review. Most PRs listed above have merged since: check GitHub, not this list.
- Earlier-armed from the memory index (check if merged): #3253 economy v8 build, #3294 cannon, #3304; in review #3305 intro camp, #3310 funnel 3/4 min.
- Merged on 11-11: #3345 arcade redo, #3346, #3339, #3343, #3313, #3351, #3354, #3355, #3262, #3300, #3334, #3279, #3291, #3282 and the list in `memory/project-memory.md`.

## 5. Open issues and next steps
- **#3347** station ring icons: Museum, Picnic, Yard Sale, Pond, Lost & Found, Index Boards, Arcade are still emoji. Derek OK'd drawing and uploading these 7 icons (17:13). Owner: VFX-Agent (plumbing in `WorldBuilder` `ICON_EXTRA`/`ICON_BOARD`/`ICON_ARCADE`; set `image = "rbxassetid://..."`). Uploads go through `merge-and-publish`'s image upload.
- **Arcade cabinet header picture** (#3338 follow-up): OK'd to upload a drawn cabinet picture; header still shows the 🕹️ glyph in `Screens/Arcade.luau`.
- **#3330** running-cat icon for Swift Paws: drawn and uploaded with Derek's OK; wording done in #3332.
- **Met the Owner badge** (#3324): Derek creates it in Creator Hub (Experience, Badges, Create, "Met the Owner" with an icon), then its id goes into `Config.Badges.metOwner` (0 now, so nothing is awarded). Derek has to give the id.
- **#3349 clipping**: willow fixed in #3353; the "ruins sign" part needs a screenshot or spot from Derek. Minor Alley crate 0.33 studs into the MusicShop.
- **Traits / Mystic Pool (#3196, #3314)**: spec approved (odds 55/28/12/4/1, Legendary 2-effect, Mythic 3-effect, 5 free rolls `traitFreeRollsUsed`, 10 golden fish or 1 Trait Token per roll). To do: trait UI and effects, trait in the trade window, wiring MysticPool, Sage Sorrel wizard cat and pool models (Animation-Engineer was woken 11-11 14:42 to build them) and the pool animation. The `traits` flag stays off until those are in and the Pace gate (Tier 2 at least 5 min, Tier 5 at least 1 h with every pass plus traits) passes.
- **Mouse Dash arcade game: PAUSED** by Derek (14:51). Only Circle Streak's free daily game was built. #3296 stays open. **#3298 Lucky Charm** perk specced, not built. **#3162 tutorial cutscene**: Research posts a tutorial read on Nov 12 about 10:45 UTC; if steps hold, unblock step 1 (IntroAutoPlay false). Review halved pity timers on 2026-11-16.
- Garden Nursery tab icons (first tab sits under Roblox's menu on small phones); smallphone `CannonOpensSpa` topbar gate finding is on main already. `friend/vfx-doc-sync` branch has no PR yet. Leave #3033 alone. Second-cat funnel leak: #3022.

- **Branch cleanup (to run from a Remote Control session on Derek's PC; cloud sessions are blocked):** delete the 4 extra library branches and the 1180 merged game branches. Lists and commands: `library/Sync-Agent/notes/branch-cleanup-2026-11-11.md`. Re-run the merged list first; keep open-PR branches.

## 6. Open Derek decisions (one line each, with the recommendation)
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

## 7. Stats baseline (Research-Agent's, Nov 10 funnels)
First catch 80%, 5 minutes 47%, Tier 2 32%. Second cat is the main leak (#3022). Votes 11 up / 3 down. Ads: Plays 1.8% CTR, Engagement 2.0%; best Secret Cat and Carry 2 Cats. 11-10 night peak 39 CCU; the error spike was the AnalyticsService event limit (396), fixed by #3283 (ships with the next publish). The new love/ok/no card is not live until the next publish. Daily report 10:45 UTC. Research's files: `library/Growth-Agent/Research-Agent/` (dashboard/, research/).

## 8. Where the other notes are
- Handoffs written 11-11 (old thread names; add the new parent folder, see section 3): Gameplay-Engineer, Design-Agent, VFX-Agent, Animation-Engineer, Research-Agent, Laptop-Tester (`HANDOFF.md`); QA-Planner (`handovers/HANDOFF.md`); Monetization-Agent (`handovers/HANDOFF-2026-11-11.md`); Sound-Agent (`handovers/HANDOFF.md`).
- Per-thread handoff files as written on 11-11: Gameplay-Engineer, Design-Agent, VFX-Agent, Animation-Engineer, Research-Agent, Laptop-Tester (`HANDOFF.md`); QA-Planner (`handovers/HANDOFF.md`); Monetization-Agent (`handovers/HANDOFF-2026-11-11.md`); Sound-Agent (`handovers/HANDOFF.md`). Review-Agent's state is inside `Review Agent.md`; Sync-Agent's is inside `Sync Agent.md`.
- Home video (Derek uploaded v2, in Roblox review): `library/Animation-Engineer/video/CatCafe_HomeVideo_WithMusic_v2_27s.mp4`.
- `library/<Thread>/<Thread Name>.md`: each thread's long-lived context file.
- `library/Sync-Agent/handovers/`: library tidy notes, the 11-11 12:25 pause note.
- `library/Coordinator/`: coordinator notes and old-project uploads.
- Derek's own to-dos: Golden Pond pass text, morning tests list (`library/QA-Planner/`), uploads (video upload slots are used until Dec 9).

## 9. Library rules for the new project
Library is add-only on `main`; never force-push; never run an old `library_sync.sh` (deleted 2026-11-11; it force-pushed snapshots). The app's shared folder `/mnt/project-files` mirrors `library/<Thread>/`; the app adds about 5.8 KB of metadata to PNG/MP4 files, so ignore diffs of 5700 to 5900 bytes. Never let a .md shrink on sync (a shared copy can be a short stub). Rule 29: whenever memory or project instructions change, replace `memory/project-memory.md` and `memory/project-instructions.md` word for word.
