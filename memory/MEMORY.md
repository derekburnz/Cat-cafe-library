# Roblox Dev project memory

Source: Derek's plan doc (Google Doc 17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y). Companion: Game Ideas.docx (the friend).

## Standing rules
- NAMING: never name the friend collaborator; say "friend". Derek will set them up with GitHub, laptop, Claude.
- COORDINATOR: NO NEW THREADS without asking Derek. Route to the owning thread. One line per live version and model checkpoint. New asks go to the bottom of a thread's queue; Derek is often asleep, threads park questions. Blanket OK 10-28 for everything he read.
- ISSUES FIRST (Derek 11-03 01:14): every open request is a detailed GitHub issue (label `claim` = someone is working it, area labels, milestone "playtest 2026-11-03", PR #953 adds labels/milestone/Task form/rule 15); threads claim and work from issues; the friend takes over when Derek's weekly usage runs out. Derek's items labelled needs-derek.
- HARD STOP (Derek 11-03 03:07, usage 99%): ALL threads stopped and confirmed by 03:14 (UI, Gameplay, Design, Tools). Any new Derek feedback before the week resets Sunday 11-08 22:00 UTC = file as issue for the friend only, unless Derek says otherwise. Handover notes in <Thread>/handover-2026-11-03.md or HANDOVER/handoff. Final library sync 03:22 (964 files, 415 MB, all on private repo main); Sync-Agent back to regular 3-hourly checks.
- USAGE: at ~95% weekly Claude usage, full library re-sync is priority. Hourly PC task "CatCafe Usage Check" writes Documents\cat-cafe-usage\usage.json; Sync-Agent reads it 3-hourly. "usage is at 95%" = tell Sync-Agent "usage sync now". [[claude-usage-visibility]]
- ARTIFACTS allowed, but every important deliverable ALSO saved in /mnt/project-files/<Thread-Name>/ (syncs to PRIVATE repo derekburnz/Cat-cafe-library; NEVER add that repo to project settings). [[library-sync]]
- Questions for Derek go under "Set N questions" in the Google Doc (Set 6 Q1 to Q11 Design-Agent, others Q12+).

## Launch plan (Derek 11-01)
No rework; all F84 to F103 done. Go public, run ads 7 days, patch daily, then decide. [[cat-cafe-launch-plan]] [[cat-cafe-going-public]] Release checklist: Tools-Agent/going-public-plan.md s6.
Monetization: 50k Robux budget; ads by card. Money ladder, whale items, starter cat gated on group join, passes half price week 1, VIP R$25, private servers R$50/month or free (open). Under-16 fee 1,000 paid on main. No dark patterns, odds shown.
Group "Creampuff Games" id 107520049. GAME OWNED BY GROUP since 11-03 01:31 (cannot move again for 30 days; ids, saves, passes kept). ALT (Roblox 2573351) OWNS GROUP since 02:03; Derek's main on Admin role with full permissions (02:05), which is what keeps the Open Cloud key (main's account) and publishing working. BUT picture/thumbnail uploads now need a GROUP-OWNED key: Derek must create key github-store-art (legacy-universe:manage, universe.thumbnail read/write, steps in a comment on #985) and save as repo secret ROBLOX_GROUP_KEY. ALSO analytics reads broke after the move (QA-Planner 11-03 10:43, "no permission to view the metrics", worked at 01:37): give the main's key owner analytics access in the group, or add universe.analytics:read to the group key. Details on #945. Bug reports still read fine. Collaborator "Developer" group role (edit/publish/play/analytics, no revenue/keys/roles) for the friend. Group text filter blocks "Roblox" and "games". All 139 sounds and pictures shared with the experience (#913). Group move issue #987 closed.

## Friend collaboration [[cat-cafe-friend-collab]]
Friend uses own Claude project with Sync-Agent. Collab package Research-Agent/collab-package/ (.zip), branches friend/. Task claiming on public repo (CLAUDE.md rule 15, #845/#920). GitHub user 2573351 (Derek's alt) has WRITE on Cat-Cafe (confirmed 02:26, #986 closed) and on the library repo per Derek. Group Developer role still open. FRIEND'S PROJECT SYNCED FIRST TIME 11-03 12:42: their branch imported to /mnt/project-files/Friend/ (library README, Setup package, memory; 20 files). Sync-Agent imports it on each 3-hourly check.

## State 11-03
LIVE PRIVATE v181 (02:52: clean buttons #1016, potion timers #1017; EVERY merged PR published). v180 clean HUD + icons #1014. v179 shorter prompt cards, owned-only Potions window, net shop pictures, #1009 Bellhop card. v177 net swing 0.22 s #1005, flight card #992, #1003 cannon thump. v176 net away in Town Square. v175 leaderboards #998, nets #989, tutorial X #994. v174 sound fixes #995. v173 Index no Top tab + Claim all. v172 01:44 first playtest batch. v170 BIGGER CAFES 44 x 34; v158 renamed CATCH A CAT CAFE. [[cat-cafe-live-versions]] Place 119569792798199, universe 10773193456. Publish steps issue #1015 (friend publishes after #1002 merges). Store video upload #988 waits on the cut. A Studio session holding the place blocks publishes. Audio uploads 100/100 until 11-25. Awaiting Derek: #926 trailer script.
Studio playtests miss landed work and never write leaderboards, so test on live build. Leaderboards fill when a player leaves.
Derek v181 playtest feedback 03:04 to 03:07, FILED as unclaimed friend issues: #1023 Bellhop cart cat faceless, blocky after claim (guess: face pictures not loading since group move, or client copy of sitting cat fails). UI under #979: #1024 redraw Cafe/Cannon/Potions symbols + add Trade, #1025 top-right tint bleed, #1026 money flicker, #1027 old tips/daily rewards/spin pictures, #1028 dark windows like Index (summary UI-Engineer/live-v181-feedback-issues-2026-11-03.md; live build DOES have clean HUD). Design: #1029 crate prices (now 40/50/60 golden fish by area; rec. 40 everywhere + 5-bundle 180), #1030 coins-only Corner Shop restocking like Fresh Catch, prices scale with income.

OPEN PRs at stop: Animation DRAFT #1022 cannon flight (4 s, Derek OK'd clips) + smoother intro cuts, friend reviews and merges; Gameplay #1002 cannon timings (reviewed) merges RIGHT AFTER #1022 (note on #1002); Tools #1031 adds store pictures O, L, N, K and makes the store tool use ROBLOX_GROUP_KEY (needs review). All UI PRs merged.
HANDOVER ISSUES: tracking #979 (UI; #964 Decor menu with drawn icons, #1020 Store window, #968 switch-on steps); Gameplay #939 #941 #958; Sound #980 songs (Derek OK'd 02:27, upload 11-25 or after ID verification), #982 store video (Animation), #983 optional; Model #949 cafes playtest; #950 F90 dishes FINAL (Derek OK 02:53), issue now = order bubble pictures (UI renders, Tools uploads, UI wires; claim+ui for friend); VFX #1018 cannon effects after #1022 merges, #1019 Studio checks; Animation #951 #954 #955-#958 #968 #977 #1021 timing check (patches also in Animation-Engineer/handoff/); Tools #985 upload O/L/N/K (blocked on key), #1032 new icon + better P cat (options in Tools-Agent/store-icons-2026-11-03/, Tools recommends Blossom), #1015 publish. TRAILER RECORDING ON HOLD (#977).

Store art [[cat-cafe-store-art]] [[cat-cafe-thumbnail-study]]: Set 3 style. Player shots use ACTUAL avatar (R6, Pal Hair, Blue and Black Motorcycle Shirt, Dark Green Jeans). Gallery live: N, K, L, O. Derek 03:01: N and K reworks OK, P needs a better designed cat, upload all earlier-approved pictures (O, L too), make a better THUMBNAIL. All pictures, icon options and render scripts confirmed in private library repo (Tools 03:14). English gallery swap needs a PC session. Refs Tools-Agent/store-pictures-2026-11-02-set3/.
TRAILER (Animation-Engineer): real footage up to 30 s, 3 uploads/month. Storyboard Animation-Engineer/trailer/storyboard.md, script PR #926 awaiting review. Own music. Tools-Agent uploads.

Open asks on Derek: create ROBLOX_GROUP_KEY; restore analytics access for the Open Cloud key (#945); review PR #1031 and #926; pick P cat (#1032) and icon; say when build is ready to record; starter cat gate; private servers paid/free; Set 6 questions; VFX loudness; group Developer role for friend.

Studio: PC only (DESKTOP-DFOGFG7). "Failed to fetch place info" = log out of Studio, close all, sign in again. Studio MCP: `claude mcp add --transport stdio Roblox_Studio -- "cmd.exe" "/c" "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"`. Tools-Agent can open its own Remote Control session.

## Infra and rules
Repo derekburnz/Cat-Cafe PUBLIC, branch + PR, CI gate (15 to 20 min), native auto-merge; threads merge their own reviewed PRs. Publish via Actions publish.yml; upload-image.yml, bug-reports.yml, audio uploads via Actions (creator 40908216, key on Derek's main account, works via main's group Admin role). Debug: game.ServerStorage.CatCafeDebug:Invoke(...). DevEx $0.0038/Robux.
Code in files via Rojo; server authoritative, validate and rate-limit remotes; one feature per branch; done = sourcemap, luau-lsp, selene, stylua, clean playtest; original IP; decisions in docs/decisions.md.
Derek rules: Blender EL4CTEO/blender-skills kit, asset-qa gate, quality bar Fish Market stall, models solid and climbable, renders show scale with cats, no placeholder characters, W mouth default; thread names Category-Agent/Engineer; same rarity odds everywhere, further areas pay more. Ads 30k to 60k Robux 1 to 2 weeks.

## Threads (prefix cmsg_013qN89qm42ki2LesckytTSM)
Design-Agent ...KsP3S4VERwBWqZX1hHEe1i, Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Model-Agent ...WbeLw3w4qi6kiquNrMoEnr, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Animation-Engineer ...JUGKdWH1vRZt4ySXtx5hGH, Sound-Agent ...T3QTy8WanaTnXFX4NnPcob, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, QA-Planner ...AS2fYFBbbv9NXWy1nNAAYw, Device-Tester ...TdijYuYZwSwviPQ8n6RuV (parked), Tools-Agent ...6XTCMHG9u1c1T1A8uBVAfT (Roblox settings, publishing, Open Cloud, GitHub, images, store art), Monetization-Agent ...HzVjMTHohNWmVTHbXHqpBS, Research-Agent ...6yi37Kj9dieczZfXkretq6, Sync-Agent ...JvYW64iVRZpR9iPxjm9pRh (Sonnet), Fix Studio failing to open the place ...2RvnFMB6tPu9v3ZPiCZJTW. Resolved: Planning-Manager, Tutorial-Agent. [[thread-routing]]

## Who and goals
Derek: lead dev/producer, IT student, new to Luau, Studio, 3D art. Goals: learn multi-agent workflow, portfolio, fun, revenue a bonus. ULTRA plan. Default model Opus 5.5, coordinator Fable 5.1. Friends alpha since 10-27, soft launch with ads next. Parked: wandering merchant, cat auto battler.

## Memory index
[[cat-cafe-name]] [[cat-cafe-scaffold]] [[cat-cafe-pr-stack]] [[cat-cafe-native-automerge]] [[cat-cafe-merge-publish]] [[cat-cafe-cloud-images-reports]] [[cat-cafe-repo-public]] [[cat-cafe-design]] [[cat-cafe-world-layout-v2]] [[cat-cafe-growth-research]] [[cat-cafe-asset-pipeline]] [[cat-cafe-ui-state]] [[cat-cafe-ui-rules]] [[cat-cafe-ui-queue]] [[cat-cafe-code-review-state]] [[cat-cafe-qa-status]] [[cat-cafe-world-scan]] [[cat-cafe-pace-spec]] [[cat-cafe-hometown-cannon]] [[cat-cafe-minigame-rework]] [[cat-cafe-cat-looks]] [[cat-cafe-themed-cats]] [[cat-cafe-themed-props]] [[cat-cafe-cat-outfits]] [[cat-cafe-cat-bodies]] [[cat-cafe-cat-stats]] [[cat-cafe-tackle-poses]] [[cat-cafe-anim-carry-stuck]] [[cat-cafe-rewards]] [[cat-cafe-golden-fish]] [[cat-cafe-cosmetics-models]] [[cat-cafe-intro-cutscene]] [[cat-cafe-tackle]] [[cat-cafe-quests]] [[cat-cafe-cat-levels]] [[cat-cafe-town-layout-v3]] [[cat-cafe-bigger-areas]] [[cat-cafe-economy-pace]] [[cat-cafe-bowl-levels-difficulty]] [[cat-cafe-audio-upload]] [[cat-cafe-audio]] [[cat-cafe-audio-quiet]] [[cat-cafe-audio-reuse]] [[cat-cafe-store-video-audio]] [[cat-cafe-vfx-animation]] [[project-file-folders]] [[cat-cafe-desktop-tester]] [[cat-cafe-model-per-thread]] [[cloud-session-tooling-limits]] [[ai-tooling-survey]] [[game-ideas-doc]] [[cat-cafe-specs-nov1]] [[thread-attachments]] [[claude-mods-verdict]]

---

## Merged from branch `friend` (the friend's project), 2026-11-05

# Cat Cafe (the friend's project) memory

## Who and goals
The friend's project: Claude Code on the web, GitHub account 2573351 (write on Cat-Cafe and Cat-cafe-library). Builds Catch a Cat Cafe (Roblox, code name cat-cafe) with Derek (GitHub derekburnz), who runs a Claude Project with the same setup on the same repo. Lane (Derek 11-03 11:50, helping set this account up): take over Derek's open handover work while his usage is out until Sun 11-08 22:00 UTC; review and merge the PRs he left open. Plan: [ask]. Writing preferences: short replies, lead with the answer.

## Standing rules
SHARE THE WORK (11-04 14:35): don't claim every open issue. Each session claims at most ONE new issue at a time (its current one), finishes it, then takes the next; leave unclaimed issues open for Derek's project and others. The Coordinator doesn't pre-assign whole backlogs. DEREK IS BACK (11-04 ~14:15): Derek's project is taking issues and pushing again (branches claude/*). Every session: list open `claim` issues and Derek's open PRs before starting; never touch files a Derek claim or PR names; pull main before starting and merge main in before the final push; keep PRs small. Coordinator syncs memory to the library (branch friend) after every couple of merged PRs.
SESSIONS: start them with create_session source_url=https://github.com/derekburnz/Cat-Cafe, because child sessions without it have no repo and auto mode refuses add_repo. MODELS (Derek 11-03 12:15): every session runs Opus 5.5 at medium effort. No Fable: it needs paid usage credits on this account. This overrides the Fable rows in Setup/3-threads-and-roles.md.
Blender: Model-Agent and any Blender work use EL4CTEO/blender-skills on every asset [[blender-skills-usage]]. NO PROJECTS on this account yet: library = `library/` and memory = `memory/` on branch `friend` of derekburnz/Cat-cafe-library; Derek's copy = branch `main` (read only). Every session pushes to `friend` before ending, never force-pushes. Full mapping in library/Setup/0-without-projects.md. Standing studio, thread and game rules: library/Setup/4-working-rules.md, read first. No new sessions (threads) without asking the person. New asks go to the bottom of a thread's queue. Publishing, uploads, store and group stay with Derek's project for now. KEYS: Derek 11-03 said keys may come to this account; they go ONLY in the cloud environment's settings as environment variables or network secrets, never in chat, files, memory or the repo. Two-project rules [[cat-cafe-collab]], routing [[thread-routing]], library [[project-file-folders]].

## Game state
Lives in Derek's memory: `git show origin/main:memory/MEMORY.md` in the library repo (live version, ids, launch plan, queues, open PRs at Derek's 11-03 stop). Read it before planning; never edit it.

## State 2026-11-03
Setup done: branch `friend` created with Setup/ (package plus 0-without-projects.md), this memory and the library README. Derek's project stopped 11-03 03:14 (usage 99%); his handover issues are on the game repo, milestone "playtest 2026-11-03". 13 open `claim` issues, all Derek's (#939 #941 #949 #950 #954 #955 #958 #968 #977 #980 #1018 #1019 #1021). Unclaimed issues filed for the friend: #1023 to #1030. Open PRs at Derek's stop: #1022 (draft, merge first), #1002 (right after #1022), #1031 (needs review); #926 no longer open.

## Open asks on the person
- Add any keys to the environment settings (Edit environment), and tell the Coordinator the variable names.
- The friend's Claude plan (Pro, Max or Ultra) decides how many sessions run at once.

## Threads (sessions)
Coordinator: session_01DW2up2ZRv25mT87d9T3UqT (setup session; PR #1033 asset-artist names EL4CTEO/blender-skills, draft, watched). Review-Agent: session_01DW2uozjtQBi1SHpMx96HRB (Opus 5.5, 12:18, started with source_url so the game repo is attached; queue #1022 then #1002, #1031, #1033, then UI PRs). The first Review-Agent (Fable) was archived because Fable needs paid usage credits on this account. UI-Engineer: session_01DW2uoy8yAmnkvei9XXSDMk (Opus; #1026 #1025 #1027 #1024 #1028 from #979). Started 11-03 11:53.

## Memory index
[[cat-cafe-collab]] [[thread-routing]] [[project-file-folders]] [[blender-skills-usage]] [[ui-engineer]] [[library-sync]] [[overnight-2026-11-05]]

## Log 2026-11-03 13:15
Merged: #1031 store pictures, #1033 asset-artist names blender-skills, #1035 coin flicker (closes #1026), #1022 cannon flight, then #1002 cannon beats (order held), #1036 settings.json allows add_repo and register_repo_root (Derek OK'd it in the Coordinator chat). Auto-merge on: #1037 top-bar tint (#1025), #1034 review file. UI-Engineer next: #1027. Open for QA: Studio checks of #1022, #1035, #1037. Sessions started after #1036 can attach repos without an auto-mode refusal.
LIVE v182 published 13:26 UTC from main 5e8f7994 (Derek asked): #1031 #1022 #1002 #1035 #1037 on top of v181. Smoke test ok. No save bump, no restart. Derek checks on PC later (Studio checks of #1022 #1035 #1037).

## UI-Engineer 2026-11-03 14:05
#1035 (#1026), #1037 (#1025) and #1038 (#1027) merged; #1040 (#1024 symbols, needs Derek's upload) has auto-merge on; #1041 #1028 dark pilot is a draft and waits on Derek's OK for the other windows. State: [[ui-engineer]]. Pictures: library/UI-Engineer/*-2026-11-03.png.

## 14:25 Derek: publish, then finish ALL open PRs and issues
Publish of main 9748efdb started 14:23 (#1034 #1038-#1042). OWNER_KEY repo secret (user key on group-owner 2573351) works for analytics and homepage thumbnails; PR #1043 makes workflows prefer it. Homepage upload of N O K L _v2 ran 14:21 (Home test swap waits on Derek's yes).
Sessions (all Opus 5.5, started with source_url): UI-Engineer session_01DW2uoy8yAmnkvei9XXSDMk (#1028 rollout then #1020 #965 #966 #964 #972 #973 #950), Review-Agent session_01DW2uozjtQBi1SHpMx96HRB, Gameplay-Engineer session_01DW2uoyYgvkHfeEjwpqSa5h (#1023 #941 #939 #957), Animation-Engineer session_01DW2up2xkrpkq2XmDjYJqTf (#954 #955 #1018 #968 #958 #1021; #1019 #977 need PC), Design-Agent session_01DW2uoxuW3gyhTC1WYbSZAg (#1029 #1030, recs on #1001 #1000).
Derek-only: #999 group gate, #1000, #1001, #1032 P cat and icon pick, #974 dish sheet OK, #980 #983 audio (uploads 11-25), #988 store video, QA on PC (#937 #940 #945 #949).

## 16:45 full roster (Derek: spin up every agent, both repos, auto-merge)
v183 live 14:24 from main 9748efdb. #1043 OWNER_KEY merged. All 14 sessions with ids are in library/README.md (routing table). New 16:44: Sync-Agent (3-hourly "Sync check" trigger), Tools-Agent (may publish on Derek's or the Coordinator's ask), QA-Planner, Monetization-Agent, Model-Agent, VFX-Agent (took #1018 #1019 from Animation-Engineer), Sound-Agent, Research-Agent (laptop Remote Control research), Device-Tester (waits on the laptop). Home test swap (#985) waits on Derek's yes.
Sync-Agent trigger trig_018P5Ci5JUykgQki7HJPeQzd (Sync check every 3 h at :53 UTC). First check 16:53 clean. Library add_repo refused in most new sessions (Derek approves per session); Coordinator commits their library files meanwhile. Waiting on Derek: OK #1029 (PR #1047) and #1030 (PR #1050), #985 swap/delete, #1000, #999, #1032 picks.

## 11-04 12:40
LIVE v184 (11:50 UTC, main 037582c5): group gate #999, dark windows, Bellhop night fix, cannon VFX, sound sheets. P v3 (Bellhop Cat, the friend's pick) is in Home test f50b3d57 as 7fc95278 (no deletes). Icon D (and the English gallery, #985) can't go through the key (400 code 26, source-language), so Creator Hub by hand. #1000 private servers left as is (closed). Gear: Derek says no code, the Roblox setting covers it (#1064 and #1062 closed). In review: #1066 crate prices server, #1069 Corner Shop server, which RAISES THE SAVE VERSION 28 to 29, so its publish needs restart_servers true.
PUBLISH HOLD (Review-Agent 11-04 13:41): once #1069 (save v29) and #1095 (stall) are on main, don't publish until UI-Engineer's Corner Shop window lands (or the prompt is confirmed harmless). That publish uses restart_servers true.
14:30: merged #1099 (Town Square flags+paths, #1082), #1107 (112 decor pictures, #1072; Tools uploads, UI wires), #1069 (Corner Shop server, save v29), #1091, #1093 (allow all Bash), #1106 (branch-cleanup; #1111 adds a 2-day guard after the dry run listed Derek's new claude/eloquent-cori-xkdoeg). #1095 stall and #1101 dishes are merging. Publish hold until the Corner Shop window lands; that publish uses restart_servers.

## Sync 11-04 14:40 (state for anyone reading)
- Live: v185 (13:21 UTC). Next publish waits on #1114 (Corner Shop window) plus #1095 (stall); it needs restart_servers true (save v29 on main since #1069).
- Store: Home test f50b3d57 = N, O, K, L _v2 plus P v3 (Bellhop Cat); the old N/O/K/L homepage thumbs are deleted. Icon D set by hand. English gallery: the package is in library/Tools-Agent/english-gallery-2026-11-04/, waiting for the person to upload it in Creator Hub.
- Keys: the OWNER_KEY repo secret (user key on group-owner 2573351) runs store-media and analytics. ROBLOX_PUBLISH_KEY publishes.
- Repo settings: .claude/settings.json allows add_repo, register_repo_root and all Bash (#1036, #1093). New sessions only.
- Branch cleanup: workflow branch-cleanup.yml (#1106). #1111 adds the 2-day guard; after it merges, a dry run, then the real delete (~816 finished branches). Review-Agent is judging the 8 never-merged old branches.
- Open feedback issues from the 11-04 live check: #1070 to #1083. In flight: UI #1097 #1103 #1104 #1105 #1108 #1109 #1114; Gameplay #1112; Model #1095 #1101; VFX #1102 #1110.
- Waiting on the person: English gallery upload, gear setting check, library-access approval in sessions, the Set 6 doc answers (#1001; the Google Doc can't be read from cloud).
- Rules today: share the work (one claim per session at a time); Derek is back, so check his claims and PRs first; sync the library every couple of PRs.
- 11-04 14:55 UI-Engineer: CI type fixes, #1117, mockup fixes (wheel, ghost, kibble), real-picture previews
MODELS 11-04 14:55 (the friend): heavy = Opus 5.5 high (UI-Engineer, Gameplay-Engineer, Review-Agent, Model-Agent: the person types /effort high in each); medium = Opus 5.5 (Animation, VFX, Design, Tools, Sound); chores = Sonnet 5.5: Sync-Agent session_01DW2uoyJXtkokNwskcPp6Q5 (hourly trigger trig_01JwgpkuG2rCmKJTNar9roXJ), QA-Planner session_01DW2uoyXQY4VLpVaTuoSH2M, Research-Agent session_01DW2uoyp8My9dQ8v2zmKf1y; Monetization-Agent moves to Sonnet after #1115 merges; Device-Tester archived. Coordinator stays medium.
- 11-04 18:40 UI-Engineer: #1176 root cause (images never loaded) #1179; #1194 #1195 #1196

## Sync 11-04 19:45 (Coordinator; usage ~90%)
- LIVE: main 418b1917 published 19:43 (no warning, restart). In: the IconArt pictures-load fix #1179, Store window #1196, no button lip #1195, compact rank card #1194 plus labels back #1231, small luck chip #1238, bowl in the left column #1219, badges inset #1220, clean reward pictures #1224, potion flasks #1229 (granted 302/302), bubbles off #1199, stock text off #1209, Upgrades tier line #1233, no "Busy Cafe" card #1235, cannon aims at pad #1222, faster arc #1175, wall art #1223 #1230, stalls to NE #1239, leaderboard medals #1226, ProcessReceipt #1207 (save v31).
- NEXT PUBLISH (trigger trig_01YAHXfx3NZU1tkZY4BBJznV, 20:11): #1217 HUD pictures (needs Tools-Agent grant), #1234 square paths (held, Review-Agent merges by hand), #1247 CI timeout, #1245 Sprinkles fx, #1248 pack cards, #1251.
- PUBLISH GOTCHA: a dispatched publish queued behind another run gets CANCELLED when a newer workflow_run joins the concurrency group. Dispatch only when nothing is in progress, then verify.
- Friend's rules today: file EVERY feedback message as an issue; publish ASAP with warn_players false; Trade stays; NO Areas button; keep the Collector timer; HUD target = Derek's mockup (library/UI-Engineer/mockups-2026-11-04).
- Open friend issues: #1180/#1181 Corner Shop v2 and Bag (#1250 server WIP, save v32), #1182 Store passes (cards #1240 #1248 hidden at id 0; friend creates passes, #1197), #1191 shop cats (Sprinkles #1244 merged; Duchess, King next), #1200 lawn nursery (spec #1202 merged), #1216 What's new (spec #1218), #1198 which circles need outlines (needs a screenshot), #1210 Store overlap (UI can't reproduce; needs friend's device or size), #1174 part 2 floating grass, #1208 crates. Potion shapes: Model-Agent can match Derek's per-potion bottle drafts (waiting on the friend's yes).
- Decided: shop cats Sprinkles (Starter, Epic), Duchess Marzipan (R$599), King Croissant (King Cat Pack R$999); packs M 5/3/2, L 10/6/6; Extra Slot R$149; store FAQ must change before the first paid cat goes on sale.

## More memory files (index added by Sync-Agent, 2026-11-06)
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
- [[cat-cafe-v03-build]]
- [[cat-cafe-v05-build]]
- [[cat-cafe-v08-night]]
- [[cat-cafe-v10-round4]]
- [[cloud-luau-testing]]
- [[concept-visuals-draft]]
- [[thread-attachments-folder]]
- [[threads-merge-own-prs]]
