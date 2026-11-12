---
name: background-2026-10-to-11-09
description: Old memory index of Derek's first project (Oct 26 to Nov 9): freezes, usage rules, launch plan, group and money facts. History; newer files win.
type: project
---

> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.


History only. Where this disagrees with HANDOFF.md, project-memory.md or project-instructions.md, those win.

# Roblox Dev project memory

Source: Derek's plan doc (Google Doc 17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y). Companion: Game Ideas.docx (the friend).

## NEVER STOP RULE (Derek 11-11 11:44): threads never sit blocked and never wait for "continue"; finish a task, take the next open issue in any lane; a question for Derek goes to the coordinator as one short plain line or a decision card, never a long unclear blocked message (he reads on a phone). [[cat-cafe-standing-rules-2026-11-09]]

## STANDING RULES 11-09 12:25 (newest, win over older notes): restart publishes wait for 20+ restart-needing changes except announced waves (11-09 23:00 UTC), no-restart merges go live as normal; ads by name, at least 8 running in learning; ad images one subject + 3-4 huge words checked at ~150 px, and the cat shown is almost always a Legendary or Mythic (e.g. legendary ninja) (Derek 12:51); check model format against earlier cats/areas first; every ask an issue to an existing thread, no new threads; What's new board every 20-50 merges; daily report 10:45 UTC with PNG stats + separate funnels summary; OWNER_KEY (repo secret) has full Open Cloud scope, always try it when the publish key lacks a scope (Derek 12:20), manual-dispatch workflows only, never print it. [[cat-cafe-standing-rules-2026-11-09]]

## FREEZE LIFTED (Derek 11-09 03:57): publish all at once with a restart once everything doable is merged, QA first. Make assumptions while he sleeps. Never run library_sync.sh (it force-pushed over this repo 11-09). Start at the repo README.

## GAME FREEZE, now lifted (Derek 11-09 03:30, msg cmsg_013qN89qm42ki2LesckytTSM6yWrmBg3qdEbvJGhsbbDzx)
Game is LIVE: NO PRs, merges or publishes to derekburnz/Cat-Cafe until Derek lifts it. All 13 threads told to write/update a skill .md in library/<Thread>/ on the library repo; Derek then deletes the old threads. Reset steps 11-08 done (all context.md saved, full library sync 22:05).

## AT USAGE RESET (Derek 11-04 14:59, msg cmsg_013qN89qm42ki2LesckytTSMHDj8YfVuw6JSpa3UTHWEeC) DO FIRST
1. Models: Opus 5.5 HIGH = UI-Engineer, Gameplay-Engineer, Review-Agent, Model-Agent. Opus 5.5 MEDIUM (new project default) = Animation, VFX, Design, Tools, Sound, coordinator. SONNET 5.5 = Sync, QA-Planner, Research, Device-Tester, Monetization. Threads change via /model and /effort typed in the thread by Derek, or a fresh replacement thread.
2. Every thread: finish current task, write <Thread>/context.md (state, tools, processes, open issues, key ids), sync to library, then restart fresh from that file.
3. Research-Agent: find ways to cut usage (weekly ran out in under 2 days). DONE: Research-Agent/usage-reduction-2026-11-04.md (fresh threads from context files, 3 to 5 threads at once, batch asks).

