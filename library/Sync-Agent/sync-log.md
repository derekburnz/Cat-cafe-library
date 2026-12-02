# Sync log

Command: bash /mnt/project-files/Research-Agent/collab-package/tools/library_sync.sh derekburnz/Cat-cafe-library main friend:Friend
Check trigger: trig_01F49FbVQELiM7nttGWtVQk8 (every 3 hours, prompt "Sync check")

| Time (UTC) | What | Result |
|---|---|---|
| 2026-11-02 15:38 | Daily sync (first by Sync-Agent) | Pushed main, 699 files, 352M, 2 min 24 s. Branch friend not in repo yet. |
| 2026-11-02 19:05 | Re-sync after adding the 95% usage rule to README, guides | Pushed main, 721 files, 357M, 2 min 14 s. |
| 2026-11-02 19:08 | Adopted warned-week rule: sync every 3 h check while get_session shows seven_day allowed_warning, until 11-08 22:00 UTC | Flag read allowed_warning at 19:05. |
| 2026-11-02 19:12 | Sync after artifact rule added to repo README (script), guides updated by Research-Agent | Pushed main, 724 files, 358M, 28 s. |
| 2026-11-02 19:20 | Added usage.json thresholds (80 sync every check, 95 usage sync) to memory; folder access needs Derek's reply | list_devices refused without a person's message. |
| 2026-11-02 19:20 | Device folder access granted; usage.json read: 75% at 19:19 UTC, fresh | No extra sync needed (below 80, last sync 19:12). |
| 2026-11-02 21:42 | Scheduled check: usage 83% (21:19 UTC), no upload requests, synced per 80% rule | Pushed main, 749 files, 364M, 2 min 7 s. |
| 2026-11-02 23:08 | Sync with renamed command (friend:Friend), rebuilt collaborator package and README | Pushed main, 759 files, 366M, 2 min 14 s. Branch friend not in repo yet. |
| 2026-11-03 00:42 | Scheduled check: usage 88% (00:19 UTC), no upload requests, synced per 80% rule | Pushed main, 813 files, 384M, 2 min 18 s. |
| 2026-11-03 01:17 | Usage sync now (coordinator relay, Derek 01:14). First try failed: I/O error reading Tools-Agent/going-public-plan.md while it was being rewritten; retry succeeded | Pushed main, 855 files, 399M, 27 s. Memory included. |
| 2026-11-03 02:31 | Usage sync now (Derek 02:27, usage 97%) | Pushed main, 938 files, 414M, 2 min 21 s. Next: 03:38 check picks up what threads finish. |
| 2026-11-03 02:31 | Second usage sync to catch handover notes (Tools, Gameplay, Sound, Model, VFX, UI) | Pushed main, 948 files, 414M, 28 s. Animation-Engineer still finishing; 03:38 check catches it. |
| 2026-11-03 03:10 | Usage sync now (Derek 03:07, 99%) | Pushed main, 964 files, 415M, 2 min 30 s. Final sync scheduled about 03:19 after threads finish filing issues. |
| 2026-11-03 03:22 | Final usage sync (99%) | Pushed main, 964 files, 415M, 2 min 19 s. Same file count as 03:10, so nothing new landed. No more extra syncs; 03:38 check continues. |
| 2026-11-03 03:41 | Scheduled check: PC unreachable (usage.json not readable), used get_session flag allowed_warning; no upload requests; synced | Pushed main, 964 files, 415M, 2 min 14 s. Same count as 03:22. |
| 2026-11-03 06:41 | Scheduled check: PC unreachable twice, flag still allowed_warning (resets 11-08 22:00 UTC); no upload requests; synced | Pushed main, 964 files, 415M, 2 min 48 s. Same count as 03:41, so no new files while Derek is out of usage. |
| 2026-11-03 09:42 | Scheduled check: PC unreachable, flag allowed_warning; no upload requests; synced | Pushed main, 964 files, 415M, 3 min 1 s. Unchanged since 03:41 (Derek out of usage). |
| 2026-11-03 12:42 | Scheduled check: PC unreachable, flag allowed_warning; no upload requests; synced. FIRST IMPORT of the friend's branch: 20 files into Friend/ | Pushed main, 964 files, 415M, 2 min 54 s. |
| 2026-11-03 15:42 | Scheduled check: PC unreachable, flag allowed_warning; no upload requests; synced; friend branch re-imported (24 files, was 20) | Pushed main, 964 files, 415M, 3 min 32 s. |
| 2026-11-03 18:46 | Scheduled check: PC unreachable, flag allowed_warning; no upload requests; synced; friend branch re-imported (26 files) | Pushed main, 964 files, 415M, 7 min 28 s (slower than usual, no error). |
| 2026-11-03 21:48 | Scheduled check: PC unreachable, flag allowed_warning; no upload requests; synced; friend branch unchanged (26 files) | Pushed main, 964 files, 415M, 9 min 2 s. Runs are getting slower (3 min, 7.5 min, 9 min) with no content change since 03:41; no error. |
| 2026-11-04 00:41 | Scheduled check: PC unreachable, weekly warning assumed still on (reset 11-08 22:00 UTC); no upload requests; synced; friend branch unchanged (26 files) | Pushed main, 964 files, 415M, 2 min 44 s. |
| 2026-11-04 03:42 | Scheduled check: PC unreachable, weekly warning assumed on; no upload requests; synced; friend branch unchanged (26 files) | Pushed main, 964 files, 415M, 2 min 46 s. |
| 2026-11-04 06:42 | Scheduled check: PC unreachable, weekly warning assumed on; no upload requests; synced; friend branch unchanged (26 files) | Pushed main, 964 files, 415M, 3 min 3 s. |
| 2026-11-04 09:42 | Scheduled check: PC tools not connected, weekly warning assumed on; no upload requests; synced; friend branch unchanged (26 files) | Pushed main, 964 files, 415M, 3 min 32 s. |
| 2026-11-04 12:42 | Scheduled check: no upload requests; synced; friend branch unchanged (26 files). PC reachable briefly: usage.json says 100% (23:19 UTC Nov 3) | Pushed main, 964 files, 415M, 2 min 58 s. Asked Derek whether to drop to daily until the 11-08 22:00 UTC reset. |
| 2026-11-04 12:50 | Coordinator relay: switch to DAILY syncs until the reset 11-08 22:00 UTC (checks every 3 h only list upload requests) | No sync run. Last sync 12:42 UTC. |
2026-11-08 22:05 UTC full sync (post-reset, coordinator-requested): pushed main, 972 files, 415M, friend branch still absent, no upload requests checked via sync only
2026-11-09 03:53 UTC add-only sync (plain push): 1002 files, 416M; Setup, Coordinator and 15 skill files in repo; issue #2607 filed and closed by mistake
2026-11-11 21:05 UTC new-project sync (Sync-Agent thread): shared folder already matched main (setup thread copy at 20:50); 76 media files differ only by the 5.8 KB app metadata (left as is); added Design-Agent/notes/rich-money-bags-3360.md from the shared folder to the repo; mirrored 32 skills, 9 agent files, Setup, Coordinator, memory and root md files into /mnt/project-files/Sync-Agent/repo-mirror/ (shared folder only, not committed to the library repo). memory/project-instructions.md and project-memory.md left for PR #7.
2026-11-11 23:53 UTC: PR #7 merged (project-memory.md and project-instructions.md are the new project versions; library PRs auto-merge from now on, Derek). Branch cleanup done by Derek from PowerShell on his PC: library has only main; game repo went from 1256 to 67 branches (1204 merged branches deleted; open-PR heads, 35 unmerged no-PR branches and new branches kept). Tip SHAs saved on the PC in Downloads\catch a cat cafe\branch-cleanup-2026-11-11\. Cloud sessions and Claude Code on the PC both block remote branch deletes.
2026-11-12 00:32 UTC pre-restart sync: 95 files from the shared folder into the repo (91 new: Design, Growth, Model and Motion-FX previews, sounds, dashboards, tools; 4 updated incl. Model Agent.md and Research-Agent HANDOFF.md); gameplay/mouse-dash filed under Gameplay-Engineer/mouse-dash; repo copies of Gameplay-Engineer/HANDOFF.md and sync-log.md copied back to the shared folder; Sync Agent.md state block added.
2026-11-12 00:45 UTC last pre-restart sync: PRs #9 to #14 (role files and handoffs of all six other threads) are on main and copied to the shared folder; project-memory.md refreshed.
2026-11-12 03:10 UTC overnight sync: 112 new files from the shared folder (launch pictures, 25 ads, thumbnails, event text, Town Square previews, tools); memory copy refreshed (Derek asleep line, new issues, Theme Park idea); Design-Agent/notes/next-area-ideas.md added.
2026-11-12 09:15 UTC morning sync: new overnight files from the shared folder (new files only); #2 RULE and overnight lines added to project-memory.md.
2026-11-12 10:35 UTC mid-morning sync: 13 files from the shared folder (Studio walk and launch check lists, funnels 09:50, Lucky Charm, Rare Cats tab, stuck cat and give-up pictures, icon ids).
2026-11-12 12:10 UTC sync after the usage reset: project-memory.md rebuilt word for word (lane files changed; instructions unchanged); 6 new files from the shared folder (palm frond before and after, Saturday picture draft, rainbow dark cats).
2026-11-12 12:20 UTC memory refresh: MEMORY.md replaced as a whole with the coordinator's condensed 12:17 UTC version (sent in two messages, since this session's memory view still shows 10:04 UTC); lane files unchanged.
2026-11-12 12:26 UTC memory refresh: rebuilt from the live memory files (view caught up): MEMORY.md 24 lines with the Friday update index line and three corrected lines, new friday-update-2026-11-13.md and secret-cats-dark-shape-rule.md, lane files updated.
2026-11-12 12:32 UTC sync: 37 files from the shared folder (waiting-on-derek list picture, Friday update event text, test plan and Studio list for 11-13, Friday banner, secret cats and Lucky Charm drafts, icon options v2 and countdown set, dashboard 12:20, key stats).
2026-11-12 12:58 UTC memory refresh: MEMORY.md 28 lines (publish scope, Review-QA PC session, #3548 to #3560, trait roll countdown icons, Speed Shoes rule, Secret cats numbers) and updated lane files.
2026-11-12 13:12 UTC memory: added Derek's 13:00 to 13:08 UTC decisions (new file derek-decisions-2026-11-12-afternoon.md with an index line), the corrections line and the parked line; library copy rebuilt.
- 2026-11-12 18:15 UTC: copied 89 shared files changed since 13:00 UTC (41 new or changed in the library; Model-Agent 59, Growth-Agent 12, Gameplay-Engineer 8, Motion-FX-Agent 5, Design-Agent 4, Review-QA-Agent 1). Secret scan clean. Game repo PR #3654 merged (idea credits section 9).

## 2026-11-12 23:06 UTC
Copied 25 new or changed shared files (changed since 18:15 UTC) from Design-Agent, Gameplay-Engineer, Growth-Agent, Model-Agent and Motion-FX-Agent, plus Sync-Agent pictures for #3691, #3686 and #3710. No file shrank, no secret pattern found. Next cut-off: 2026-11-12 23:06 UTC.

## 2026-11-12 23:50 UTC
Branch cleanup in the game repo: the repo's branch-cleanup job (fixed in #3745, run from that branch) deleted 180 finished branches at 23:41 UTC. Dry run before it: 259 branches, 178 to delete, 81 kept (42 with open PRs, 39 never merged). Memory copy rebuilt with the Cleanup line marked done.

## 2026-11-13 00:24 UTC
Copied the shared files changed since 23:06 UTC (count in the commit), plus the Sync-Agent picture for #3744. No file shrank, no secret pattern found. Next cut-off: 2026-11-13 00:24 UTC.
- 2026-11-13 00:58 UTC: 13 files changed since 00:24 UTC (Design-Agent stylua-check, Growth-Agent event text and error read, Model-Agent icon 2026-11-13). No shrinks, no secrets found.
- 2026-11-13 02:41 UTC: 76 files changed since 00:58 UTC (Design-Agent patches and stylua-check copies, notes, others). No shrinks, no secrets found.
- 2026-11-13 03:32 UTC: 6 files changed since 02:41 UTC. No shrinks, no secrets found.
- 2026-11-13 04:16 UTC: 6 files changed since 03:32 UTC. No shrinks, no secrets found.
- 2026-11-13 05:00 UTC: 3 files changed since 04:16 UTC, plus memory copy. No shrinks, no secrets found.
- 2026-11-13 05:48 UTC: 10 files changed since 05:00 UTC, plus memory copy. No shrinks, no secrets found.
- 2026-11-13 07:17 UTC: 2 files changed since 05:48 UTC, plus memory copy. No shrinks, no secrets found.

## 2026-11-13 23:50 UTC

Cut-off 2026-11-13 07:17 UTC. Copied 182 project files (Design-Agent 64, Model-Agent 63, Growth-Agent 33, Gameplay-Engineer 12, Motion-FX-Agent 9, Review-QA-Agent 1), about 57 MB. No .md shrank, secret scan clean. Memory copy rebuilt (rule 29); project instructions unchanged.

## 2026-11-14 00:35 UTC

Cut-off 2026-11-13 23:49 UTC. Copied 23 project files (Model-Agent 17, Design-Agent 2, Gameplay-Engineer 2, Growth-Agent 2), for Derek's station pictures. Secret scan clean. Memory copy rebuilt.

## 2026-11-14 03:25 UTC

Cut-off 2026-11-14 00:34 UTC. Copied 55 project files (Design-Agent 7, Gameplay-Engineer 2, Growth-Agent 4, Model-Agent 39, Motion-FX-Agent 3). Secret scan clean. Memory copy rebuilt; instructions unchanged.

## 2026-11-14 11:56 UTC

Cut-off 2026-11-14 03:25 UTC. Copied 41 project files (Design-Agent 13, Growth-Agent 16, Model-Agent 12). Design-Agent/notes/tier9-10-cafe-spots.md is shorter than the library copy, so the old one stays and the new one is saved beside it as tier9-10-cafe-spots-2026-11-14.md. Secret scan clean. PC folder copy (library/PC/) runs from Derek's PC before his laptop move.

## 2026-11-14 15:47 UTC

Cut-off 2026-11-14 11:52 UTC. Copied 114 project files (Model-Agent 80, Growth-Agent 20, Design-Agent 8, Gameplay-Engineer 5, Review-QA-Agent 1). No .md shrank, secret scan clean. Memory copy rebuilt from the 15:42 UTC memory (TOP RULE and LAPTOP MOVE lines first); instructions unchanged. Final PC folder pass (library/PC/) runs from Derek's PC before his laptop move.

## 2026-11-15 01:45 UTC

Cut-off 2026-11-14 15:45 UTC. Copied 484 project files (Model-Agent 244, Review-QA-Agent 142 incl. laptop-qa-2026-11-14 goal cards, Design-Agent 59, Growth-Agent 34, Motion-FX-Agent 4, Gameplay-Engineer 1), about 233 MB. No .md shrank, secret scan clean. Instructions (SLEEP MODE on top) and memory copied word for word (rule 29). Earlier tonight: library/Laptop/qa-2026-11-14 (8002f10) from Derek's laptop.
- 2026-11-15 09:10 UTC: 115 project files changed since 01:40 UTC copied (Model-Agent 98, Design-Agent 8, others 9).
- 2026-11-15 10:10 UTC: 48 project files changed since 09:08 UTC (ticket booth, dragon keep, late station icons, harvest week pictures); merged-2026-11-15.md, sunday-launch-checklist-2026-11-15.md, README current state.
- 2026-11-15 11:30 UTC: 45 project files changed since 10:08 UTC; Sync-Agent branch snapshot, CI batches, merge fixes.
- 2026-11-15 12:40 UTC: FULL sync before the project restart (every shared file, memory word for word, instructions, new-project coordinator guide, collaborator note, branch cleanup list).

## 2026-11-20 17:20 UTC (Derek: back up before usage runs out)
- Memory word for word: memory/project-memory.md (MEMORY.md) and memory/files-2026-11-20/ (187 topic files). Instructions unchanged (coordinator confirmed text 17:17 UTC).
- Project files: size compare of /mnt/project-files against library/ (mtime missed the Nov 20 folders). 597 files, about 309 MB. Skipped: superseded page video drafts 1 to 7 (FINAL kept), story video v1 to v4 drafts (v4b, v5, story 1 v4 kept), page-video-v2, raw48 wavs, .pyc. uploads/ to library/Uploads/, setup/ to library/Setup/setup-lower/.
- State 2026-11-20 block added on top of every thread context md (library and /mnt/project-files), README and START-HERE.

## 2026-11-21 00:50 UTC (FINAL, Derek wrapped up the project)
- Memory word for word: memory/project-memory.md and memory/files-2026-11-21/ (188 topic files; replaces files-2026-11-20). Instructions word for word from Coordinator/final-2026-11-21/project-instructions.md (unchanged text).
- Project files: 19 new or changed files (every thread handoff, GE handoff-2026-11-21 with scripts, Growth handoff-2026-11-21, benchmark sheet).
- README rewritten as the one rebuild guide. Scheduled tasks listed in library/Coordinator/scheduled-tasks-2026-11-21.md.

## 2026-11-21 09:45 UTC (tidy, Derek's ask)
- Moved: root Sync-Agent/ into library/Sync-Agent/; library/Motion-FX/ into library/Motion-FX-Agent/video-tools/; library/Uploads/hearth/ into library/Derek-uploads/hearth/; library/Research-Agent/ into library/Growth-Agent/Research-Agent/key-stats-private/; library/Setup/setup-lower/ to library/Coordinator/instructions-history/; older memory files into memory/archive/; START-HERE-new-project.md and Setup/new-project-coordinator.md into library/Archive/old-entry-files/.
- Deleted (in git history before the tidy commit): library/Archive/Derek-machines (6,780 files, 2.2 GB, old PC and laptop copies), superseded old-* picture folders in Model-Agent and Growth upload-pack, 7 .pyc files. Added .gitignore.

## 2026-11-22 15:25 UTC (new project rebuild, Derek: "update the memory and instructions then do the full rebuild")
- Instructions: the new project's instructions box matches memory/project-instructions.md word for word (diff clean). No change.
- Memory: the new project memory (MEMORY.md plus 188 topic files, loaded by the coordinator 15:08 UTC) matches memory/project-memory.md and memory/files-2026-11-21/ byte for byte. No change.
- Project files: size compare of /mnt/project-files against library/: only PNG metadata drift (about 5.8 KB, ignored) and Design Agent.md, which the rebuilt Design thread is editing now (its own push).
- Board: derekburnz/Cat-Cafe has 0 open PRs and 1 open issue (#5641 Gift Stall sparkle, Motion-FX). main 8eb118371. Nothing queued on the PC.

## 2026-11-23 12:55 UTC (idle-check sync)
- Memory word for word: memory/project-memory.md (MEMORY.md) and memory/files-2026-11-23/ (198 topic files; files-2026-11-21 moved to memory/archive/). Instructions unchanged.
- Project files: 87 new or changed files by size compare (Design minute-five shots, GE live switch list, Growth Nov 22 reads and benchmark PNGs, story videos v4b, Model Christmas home set and Gift Stall check, Review-QA template review, Sync Studio QA shots and queue). Skipped .pyc, story-videos-v4 mp4 drafts (v4b kept) and media that differ only by app metadata (5.6 to 6.0 KB).
- 2026-11-24 13:10 UTC: memory resync (MEMORY.md plus 10 topic files: Christmas restart approved, bug reports cleared).

## 2026-12-01 16:00 UTC (final sync before the account move, Derek: "finish syncing up everything to both repo's and put a handoff")
- Game repo: 0 open PRs and 0 open issues; main c86b0d3cc. Nothing to push.
- Instructions: unchanged (diff clean against the project's instructions).
- Memory word for word: memory/project-memory.md and memory/files-2026-12-01/ (207 topic files; renamed from files-2026-11-23, 1 removed, 7 added, the rest updated).
- Project files: 216 new or changed files by size compare (Growth voice tests, story kits and videos v4c and Christmas, reads Nov 22 to 24; Model cool cats kit, video cast, held cats, home backup, park lite, Christmas posters Nov 28 and 29, Creampuff brand; Motion-FX carry hold and cat animations; GE floating tip shot; Derek's chat uploads; Sync queue). Skipped .pyc and story-videos-v4 mp4 drafts. Nothing over 95 MB.
- Added HANDOFF-2026-12-01.md and a pointer at the top of README.md.

## 2026-12-02 19:05 UTC (new account rebuild check, Derek: "continue with the resetup of memory/project instructions")
- Instructions: the new project's box matches memory/project-instructions.md word for word.
- Memory: 207 topic files byte for byte the same as memory/files-2026-12-01/. MEMORY.md gained one line (REBUILD Dec 2) and one new file rebuild-2026-12-02.md from the coordinator; both copied (project-memory.md updated, file added to files-2026-12-01/).
- Project files: every library/<Thread>/ (not Archive) is in /mnt/project-files/<Thread>/ with nothing missing.
- Board: derekburnz/Cat-Cafe 0 open issues, 0 open PRs, main c86b0d3.

## 2026-12-02 19:30 UTC (library cleanup, Derek: "clear library of old files")
- Removed 1,350 files in 40 paths (all still in git history):
  - `library/Archive`
  - `memory/archive`
  - `library/Coordinator/archive`
  - `library/Coordinator/handovers`
  - `library/Coordinator/setup-2026-11-17`
  - `library/Coordinator/trim-2026-11-19`
  - `library/Coordinator/final-2026-11-21`
  - `library/Coordinator/scheduled-tasks-2026-11-17.md`
  - `library/Coordinator/handover-results-2026-11-17.md`
  - `library/Design-Agent/archive`
  - `library/Design-Agent/handovers`
  - `library/Design-Agent/Tutorial-Agent`
  - `library/Gameplay-Engineer/archive`
  - `library/Gameplay-Engineer/handovers`
  - `library/Gameplay-Engineer/Tools-Agent`
  - `library/Gameplay-Engineer/UI-Engineer`
  - `library/Growth-Agent/archive`
  - `library/Growth-Agent/Monetization-Agent`
  - `library/Model-Agent/archive`
  - `library/Model-Agent/handovers`
  - `library/Motion-FX-Agent/Animation-Engineer`
  - `library/Motion-FX-Agent/VFX-Agent`
  - `library/Review-QA-Agent/QA-Planner`
  - `library/Review-QA-Agent/Review-Agent`
  - `library/Sync-Agent/archive`
  - `library/Sync-Agent/handovers`
  - `library/Sync-Agent/Planning-Manager`
  - `library/Sync-Agent/repo-mirror`
  - `library/Motion-FX-Agent/Sound-Agent/audio`
  - `library/Motion-FX-Agent/Sound-Agent/handovers`
  - `library/Motion-FX-Agent/Sound-Agent/mouse-dash-3296`
  - `library/Motion-FX-Agent/Sound-Agent/music-drafts-2026-11-03`
  - `library/Motion-FX-Agent/Sound-Agent/mystic-pool-3389`
  - `library/Motion-FX-Agent/Sound-Agent/notes`
  - `library/Motion-FX-Agent/Sound-Agent/tools`
  - `library/Review-QA-Agent/Laptop-Tester/HANDOFF.md`
  - `library/Review-QA-Agent/Laptop-Tester/images`
  - `library/Review-QA-Agent/Laptop-Tester/notes`
  - `library/Review-QA-Agent/Laptop-Tester/test-runs`
  - `library/Review-QA-Agent/Laptop-Tester/video`
- Kept: current handoff and README, every thread context md, Setup/, memory/project-*.md and files-2026-12-01/, Coordinator/scheduled-tasks-2026-11-21.md (still referenced), Growth-Agent/Research-Agent, Sound-Agent/trailer (trailer music in memory), Laptop-Tester/tools (Studio scripts in Setup), census files (in memory), all dated task folders.
- References to removed paths updated in README.md, HANDOFF-2026-12-01.md and Setup/2-threads-and-models.md.
