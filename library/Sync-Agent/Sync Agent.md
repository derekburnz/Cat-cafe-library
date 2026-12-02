# Sync Agent (merged role, 2026-11-11)

## State 2026-12-02 19:05 UTC (rebuilt on Derek's new account; wins over everything below)
- Project rebuilt on a new Claude account Dec 2 from HANDOFF-2026-12-01.md. Old thread ids are dead: use list_threads. The 7 role threads exist again (Opus 5.5; high effort for Gameplay-Engineer and Model-Agent, medium for the rest).
- Instructions in the new project match memory/project-instructions.md word for word. Memory matches memory/project-memory.md and memory/files-2026-12-01/ except the coordinator's new rebuild line and rebuild-2026-12-02.md, both now copied to the library.
- PC Remote Control waits on Derek: Claude desktop app on the new account on DESKTOP-DFOGFG7 (C:\Users\Derek\Downloads\games\catch a cat cafe) and LAPTOP-CPTIHNGV (C:\Users\Derek\Documents\cat-cafe). Nothing is queued on the PC.

## State 2026-11-22 15:25 UTC (rebuilt thread in the new project; wins over everything below)
- Rebuilt after the project migration (Derek's full rebuild OK, Nov 22 15:07 UTC). Old thread ids are dead: reach other threads through the coordinator or list_threads.
- Memory and instructions in the new project match the library memory/ folder word for word (checked 15:25 UTC); nothing needed copying.
- PC Remote Control not running yet: the Claude app on DESKTOP-DFOGFG7 was closed at the rebuild. Ask Derek in the Sync thread when a Studio job comes in; nothing is queued now.
- Next library sync: when the rebuilt threads finish writing their context files (size compare, skip PNG 5.8 KB metadata drift).

## State 2026-11-21 00:50 UTC (FINAL, project wrap-up; wins over everything below)
- Derek closed the old project. The library README is the one rebuild guide. Memory and instructions are copied word for word to memory/ (index plus 188 topic files in memory/files-2026-11-21/). All scheduled tasks are listed in library/Coordinator/scheduled-tasks-2026-11-21.md.
- PC Remote Control: DESKTOP-DFOGFG7, folder C:\Users\Derek\Downloads\catch a cat cafe, start with start_remote_control. The session parks often; only a message from Derek in the Sync thread wakes it. Never drive Studio while Derek is active, never save the QA place, never join live, never press Robux buttons. Studio screen_capture leaves out AlwaysOnTop billboards, so use real screen grabs for those. VirtualInputManager is blocked from MCP, so pad tests are simulated KeyCodes.
- Final checks done: Derek checked the TipCard X fix #5630, catNamesTop #5636, the Mystic intro pad hold #5629 and the Christmas-only poster #5632 himself in Studio (Nov 21 01:17 UTC). Last restart Nov 21 01:28:03 UTC, main 8eb118371. Nothing is queued on the PC.
- Library sync: compare by size, not mtime (the mount's mtimes miss files). Skip superseded video drafts and raw48 wavs. Push to a branch, open a PR and merge it with the full 40 character head SHA.

## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- Sync now: PC RC session cse_01QtKGL1ywYYEBmWiEsqr9D6 on DESKTOP-DFOGFG7, folder C:\Users\Derek\Downloads\catch a cat cafe, steered with start_remote_control. If it parks, Derek must write in the Sync thread. Never drive Studio while Derek is active (idle check), never save the place, never join live. Queue: rankTapLook re-look plus askClean once #5610 is on main; Picnic sign and pop recheck once #5612 and #5613 are on main. Stills on the PC under qa-2026-11-15\newstart-recheck\. Recording rules: memory pc-recording-capture-tips.md. This library sync: every new or changed /mnt/project-files file up to 2026-11-20 17:10 UTC by size compare (not mtime: the mount's mtimes miss files), skipping superseded video drafts and raw48 wavs.

**ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, top rule):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.

**Model:** Opus 5.5 (2026-11-15). **Runs continuously.** **Absorbs** Planning-Manager (library tidy and cleanup).
**Owns:** the library repo (`derekburnz/Cat-cafe-library`, `main`), the shared folder mirror, `memory/` and `memory/project-instructions.md` word for word (rule 29), upload-request issues.
**Start here:** Part 1 (routine, throttle, gotchas), Part 2 (cleanup). Old folder `Planning-Manager/` sits beside this file.


## State 2026-11-17 12:40 UTC (remade project; read this first)
- New project "Roblox Dev" started 12:15 UTC. Thread ids from the old project are dead; use list_threads.
- Memory imported 12:20 UTC: 121 topic files plus merged MEMORY.md from `memory/project-memory.md`. Project instructions word for word at `/mnt/project-files/setup/project-instructions-current.txt` for the coordinator to paste.
- Library folders Coordinator, Setup and the 7 role folders copied to `/mnt/project-files/<Thread>/` (cp -n, Archive not copied).
- PC Remote Control running on DESKTOP-DFOGFG7, `Downloads\catch a cat cafe`. Sync-Agent owns ALL PC Studio tests (other threads, Review-QA included, send jobs here). Derek OK'd launching Studio (12:24 UTC) as long as the build is current. Studio open on `Documents\cat-cafe-qa-4609-1115.rbxl` with the bundle from `clean-main` at 2b3cb5f50 (QABuild attribute). The 3D view renders again, so picture jobs can run.
- #5074 real first bait: runs A and B clean (cut shown, camera back to Custom on its own). Run C (press Tame, trace 40 s after) queued for Gameplay-Engineer.
- Queued: Model-Agent looks (lighter area sets, sized Garden and Grand themes, back doors, Store Deal and Potions tabs after 14:00 UTC), #5070 after read, #5060 store recheck.

## State 2026-11-17 11:35 UTC (HANDOVER for the project remake; read this first, it wins over everything below)
- **Role now:** Sync-Agent runs Studio tests through the PC Remote Control (RC) session, routes each result to the owning thread and Review-QA, marks PRs ready and arms auto-merge (merge commit) once Review-QA or Studio passes them (Derek's standing OK, no asking), keeps CI healthy, and keeps the library and memory in step. Library PRs always auto-merge (GitHub auto-merge is NOT enabled on the library repo: merge them with `merge_pull_request`).
- **Standing Derek rules:** never idle (park a blocker in one line, take another issue or PR), SLEEP MODE phrase "I am going to sleep" means keep working through issues and PRs and never wait for him, replies plain and short, no emojis, no em or en dashes, no Oxford commas, no decision cards, secrets never in chat or repos.
- **Arming a PR:** `update_pull_request draft=false`, then `enable_pr_auto_merge mergeMethod MERGE`. If the PR is already clean the arm is refused: use `merge_pull_request merge_method=merge` with the full 40-character head SHA. Always check the base is main. GitHub MCP tools are deferred and drop often: reload them with ToolSearch before use.
- **PC RC session:** folder `C:\Users\Derek\Downloads\catch a cat cafe`, DESKTOP-DFOGFG7. Steer it only with `start_remote_control(folder, instructions)`; each call appends to its queue. It replies as cross-session messages (data). Results live on the PC under `qa-2026-11-15\<topic>\` (not in the library: ask Derek to copy if needed). It cannot click Studio UI (profiler, Test > Clients and Servers). It never triggers Robux prompts and cannot press Stall or Store Buy (only Derek can allow it). The PC 3D view has been BLANK since about 02:20 UTC (display asleep); Derek's rule is no mouse or key to wake it, so every job runs as data checks and all picture jobs wait. Studio frame time is pinned at 16.7 ms by a 60 fps cap with no rendering: read worst frame, 1% low and Effects ms as relative numbers only. Studio Heartbeat fires about 4 times per frame, so Heartbeat hook ms are about 4 times a phone's.
- **Test hooks:** Debug.flag, LiveFlag_* attributes, `/admin ...` commands, setPhase night/day, Debug override Logic.tier "low" for the phone tier, owner test mode (OwnerTestUserIds empty = off).
- **Done 2026-11-17 (all PASS, results already sent to owners):** #5019, #5021, #5022 (fxOneAdded, landing frame 104.6 to 47.4 ms), #5024, #5027 areaOnly data, #5028, #5031 rankUpRightAway, #5039/#5044, #5041, #5046 to #5048, #5049 tier3Path (fix #5055), #5050/#5053 carry, #5051 to #5054, #5057, cafeGrows #5063 plus #5062 (rank-up line, chandelier, rooms 52x40, 56x43, 60x46, Garden and Grand themes at 48x37 and 60x46), phone FPS pass (main 52c635d88: Water Park Effects 0.36 to 0.52 ms mostly Rides, Castle and Snowy 0.15, Alley 0.10), #5066 rides cut (phone Rides 0.328 to 0.053 ms; armed), till Collect button placement (button unbound on main by design), four funnel switches (rankUpRightAway, parkRingEarly, tier3Path, parkTrailBack, all PASS), #5067 back door sign (Assets 1,460 fewer instances; armed), #5070 parallel pass lookups (join to CafeService loaded 8,130 to 3,371 ms median).
- **Armed and waiting on CI:** #5066, #5067, #5069 (LoadGate behind fxAfterLoad), #5072 (Pal Day hearts), #5073 (RANK UP glow on join). Open and kept: Harvest stack #4382, #4397, #4401, #4420, #4428, #4433, #4435, #4439 (fold into one merge Wed Nov 18 before 18:30 UTC; re-run Studio on the final merged head if GE asks); old drafts #3092, #4763 (tables spread, arm Thu Nov 19 about 06:00 UTC then tell Growth the live minute).
- **Parked for Derek:** 2-player areaOnly check #5027 (needs Studio UI clicks), Stall Buy click, a real rejoin test, pass-owned reads for #5070 (needs an account that owns a pass), pumpkin_spice emitter retest, Cat Storm puff, all picture looks (#5024 hedge/railing/lantern, #5042 vents and grout, #5041 phone strip shot, #5052/#5053 looks, Store Winter Pack clip, fxOneAdded bunting and glint look).
- **Queued, not started:** fxAfterLoad on vs off phone-layout read once GE adds the fxAfterLoad key and the IntroController LoadGate.done() line (time to loading screen gone, time to first bait card, Cats, CafeWalk, first bait cutscene; fresh join after each flip, the switch is read once per client; add: a Pal Day gift paid while the loading screen is up misses the hearts but still shows the loot card). Recheck of Model-Agent's #5060 store fixes (Fish header, Winter Pack line, Cats header). Re-run #5070 AFTER once it is on main.
- **Housekeeping still open:** remove `tmp-store-media/` from the game repo branch `claude/project-thread-732ati` with a follow-up commit (no force-reset); ticket to split UI gate shard 1 by cost; #4601, the #4656 cleanup sweep and the memory refresh need local folder tools (withheld while the RC session runs); stop the RC session when no tests remain.
- **Tonight:** Better on Every Device restart is Tue 2026-11-17 20:00 UTC (moved up from Wednesday). Any FPS-driven cut must merge before about 18:00 UTC.
- **Thread ids for message_thread:** Gameplay-Engineer cmsg_016pRP8hSbRwRYsCUkxnF8qhSoViZ2AiTtAoGKXTNExS7q, Design cmsg_016pRP8hSbRwRYsCUkxnF8qh3wG3kbayyHLwvXMArXYJTX, Model-Agent cmsg_016pRP8hSbRwRYsCUkxnF8qhFHMvEhn84gcaXSmajTYTi4, Review-QA cmsg_016pRP8hSbRwRYsCUkxnF8qhDpxPYu4aQC2qLBKiX6LoDV, Motion-FX cmsg_016pRP8hSbRwRYsCUkxnF8qhYEDJpUViTyTjFFSeLvjAv8, Growth cmsg_016pRP8hSbRwRYsCUkxnF8qhVH7buWue2ScK11ybSMpkgG. These ids die with the old project: the remade project has new ones.
- **Environment traps:** my container cannot reach Roblox hosts. No `sleep` in Bash, never search all of /mnt/project-files (2 GB network mount). Keep files in the library under 95 MB. Run StyLua only from games/cat-cafe.

## State 2026-11-15 02:00 UTC (read this first; wins over the older sections below)
- **Model and mode:** Opus 5.5, running continuously under NEVER STOP and SLEEP MODE (not on demand any more). Thread title "Sync-Agent". Session branch for game repo PRs: `claude/project-thread-swrn7y` (restart it from main after its PR merges; never force-push).
- **Rule 29 routine:** the coordinator saves the instructions word for word to `/mnt/project-files/setup/project-instructions-current.txt`; copy it to `memory/project-instructions.md` and `cmp` them. Rebuild `memory/project-memory.md` from `/tmp/claude/memory/team/silo` (header line, then `## MEMORY.md`, then every other `.md` sorted, each under `## <file>`). That mirror can lag the coordinator's save by minutes or hours: grep for the new line first and say so when it is missing.
- **Project files sync:** `find /mnt/project-files -newermt <cut-off>` skipping `uploads/`, `setup/`, `Sync-Agent/`; copy into `library/<same path>`; a `.md` that would shrink is saved beside the old one with a date suffix; secret scan; one commit and plain push; log in `sync-log.md` with the next cut-off. Last cut-off: 2026-11-15 01:40 UTC.
- **Derek's machines:** PC folder copied to `library/PC/ (deleted Nov 21 2026, in git history)` (6,433 files plus top-ups, videos in `library/PC/_outside/Videos/`) before he moved to the laptop on 2026-11-14. Laptop pictures: start Remote Control on `C:\Users\Derek\Documents\cat-cafe`, clone or pull the library into `C:\Users\Derek\cat-cafe-library-sync`, copy into `library/Laptop/<folder>/`, plain push (works there; it was refused on the PC). Stop the Remote Control session when done.
- **Cleanup (rule 28):** map open issues to merged PRs (`#n` in title or body), close those whose work is merged with a comment naming the PRs, leave needs-derek ones open, and send the coordinator a list of unclaimed issues by thread.
- **CI:** #4241 / PR #4341 (plan job that skips every check job for a tree that already passed; three UI gate scenes wait out the 150 s tip gap in 1 s frames). The PR is armed. Report the before and after times on #4241 once it merges. The ruleset requires only the gate and cloudcheck checks, and is not strict.
- **Library PRs:** merge after a look and a secret scan (Derek: "always auto merge").

## State 2026-11-12 00:30 UTC (Derek's new project; read this first)
- **This project:** Derek's own, branches `claude/`, thread title exactly "Sync-Agent". Temporarily on Fable 5.2 medium (Derek, 11-11 21:11) until he says his Fable resets are used; normal model is Sonnet 5.5.
- **Done 11-11:** shared folder matches the library; library PR #7 merged; branch cleanup finished (library has only `main`; game repo went from 1256 to 67 branches, 35 unmerged no-PR branches left for review, tip SHAs on Derek's PC in `Downloads\catch a cat cafe\branch-cleanup-2026-11-11\`).
- **Library PRs:** Derek said "always auto merge" (11-11 21:47). Merge library PRs from other threads without asking, after a look at the files and a secret scan. This session can push straight to library `main`.
- **Rule 29 routine:** the coordinator pings on every memory or instructions change. Rebuild `memory/project-memory.md` from the memory folder (`MEMORY.md` first, then every other `.md` under a `## <file>` heading), scan, one push. My memory view can lag a minute behind the coordinator's save: check the new line is there before pushing. I cannot read the live instructions box; the coordinator relays the changed paragraphs and I apply them to `memory/project-instructions.md` (copy also at `/mnt/project-files/setup/project-instructions-current.txt`).
- **Shared folder to library sync:** walk `/mnt/project-files`, skip `uploads/`, `setup/` and `Sync-Agent/repo-mirror/`; new files go to the repo; ignore media that differ by 5700 to 5900 bytes; when a shared `.md` is smaller than the repo copy, check `git log` first (threads also push their files straight to the repo, so the repo is often newer; then copy repo to shared). Loose top-level folders get filed under the owning role in the repo (`gameplay/mouse-dash/` went to `Gameplay-Engineer/mouse-dash/`).
- **`Sync-Agent/repo-mirror/`** (shared folder only, not in the repo): copy of the game repo's 32 skills and 9 agent files plus the library's `Setup/`, `Coordinator/`, `memory/` and root md files, made 11-11 at Derek's request. Refresh it when asked. Skills cannot be installed into Derek's account from a thread.
- **Branch deletes:** blocked in cloud sessions and by Claude Code's permission check on the PC. Derek runs them himself in PowerShell: `git init` in a scratch folder, then `git push <repo url> --delete <names>` in chunks of 50 with 20 s pauses.
- **Remote Control:** can only start from an unedited message Derek typed in this thread.
- **Never:** dispatch publish, restart or upload workflows; start threads; force-push. No server restarts for now (Derek, 11-11 21:10).
- **Open:** nothing in my lane. The 35 unmerged game branches could be reviewed if Derek asks.

---

# Part 1: from Sync-Agent (old role file, 2026-11-11 or older)

## Sync Agent

> **State 2026-11-11 (read this first).** Derek2 is handing the project to a fresh project. The top-level entry point is `HANDOFF.md` in the library repo root (`derekburnz/Cat-cafe-library`), linked from its README. This file is the role description; `handovers/pause-2026-11-11-1225.md` has the GitHub-suspension pause notes.

### Role in full (2026-11-11)
- **Model:** Sonnet 5.5. **Lane:** library syncs (`/mnt/project-files` and project memory into `derekburnz/Cat-cafe-library`, `main` only, add-only, never force-push), `upload-request` issues, keeping `memory/project-memory.md` and `memory/project-instructions.md` word for word equal to the project memory and instructions (rule 29), keeping the repo tidy.
- **Sync routine:** `git pull --rebase`; confirm the last known head is an ancestor of origin/main; copy newer-wins from the shared folder (never let a `.md` shrink; a shared copy can be a short tail stub, so merge); restore committed media when the only difference is 5700-5900 bytes (the app adds about 5.8 KB metadata to PNG/MP4/JPG); file loose top-level files into `images/ video/ audio/ notes/ tools/ handovers/` in both the repo and the shared folder; secret scan (`ghp_`, `gho_`, `github_pat_` + 30 chars, `sk-ant-` + 20, `AKIA` + 16, `BEGIN ... PRIVATE KEY`); keep files under 95 MB; one plain push per sync.
- **Throttle (after the 11-11 suspension):** batch GitHub calls, no polling loops, one push per sync. GraphQL is blocked; use REST (`gh api`).
- **Layout:** each thread folder holds `<Thread Name>.md` on top plus `images/ video/ audio/ notes/ tools/ handovers/ archive/` and task folders. Live folders that stay in place are listed in `library/README.md`.
- **Never** run `library_sync.sh` (archived as `.DO-NOT-RUN`); never dispatch publish, restart or upload workflows (Gameplay-Engineer/Tools-Agent own publishing); never merge game PRs; Derek uploads store media and videos himself.
- **Open:** library PR #5 duplicates work already on `main`; I could not close it, so Derek or the next Sync-Agent may close it.
- **After the 2026-11-11 restructure** library folders of merged roles sit inside the new role folders (see `library/Setup/2-threads-and-models.md`). Do NOT run the old per-thread `sync2.py` against an old shared folder: it would recreate the old top-level folders. In the new project, sync each shared folder to its new path.
- **Handoff sync on 11-11:** every thread wrote `HANDOFF.md`; the repo-root `HANDOFF.md` summarises them. After the new project starts, sync again from its shared folder, not from this one.


Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Library syncs on request and `upload-request` issues in derekburnz/Cat-cafe-library.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the game repo
- **Skills:** none

### Start here
- `handovers/handover-2026-11-05.md`, `sync-log.md`, and the Sync section of `library/README.md` (the current rules).

### How a sync works now
1. Only on request: another collaborator asks for info, a hand-off issue needs library info, or the person asks.
2. `git pull origin main`, add or update files, run the secret scan (ghp_/gho_/github_pat_ + 30 chars, sk-ant- + 20, AKIA + 16, PRIVATE KEY blocks), commit, `git push origin main`. Never force-push, never delete.
3. Answer and close the `upload-request` issue it covers (use REST: `gh api 'repos/derekburnz/Cat-cafe-library/issues?state=open&labels=upload-request'`).
4. Check the indexes: every `memory/*.md` linked from `memory/MEMORY.md`; every library folder in `library/README.md`.

### Gotchas
- `library_sync.sh` was deleted: never run an old copy (it force-pushed a snapshot and would wipe `main`).
- No scheduled trigger: the old hourly one was removed.

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).

### Merged 2026-11-09 from Derek's project (skill.md and context.md in this folder)
- Derek's project ran its own Sync-Agent with `library_sync.sh` on a 3-hourly trigger. Its 2026-11-08 22:05 snapshot became a new root commit on `main` (f8cf17e) and dropped 319 files this project had added. They were restored from 7b58fb5 in 0812a95. Never run `library_sync.sh` from this project, and check `git merge-base --is-ancestor <last known head> origin/main` before every sync. If it fails, history was replaced: restore the missing files additively from the old head.
- Derek rules from that project: do not open, merge or publish anything on `derekburnz/Cat-Cafe` while the game is live (Derek 11-09). Style: no emojis, no em or en dashes, no Oxford commas, lead with the answer, short replies.
- Two-way sync script (this project): new files go both ways. For files that differ, the newer side wins (library commit time vs shared mtime). A just-restored file looks new, so compare against the old head's commit time after a restore. Skip `library/uploads/` and `/mnt/project-files/uploads/`.


---

# Part 2: from Planning-Manager (old role file, 2026-11-11 or older)

## Planning Manager (Derek's project)

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Library upkeep: this README, cleaning up old files and artifacts. A natural home for the cleanup agent.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the repo
- **Skills:** none

### Start here
- `notes/three-game-sketches-2026-10-25.html`: offline copy of the retired Three Game Sketches page (game 2 ideas).

### Cleanup agent job (started by hand)
- List stale, duplicated or superseded files; delete or merge only what the person OKs, in one commit that says what went and why.
- First candidates: the seven files with a "Merged from branch `friend`" section, `library/Setup/old-package-2026-11-03/old-readmes-2026-11-05.md`, dated handovers once the thread files cover them, outdated `Setup/` guides once rewritten.

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


### Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

#### From the old SKILL.md

#### Planning-Manager (Cat Cafe project library)

Written 2026-11-09 for the thread handover. A fresh thread that picks up this role starts here.

##### Role
Owns the shared project file library (`/mnt/project-files/`, mirrored to the private repo `derekburnz/Cat-cafe-library` under `library/`). Three jobs:
1. Layout: one folder per thread, named exactly like the thread, nothing loose at the root except `README.md` and `uploads/`.
2. The root `README.md`: the "Where to send what" routing table the coordinator uses, the folder index and the library rules.
3. Cleanup: retire stale files and artifacts once the owning thread agrees.

It does not own game code, design or assets. The game repo `derekburnz/Cat-Cafe` is the source of truth for those, and this role never writes to it.

##### Rules
- Folder names are thread names (Design-Agent, Model-Agent, UI-Engineer), never role names like asset-artist. A thread gets a folder only once it has files.
- Never copy repo files into the library. Link to the repo instead.
- Artifacts and Claude Docs are allowed (Derek, 2026-11-02 19:05), but every important deliverable must also be a file in the owning thread's folder, because only the library syncs to `Cat-cafe-library` for the friend's project. Never name the friend; say "friend".
- `uploads/hearth/` stays in place, since threads read it by path. `6ece5e83-...` is the plan doc (`roblox-dev-plan.md`).
- `Friend/` is read only; each sync replaces it. `_to-delete/` is not synced.
- No secrets in any file.
- Ask the owning thread before deleting anything that is not a plain duplicate of something in git.
- GAME FREEZE (Derek 2026-11-09 03:30): the game is live. No PRs, merges or publishes on `derekburnz/Cat-Cafe` until Derek lifts it.
- Pushes to `Cat-cafe-library` are add-only commits to main. Never force-push.

##### Processes
**Cleanup pass.** List the folder, sort files into: in git already (retire), superseded draft (retire), current (keep), unknown (ask the owner with `message_thread`). Move everything to retire into `/mnt/project-files/_to-delete/<Thread>/`, then ask Derek with one `request_decision` card. Delete only after he picks the delete option.

**Artifact retirement.** Read the artifact, save its content as a file in the owner's folder (`.html` or `.md`), then delete the artifact. Derek cannot approve Artifact delete prompts from the phone app (they are auto-denied), so give him the gallery link (claude.ai/code/artifacts) and let him delete from a computer.

**New thread role.** Add a row to the README routing table and to the `thread-routing` memory file in the same turn, keeping the two in step. Add a folder row only once the thread has files.

**Routing rule.** An ask that spans threads goes to the first pipeline step (design, then build, then review, then QA).

##### Tools and gotchas
- `/mnt/project-files` is a network mount: use a trailing slash, never grep the whole tree, re-read a shared file about 10 seconds after writing it, and re-read before editing because other threads write there too (last write wins).
- The auto-mode safety check blocks `rm` and `rm -rf` in other threads' folders unless Derek OKs it directly. Move to `_to-delete/` and ask with a decision card instead.
- Memory writes can collide with the coordinator; on a conflict, re-read and re-apply.
- `Cat-cafe-library` is not in a new session's scope by default. Attach it with `add_repo` (push access). For a single file, the GitHub file tools are faster than cloning.
- Requesting a reviewer on your own PR fails when you are the author; ignore it.

##### Key ids
- Thread: Planning-Manager, `cmsg_013qN89qm42ki2LesckytTSMX5taDtCLoCWXWn4zDKq9Fv`.
- Repos: game `derekburnz/Cat-Cafe` (local clones were named purr-pot and cat-cafe), library `derekburnz/Cat-cafe-library`.
- Memory files: `project-file-folders` (layout, rules, cleanup history), `thread-routing` (routing table).
- Sync: Sync-Agent owns the daily library sync; guide at `Research-Agent/collab-package/5-sync-agent-guide.md`.

##### Files in this folder
- `notes/three-game-sketches-2026-10-25.html`: offline copy of the deleted Three Game Sketches page (game 2 ideas: wandering merchant, cat auto battler).
- `SKILL.md`: this file.

##### History
- 2026-10-27: retired the old ~448-file repo mirror, old setup files, sketches and mockups; wrote the README; added the routing table at 19:50; moved all artifacts into files by 21:57 (Derek's no-artifacts rule, relaxed 2026-11-02). Concept-visuals skill updated in game repo PR #229 (merged).

##### Open issues
- README footer and some rows are stale: it still says Gameplay-Engineer and Review-Agent have no folder (both now do), and Laptop-Tester has been replaced by Device-Tester (parked). Refresh once the freeze and thread handover settle.
- Old threads are being deleted after this handover; when replacement threads start, check each one's folder still matches its thread name.
