# Roblox Dev project memory

Source: Derek's plan doc (Google Doc 17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y). Companion: Game Ideas.docx (the friend).

## AT USAGE RESET (Derek 11-04 14:59, msg cmsg_013qN89qm42ki2LesckytTSMHDj8YfVuw6JSpa3UTHWEeC) DO FIRST
1. Models: Opus 5.5 HIGH = UI-Engineer, Gameplay-Engineer, Review-Agent, Model-Agent. Opus 5.5 MEDIUM (new project default) = Animation, VFX, Design, Tools, Sound, coordinator. SONNET 5.5 = Sync, QA-Planner, Research, Device-Tester, Monetization. Threads change via /model and /effort typed in the thread by Derek, or a fresh replacement thread.
2. Every thread: finish current task, write <Thread>/context.md (state, tools, processes, open issues, key ids), sync to library, then restart fresh from that file.
3. Research-Agent: find ways to cut usage (weekly ran out in under 2 days).
Then brief Derek on results.

## Standing rules
- NAMING: never name the friend collaborator; say "friend". Derek will set them up with GitHub, laptop, Claude.
- COORDINATOR: NO NEW THREADS without asking Derek. Route to the owning thread. One line per live version and model checkpoint. New asks go to the bottom of a thread's queue; Derek is often asleep, threads park questions. Blanket OK 10-28 for everything he read.
- ISSUES FIRST (Derek 11-03 01:14): every open request is a detailed GitHub issue (label `claim` = someone is working it, area labels, milestone "playtest 2026-11-03", PR #953 adds labels/milestone/Task form/rule 15); threads claim and work from issues; the friend takes over when Derek's weekly usage runs out. Derek's items labelled needs-derek.
- HARD STOP (Derek 11-03 03:07, usage 99%): ALL threads stopped. Week resets Sunday 11-08 22:00 UTC. Handover notes in <Thread>/handover-2026-11-03.md. Usage 100% 11-03 23:19. Sync-Agent on DAILY syncs until reset, then 3-hourly. 11-04 a separate CLI coordinator session (session_01QtKGKzNN8BYAJ2wejC5nN6, ~$200 cloud tokens) worked #1079 order bubbles and #1083 Tools workflow; Derek asked to continue it here (status asked, unanswered).
- USAGE: at ~95% weekly Claude usage, full library re-sync is priority. Hourly PC task "CatCafe Usage Check" writes Documents\cat-cafe-usage\usage.json; Sync-Agent reads it. "usage is at 95%" = tell Sync-Agent "usage sync now". [[claude-usage-visibility]]
- ARTIFACTS allowed, but every important deliverable ALSO saved in /mnt/project-files/<Thread-Name>/ (syncs to PRIVATE repo derekburnz/Cat-cafe-library). Derek HIMSELF added the library repo to project settings 11-04 13:47. [[library-sync]]
- Questions for Derek go under "Set N questions" in the Google Doc (Set 6 Q1 to Q11 Design-Agent, others Q12+).

## Launch plan (Derek 11-01)
No rework; all F84 to F103 done. Go public, run ads 7 days, patch daily, then decide. [[cat-cafe-launch-plan]] [[cat-cafe-going-public]] Release checklist: Tools-Agent/going-public-plan.md s6.
Monetization: 50k Robux budget; ads by card. Money ladder, whale items, starter cat gated on group join, passes half price week 1, VIP R$25, private servers R$50/month or free (open). Under-16 fee 1,000 paid on main. No dark patterns, odds shown.
Group "Creampuff Games" id 107520049. GAME OWNED BY GROUP since 11-03 01:31 (cannot move again for 30 days). ALT (Roblox 2573351) OWNS GROUP; Derek's main on Admin role, which keeps the Open Cloud key and publishing working. Picture/thumbnail uploads need a GROUP-OWNED key: Derek must create key github-store-art (steps on #985) and save as repo secret ROBLOX_GROUP_KEY. Analytics reads broke after the move (#945). Collaborator "Developer" group role for the friend. Group text filter blocks "Roblox" and "games". All 139 sounds and pictures shared with the experience (#913).

## Friend collaboration [[cat-cafe-friend-collab]]
Friend uses own Claude project with Sync-Agent. Collab package Research-Agent/collab-package/, branches friend/. Task claiming on public repo (CLAUDE.md rule 15). GitHub user 2573351 has WRITE on Cat-Cafe and library repo. Group Developer role still open. Friend's branch imported to /mnt/project-files/Friend/ each sync.

## State 11-03
LIVE PRIVATE v181 (02:52; EVERY merged PR published). [[cat-cafe-live-versions]] Place 119569792798199, universe 10773193456. Publish steps issue #1015. Store video upload #988 waits on the cut. A Studio session holding the place blocks publishes. Audio uploads 100/100 until 11-25.
Studio playtests miss landed work and never write leaderboards, so test on live build.
Derek v181 feedback FILED as friend issues: #1023 Bellhop cat faceless; UI under #979: #1024-#1028; Design #1029 crate prices, #1030 Corner Shop restock.
OPEN PRs at stop: Animation DRAFT #1022 cannon flight; Gameplay #1002 merges RIGHT AFTER #1022; Tools #1031 store pictures + ROBLOX_GROUP_KEY (needs review).
HANDOVER ISSUES: #979 (UI; #964, #1020, #968); Gameplay #939 #941 #958; Sound #980 #982 #983; Model #949; #950 order bubble pictures; VFX #1018 #1019; Animation #951 #954 #955-#958 #968 #977 #1021; Tools #985 (blocked on key), #1032 icon + P cat (Tools recommends Blossom), #1015 publish. TRAILER RECORDING ON HOLD (#977).
Store art [[cat-cafe-store-art]] [[cat-cafe-thumbnail-study]]: Set 3 style, actual avatar. Gallery live N, K, L, O. P needs better cat, better THUMBNAIL. Refs Tools-Agent/store-pictures-2026-11-02-set3/.
TRAILER (Animation-Engineer): up to 30 s, storyboard Animation-Engineer/trailer/storyboard.md, script PR #926 awaiting review.

Open asks on Derek: create ROBLOX_GROUP_KEY; analytics access (#945); review #1031 and #926; pick P cat (#1032) and icon; when build is ready to record; starter cat gate; private servers paid/free; Set 6 questions; VFX loudness; group Developer role for friend.

Studio: PC only (DESKTOP-DFOGFG7). "Failed to fetch place info" = log out of Studio, close all, sign in again. Studio MCP: `claude mcp add --transport stdio Roblox_Studio -- "cmd.exe" "/c" "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"`. Tools-Agent can open its own Remote Control session.

## Infra and rules
Repo derekburnz/Cat-Cafe PUBLIC, branch + PR, CI gate (15 to 20 min), native auto-merge; threads merge their own reviewed PRs. Publish via Actions publish.yml; upload-image.yml, bug-reports.yml, audio uploads via Actions (creator 40908216). Debug: game.ServerStorage.CatCafeDebug:Invoke(...). DevEx $0.0038/Robux.
Code in files via Rojo; server authoritative, validate and rate-limit remotes; one feature per branch; done = sourcemap, luau-lsp, selene, stylua, clean playtest; original IP; decisions in docs/decisions.md.
Derek rules: Blender EL4CTEO/blender-skills kit, asset-qa gate, quality bar Fish Market stall, models solid and climbable, renders show scale with cats, no placeholder characters, W mouth default; thread names Category-Agent/Engineer; same rarity odds everywhere, further areas pay more. Ads 30k to 60k Robux 1 to 2 weeks.

## Threads (prefix cmsg_013qN89qm42ki2LesckytTSM)
Design-Agent ...KsP3S4VERwBWqZX1hHEe1i, Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Model-Agent ...WbeLw3w4qi6kiquNrMoEnr, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Animation-Engineer ...JUGKdWH1vRZt4ySXtx5hGH, Sound-Agent ...T3QTy8WanaTnXFX4NnPcob, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, QA-Planner ...AS2fYFBbbv9NXWy1nNAAYw, Device-Tester ...TdijYuYZwSwviPQ8n6RuV (parked), Tools-Agent ...6XTCMHG9u1c1T1A8uBVAfT, Monetization-Agent ...HzVjMTHohNWmVTHbXHqpBS, Research-Agent ...6yi37Kj9dieczZfXkretq6, Sync-Agent ...JvYW64iVRZpR9iPxjm9pRh, Fix Studio failing to open the place ...2RvnFMB6tPu9v3ZPiCZJTW. Resolved: Planning-Manager, Tutorial-Agent. [[thread-routing]]

## Who and goals
Derek: lead dev/producer, IT student, new to Luau, Studio, 3D art. Goals: learn multi-agent workflow, portfolio, fun, revenue a bonus. ULTRA plan. Default model Opus 5.5 MEDIUM (Derek 11-04). Coordinator Opus 5.5 medium. Friends alpha since 10-27, soft launch with ads next. Parked: wandering merchant, cat auto battler.

## Memory index
[[cat-cafe-name]] [[cat-cafe-scaffold]] [[cat-cafe-pr-stack]] [[cat-cafe-native-automerge]] [[cat-cafe-merge-publish]] [[cat-cafe-cloud-images-reports]] [[cat-cafe-repo-public]] [[cat-cafe-design]] [[cat-cafe-world-layout-v2]] [[cat-cafe-growth-research]] [[cat-cafe-asset-pipeline]] [[cat-cafe-ui-state]] [[cat-cafe-ui-rules]] [[cat-cafe-ui-queue]] [[cat-cafe-code-review-state]] [[cat-cafe-qa-status]] [[cat-cafe-world-scan]] [[cat-cafe-pace-spec]] [[cat-cafe-hometown-cannon]] [[cat-cafe-minigame-rework]] [[cat-cafe-cat-looks]] [[cat-cafe-themed-cats]] [[cat-cafe-themed-props]] [[cat-cafe-cat-outfits]] [[cat-cafe-cat-bodies]] [[cat-cafe-cat-stats]] [[cat-cafe-tackle-poses]] [[cat-cafe-anim-carry-stuck]] [[cat-cafe-rewards]] [[cat-cafe-golden-fish]] [[cat-cafe-cosmetics-models]] [[cat-cafe-intro-cutscene]] [[cat-cafe-tackle]] [[cat-cafe-quests]] [[cat-cafe-cat-levels]] [[cat-cafe-town-layout-v3]] [[cat-cafe-bigger-areas]] [[cat-cafe-economy-pace]] [[cat-cafe-bowl-levels-difficulty]] [[cat-cafe-audio-upload]] [[cat-cafe-audio]] [[cat-cafe-audio-quiet]] [[cat-cafe-audio-reuse]] [[cat-cafe-store-video-audio]] [[cat-cafe-vfx-animation]] [[project-file-folders]] [[cat-cafe-desktop-tester]] [[cat-cafe-model-per-thread]] [[cloud-session-tooling-limits]] [[ai-tooling-survey]] [[game-ideas-doc]] [[cat-cafe-specs-nov1]] [[thread-attachments]] [[claude-mods-verdict]]