## Standing rules
- NAMING: never name the friend collaborator; say "friend". Derek will set them up with GitHub, laptop, Claude.
- COORDINATOR: NO NEW THREADS without asking Derek. Route to the owning thread. One line per live version and model checkpoint. New asks go to the bottom of a thread's queue; Derek is often asleep, threads park questions. Blanket OK 10-28 for everything he read.
- ISSUES FIRST (Derek 11-03 01:14): every open request is a detailed GitHub issue (label `claim` = someone is working it, area labels, milestone "playtest 2026-11-03", PR #953 adds labels/milestone/Task form/rule 15); threads claim and work from issues; the friend takes over when Derek's weekly usage runs out. Derek's items labelled needs-derek.
- HARD STOP (Derek 11-03 03:07, usage 99%): ALL threads stopped. Week resets Sunday 22:00 UTC. Handover notes in <Thread>/handover-2026-11-03.md. Sync-Agent 3-hourly after reset. 11-04 a separate CLI coordinator session (session_01QtKGKzNN8BYAJ2wejC5nN6) worked #1079 order bubbles and #1083 Tools workflow; Derek asked to continue it here (status asked, unanswered).
- USAGE: at ~95% weekly Claude usage, full library re-sync is priority. Hourly PC task "CatCafe Usage Check" writes Documents\cat-cafe-usage\usage.json; Sync-Agent reads it. "usage is at 95%" = tell Sync-Agent "usage sync now". [[claude-usage-visibility]]
- ARTIFACTS allowed, but every important deliverable ALSO saved in /mnt/project-files/<Thread-Name>/ (syncs to PRIVATE repo derekburnz/Cat-cafe-library). Derek HIMSELF added the library repo to project settings 11-04 13:47. [[library-sync]]
- Questions for Derek go under "Set N questions" in the Google Doc (Set 6 Q1 to Q11 Design-Agent, others Q12+).

## Launch plan (Derek 11-01)
No rework; all F84 to F103 done. Go public, run ads 7 days, patch daily, then decide. [[cat-cafe-launch-plan]] [[cat-cafe-going-public]] Release checklist: Tools-Agent/going-public-plan.md s6.
Monetization: 50k Robux budget; ads by card. Money ladder, whale items, starter cat gated on group join, passes half price week 1, VIP R$25, private servers R$50/month or free (open). Under-16 fee 1,000 paid on main. No dark patterns, odds shown.
Group "Creampuff Games" id 107520049. GAME OWNED BY GROUP since 11-03 01:31 (cannot move again for 30 days). ALT (Roblox 2573351) OWNS GROUP; Derek's main on Admin role, which keeps the Open Cloud key and publishing working. Picture/thumbnail uploads need a GROUP-OWNED key: Derek must create key github-store-art (steps on #985) and save as repo secret ROBLOX_GROUP_KEY. Analytics reads broke after the move (#945). Collaborator "Developer" group role for the friend. Group text filter blocks "Roblox" and "games". All 139 sounds and pictures shared with the experience (#913).

## Friend collaboration [[cat-cafe-friend-collab]]
Friend uses own Claude project with Sync-Agent. Collab package Research-Agent/collab-package/, branches friend/. Task claiming on public repo (CLAUDE.md rule 15). GitHub user 2573351 has WRITE on Cat-Cafe and library repo. Group Developer role still open. Friend's branch imported to /mnt/project-files/Friend/ each sync.

## State 11-08
Open PRs: Animation DRAFT #1022 cannon flight; Gameplay #1002 merges RIGHT AFTER #1022. Gameplay has no open issues (#1023 closed). Tools all closed. Open: UI (relist ui issues), QA #937 #940 #945, Sound #980 #982 #983, Model #949 #950, VFX #1018 #1019, Animation #968 #1021 #977 (on hold).
Place 119569792798199, universe 10773193456. A Studio session holding the place blocks publishes. Audio uploads 100/100 until 11-25. Studio playtests miss landed work and never write leaderboards, so test on live build.
Store art [[cat-cafe-store-art]] [[cat-cafe-thumbnail-study]]. TRAILER storyboard Animation-Engineer/trailer/storyboard.md, script PR #926.

Open asks on Derek: create ROBLOX_GROUP_KEY; analytics access (#945); review #1031 and #926; pick P cat (#1032) and icon; when build is ready to record; starter cat gate; private servers paid/free; Set 6 questions; VFX loudness; group Developer role for friend; which 3 to 5 threads to restart first.

Studio: PC only (DESKTOP-DFOGFG7). "Failed to fetch place info" = log out of Studio, close all, sign in again. Studio MCP: `claude mcp add --transport stdio Roblox_Studio -- "cmd.exe" "/c" "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"`. Tools-Agent can open its own Remote Control session.

## Infra and rules
Repo derekburnz/Cat-Cafe PUBLIC, branch + PR, CI gate (15 to 20 min), native auto-merge; threads merge their own reviewed PRs. Publish via Actions publish.yml; upload-image.yml, bug-reports.yml, audio uploads via Actions (creator 40908216). Debug: game.ServerStorage.CatCafeDebug:Invoke(...). DevEx $0.0038/Robux.
Code in files via Rojo; server authoritative, validate and rate-limit remotes; one feature per branch; done = sourcemap, luau-lsp, selene, stylua, clean playtest; original IP; decisions in docs/decisions.md.
Derek rules: Blender EL4CTEO/blender-skills kit, asset-qa gate, quality bar Fish Market stall, models solid and climbable, renders show scale with cats, no placeholder characters, W mouth default; thread names Category-Agent/Engineer; same rarity odds everywhere, further areas pay more. Ads 30k to 60k Robux 1 to 2 weeks.

## Threads (prefix cmsg_013qN89qm42ki2LesckytTSM)
Design-Agent ...KsP3S4VERwBWqZX1hHEe1i, Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Model-Agent ...WbeLw3w4qi6kiquNrMoEnr, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Animation-Engineer ...JUGKdWH1vRZt4ySXtx5hGH, Sound-Agent ...T3QTy8WanaTnXFX4NnPcob, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, QA-Planner ...AS2fYFBbbv9NXWy1nNAAYw, Device-Tester ...TdijYuYZwSwviPQ8n6RuV (parked), Tools-Agent ...6XTCMHG9u1c1T1A8uBVAfT, Monetization-Agent ...76ntG1aibArn9TbiDrfqgG (current; old ...HzVjMTHohNWmVTHbXHqpBS), Research-Agent ...6yi37Kj9dieczZfXkretq6, Sync-Agent ...JvYW64iVRZpR9iPxjm9pRh, Fix Studio failing to open the place ...2RvnFMB6tPu9v3ZPiCZJTW. Resolved: Planning-Manager, Tutorial-Agent. [[thread-routing]]

## Who and goals
Derek: lead dev/producer, IT student, new to Luau, Studio, 3D art. Goals: learn multi-agent workflow, portfolio, fun, revenue a bonus. ULTRA plan. Default model Opus 5.5 MEDIUM (Derek 11-04). Coordinator Opus 5.5 medium. Parked: wandering merchant, cat auto battler.

## Memory index
[[cat-cafe-name]] [[cat-cafe-scaffold]] [[cat-cafe-pr-stack]] [[cat-cafe-native-automerge]] [[cat-cafe-merge-publish]] [[cat-cafe-cloud-images-reports]] [[cat-cafe-repo-public]] [[cat-cafe-design]] [[cat-cafe-world-layout-v2]] [[cat-cafe-growth-research]] [[cat-cafe-asset-pipeline]] [[cat-cafe-ui-state]] [[cat-cafe-ui-rules]] [[cat-cafe-ui-queue]] [[cat-cafe-code-review-state]] [[cat-cafe-qa-status]] [[cat-cafe-world-scan]] [[cat-cafe-pace-spec]] [[cat-cafe-hometown-cannon]] [[cat-cafe-minigame-rework]] [[cat-cafe-cat-looks]] [[cat-cafe-themed-cats]] [[cat-cafe-themed-props]] [[cat-cafe-cat-outfits]] [[cat-cafe-cat-bodies]] [[cat-cafe-cat-stats]] [[cat-cafe-tackle-poses]] [[cat-cafe-anim-carry-stuck]] [[cat-cafe-rewards]] [[cat-cafe-golden-fish]] [[cat-cafe-cosmetics-models]] [[cat-cafe-intro-cutscene]] [[cat-cafe-tackle]] [[cat-cafe-quests]] [[cat-cafe-cat-levels]] [[cat-cafe-town-layout-v3]] [[cat-cafe-bigger-areas]] [[cat-cafe-economy-pace]] [[cat-cafe-bowl-levels-difficulty]] [[cat-cafe-audio-upload]] [[cat-cafe-audio]] [[cat-cafe-audio-quiet]] [[cat-cafe-audio-reuse]] [[cat-cafe-store-video-audio]] [[cat-cafe-vfx-animation]] [[project-file-folders]] [[cat-cafe-desktop-tester]] [[cat-cafe-model-per-thread]] [[cloud-session-tooling-limits]] [[ai-tooling-survey]] [[game-ideas-doc]] [[cat-cafe-specs-nov1]] [[thread-attachments]] [[claude-mods-verdict]]
- [[cat-cafe-collab]]
- [[overnight-2026-11-05]]
- [[ui-engineer]]

## More memory files (index re-added by Sync-Agent, 2026-11-09)
- [[blender-skills-usage]]
- [[cat-cafe-ads-and-key-stats]]
- [[cat-cafe-alpha-build]]
- [[cat-cafe-anim-issues-nov3]]
- [[cat-cafe-animation-engineer]]
- [[cat-cafe-area-kits]]
- [[cat-cafe-audio-sheets]]
- [[cat-cafe-auto-merge]]
- [[cat-cafe-bait-dealer]]
- [[cat-cafe-bug-reports]]
- [[cat-cafe-cafe-walk]]
- [[cat-cafe-cannon-flight]]
- [[cat-cafe-catch-controls]]
- [[cat-cafe-crate-models]]
- [[cat-cafe-derek-small-asks]]
- [[cat-cafe-engineer-contracts]]
- [[cat-cafe-engineering-state]]
- [[cat-cafe-f100-camp-extras-hooks]]
- [[cat-cafe-f101-rally-hooks]]
- [[cat-cafe-f102-trade-shapes]]
- [[cat-cafe-f85-long-areas]]
- [[cat-cafe-f90-menu-models]]
- [[cat-cafe-f91-lawn-hooks]]
- [[cat-cafe-f96-bellhop-hooks]]
- [[cat-cafe-f98-leaderboard-hooks]]
- [[cat-cafe-f99-rainbow-hooks]]
- [[cat-cafe-feedback-audit]]
- [[cat-cafe-first-game-decision]]
- [[cat-cafe-gameplay-engineer-queue]]
- [[cat-cafe-gold-and-placement]]
- [[cat-cafe-icon-ids-f97]]
- [[cat-cafe-luau-lsp-table-literals]]
- [[cat-cafe-model-agent-queue]]
- [[cat-cafe-model-contracts-f64-f80]]
- [[cat-cafe-nap-beds-fit]]
- [[cat-cafe-night-income]]
- [[cat-cafe-render-feedback]]
- [[cat-cafe-rewards-build]]
- [[cat-cafe-spin-wheel-model]]
- [[cat-cafe-ui-board-contracts]]
- [[cat-cafe-ui-hooks-f87-f96]]
- [[cat-cafe-ui-hooks-f88]]
- [[cat-cafe-ui-hooks]]
- [[cat-cafe-v03-build]]
- [[cat-cafe-v05-build]]
- [[cat-cafe-v08-night]]
- [[cat-cafe-v10-round4]]
- [[cloud-luau-testing]]
- [[concept-visuals-draft]]
- [[thread-attachments-folder]]
- [[threads-merge-own-prs]]
