# START HERE: handoff for the next project's coordinator (written 2026-11-17 12:05 UTC)

## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- Every role file below starts with its own "State 2026-11-20" block: give each new thread that block as its open work.

You are the coordinator of a fresh Claude Project for **Catch a Cat Cafe**, a live Roblox game led by Derek (GitHub `derekburnz`). Derek attached two repos: `derekburnz/Cat-Cafe` (the game, public, source of truth) and `derekburnz/Cat-cafe-library` (this repo: library, memory, setup). He sends this file and says "read this". Do the steps in "Do this first" in order. Everything below was written by Sync-Agent from the old project, which Derek deleted after this handover (new account, fresh context).

## What the project is
- **Catch a Cat Cafe**: a Roblox cat-catching and cafe-building game (place 119569792798199, universe 10773193456). Original IP, young audience, no dark patterns. Code in Luau, synced with Rojo; the game repo's `CLAUDE.md` holds the studio rules and where files live. Derek knows networking and Linux, not Luau or Roblox Studio: explain Roblox concepts the first time.
- Main publishes itself after every passing merge (`AUTO_PUBLISH` true): silent publishes to new servers only, never a forced restart. Restarts happen only at scheduled update times, started by Derek (via Gameplay-Engineer's restart workflow).
- Features ship dark behind LiveFlags switches (`flags` workflow `set`/`show`), switched on at 12:05 UTC slots one per UTC day.

## Derek: how to talk to him
- He is impatient. Answer first, shortest plain words, full sentences. No emojis, no em or en dashes, no Oxford commas. **No decision cards in project chat**: ask as plain text (question, options, recommended pick) and relay his typed answer. Never name the friend collaborator in the public repo; say "friend". No secrets in chat or repos.
- "Waiting on me" items: what he must do, options, recommended pick, with a picture when a picture helps. When he asks what waits on him, send a numbered list plus ONE png.
- Every post that says "here is" a picture or video must carry the file attached (verified first).
- **Standing rules from Derek** (full text in `memory/project-instructions.md`, which is the project instructions word for word):
  - ALWAYS CONTINUE / NEVER STOP: every thread always works issues and PRs; stuck on anything (Derek, Studio, the PC, a build, review) = park it in one line with the coordinator and take another open unclaimed issue or PR in any lane. Never wait for Derek. The coordinator runs a self-rescheduling 20-minute idle check and pushes every idle thread.
  - SLEEP MODE: when he says he is going to sleep, all threads keep working; he approves all recommendations; make assumptions.
  - AUTO-MERGE standing OK: arm auto-merge (merge commit) on every needed PR once Review-QA passes it, without asking. Library PRs always auto-merge (merge them directly; GitHub auto-merge is not enabled on the library repo).
  - No new threads unless Derek says so in his own words. All 7 role threads exist in the old project; you recreate them (below).
  - Restarts: never restart onto an old build; every restart is followed by admin events and announced in the warning banner; record CCU (games.roblox.com/v1/games?universeIds=10773193456, field `playing`) just before and 30 to 60 s after.
  - Update release process: @everyone group post per update, confirm each update actually went live (publish green, new place version, PRs in, switches on), never delay a scheduled restart, from 10 min after an update push Notify Me for the next one. Hourglass countdown icons are OFF (Derek 2026-11-15).
  - Badges: only the 5 free badges a day, never pay. NEVER use the wooden crate with the gold cat coin picture. Secret cats show only as a dark shape outside the game (Phoenix, Moonstag and Excalipurr may be shown in colour as teasers). Never the word "free" in ads. Derek handles ad budgets, group posts under his own Roblox account need his OK, and Stall or Store Buy clicks need his own OK.
  - Menus are old cocoa brown (MenuFamily tokens), no violet. Mouse Dash replaced Circle Streak. Player toys in the Ticket Booth were removed: never rebuild them.

## The 7 roles (create them yourself, with Derek's OK of the roster)
All run on **Opus 5.5** unless Derek says otherwise (the coordinator too). Each reads its own context md first, then `library/Setup/3-working-rules.md`. Thread names are exactly these. Each thread folder also has its live notes and pictures.

| Thread | First file to read | Owns |
|---|---|---|
| Gameplay-Engineer | `library/Gameplay-Engineer/Gameplay Engineer.md` | all Luau code, UI, CI, every publish/restart/upload workflow, flags switch-ons |
| Design-Agent | `library/Design-Agent/Design Agent.md` | specs, economy, pricing, tutorial, `docs/design`, `docs/decisions.md` |
| Review-QA-Agent | `library/Review-QA-Agent/Review QA Agent.md` | reviews every PR (code plus the 5-point QoL checklist), SAME_CODE rechecks, test plans |
| Motion-FX-Agent | `library/Motion-FX-Agent/Motion FX Agent.md` | effects, animation, sound (`src/client/Effects`, `src/client/Audio`) |
| Model-Agent | `library/Model-Agent/Model Agent.md` | Blender models, area sets, cats, store pictures, icons, ads art |
| Growth-Agent | `library/Growth-Agent/Growth Agent.md` | stats, daily report, ads reads, store copy, group posts, descriptions |
| Sync-Agent | `library/Sync-Agent/Sync Agent.md` (top section "State 2026-11-17") | library and memory sync, CI health, arming PRs, PC Studio tests through Remote Control |

Routing table and reasons: `library/Setup/2-threads-and-models.md`. Each new thread: tell it to read its md, then give it the open items listed in that md ("Open work" or "Handover" section). The old thread ids in those files are dead; use `list_threads`.

## Where things live
- **Project instructions**: `memory/project-instructions.md` (word for word; paste into the new Project's instructions box; the same text is at `library/Coordinator/setup-2026-11-17/project-instructions-current.txt`). Older template: `library/Setup/0-project-instructions.txt`.
- **Memory**: `memory/project-memory.md` is the full word for word project memory (MEMORY.md index first, then every topic file under its own `## file.md` heading; 120+ topics). Seed the new project's memory from it, split into one file per subject, keeping the index lines. `memory/MEMORY.md` is the older shared index, `memory/files-2026-11-15/` the previous generation of topic files.
- **Scheduled jobs**: `library/Coordinator/scheduled-tasks-2026-11-17.md`: every timed job across the threads with UTC time, owner, action and reminder text. Recreate them (send_later or scheduled tasks) in the new project. `library/Coordinator/setup-2026-11-17/coordinator-handover-2026-11-17.md` is the coordinator's own list.
- **Coordinator notes**: `library/Coordinator/Coordinator.md`, working rules `library/Setup/3-working-rules.md`, guides `library/Setup/1-coordinator-guide.md` and `4-library-and-sync.md`.
- **Pictures and files**: each thread's `library/<Thread>/` folder; the shared folder `/mnt/project-files/<Thread>/` mirrors it (Sync copies both ways, newer file wins; project files are ~2 GB, so never search the whole tree). `library/Archive/` holds retired entry files, the old PC folder copy and the old Laptop pictures.
- **Game repo**: `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, `docs/design/cat-cafe/gdd.md`, `docs/decisions.md`. Open work is GitHub issues (area labels from `.github/labels.json`, `claim` when taken, `needs-derek` when it waits on him). Branches `claude/<topic>`, one PR per feature with a test plan; mark ready and arm only after Review-QA passes the exact head. Open PRs depend on the game repo branches: never delete game-repo branches.
- **Secrets**: only repo secrets or environment variables (Open Cloud publish key, `OWNER_KEY` through Actions only, group key). Never in files or chat.

## Do this first (in order)
1. Read this file, `memory/project-instructions.md`, `library/Setup/3-working-rules.md`, `library/Coordinator/scheduled-tasks-2026-11-17.md`, then in the game repo `CLAUDE.md` and the newest part of `docs/decisions.md`. List open issues labelled `claim` and `needs-derek`, and open PRs.
2. Ask Derek in plain text, one message: is it OK to start the 7 role threads on Opus 5.5 (recommended), and which PC or laptop is up for Studio tests. Do not start threads he did not ask for.
3. Paste the project instructions from `memory/project-instructions.md` into the Project; build the new memory from `memory/project-memory.md`.
4. Copy each `library/<Thread>/` into `/mnt/project-files/<Thread>/` (ask before deleting anything already there).
5. Start the 7 threads; each reads its md. Message each with its open items. Immediately list_threads and push every idle thread; create the 20-minute idle check (send_later "Push idle threads") and the scheduled jobs.
6. First thing on every handoff after that: list_threads and push idle threads.

## Timed jobs: today and next days (all UTC; full table with prompt text in `scheduled-tasks-2026-11-17.md`)
- **Tue Nov 17**: 12:05 rankUpRightAway on (GE, after Growth's 12:00 read); 14:00 storeRework on; 18:00 and 19:00 publish checks; 19:55 Growth confirms live and posts the @everyone group copy (`library/Growth-Agent/copy-2026-11-16/better-on-every-device-drop-in-copy.md`); 20:00 **Better on Every Device restart** (Derek starts it), admin events after it, CCU before and after. Any FPS-driven cut must merge before about 18:00 UTC.
- **Wed Nov 18**: 12:05 cafeGrows on; 13:00 Harvest Hollow fold (stack #4382, #4397, #4401, #4420, #4428, #4433, #4435, #4439 as one merge, save version 51, plan in memory `harvest-hollow-merge-plan` and on issue #4251); live by 18:30; restart about 19:49 to 20:00; palDay (Pal Day #4913) on right after that restart.
- **Thu Nov 19**: about 06:00 arm #4763 (tables spread) and tell Growth the minute; 12:05 parkRingEarly on. **Fri Nov 20** 12:05 tier3Path on. **Sat Nov 21** 12:05 parkGateTrail and parkTrailBack on. Ads reads Nov 17 and Nov 20. Harvest Hollow runs Nov 25 to Dec 6.
- fxAfterLoad (#5069, #5071, off by default): Sync's phone on vs off Studio read PASSED 2026-11-17 (loading screen gone 8.16 to 7.80 s, #5073 in main fixes the RANK UP glow), so it can be switched on: GE turns it on, tell Growth the minute, close #5068. Details `library/Coordinator/handover-results-2026-11-17.md`.
- **Open bug, issue #5074** (game repo): the first bait cutscene did not play and the camera stayed Scriptable and frozen 20+ s after Tame (same with fxAfterLoad off; may be a Debug baitReady artifact). Check on a real first bait; assign to Gameplay-Engineer with Motion-FX.
- #5070 (parallel pass lookups) PASSED: join to CafeService loaded 8,130 to 3,077 ms; an account that owns a pass is still needed to test owned-pass reads.
- Daily: analytics workflow at 10:17 UTC; Sync library sync and memory rebuild.

## What waits on Derek
- Upload the 5 Detail Page pictures, remove 2 old images, keep the video (`library/Model-Agent/detail-page-2026-11-16/`).
- Controller test #4224 and #2871 (gamepad), and wake the PC screen (display asleep since 02:20 UTC Nov 17) so Studio picture checks can run: #5024 look, #5042 vents and grout, #5041 phone strip, #5052 and #5053 looks, Store Winter Pack clip, fxOneAdded bunting and glint.
- areaOnly (#5027) 2-player Studio test (needs Test > Clients and Servers clicks), any time after the Wed restart, low priority. A real rejoin test, an account that owns a pass to test #5070 reads, Stall Buy click, pumpkin_spice emitter retest, Cat Storm puff.
- Badge sort on the Roblox page if under his account; ad budgets; posts under his own Roblox account.

## Traps
- GitHub MCP tools drop out and must be reloaded with ToolSearch (`select:mcp__github__...`). A clean PR refuses arming: merge directly with the full 40-character head SHA. Required checks stuck "expected": turn auto-merge off and on. Check the base is main. Never force-push; merge main in to fix conflicts.
- Run StyLua from `games/cat-cafe` only (the repo root reformats the vendored ProfileStore). `UI/init.luau` and `Audio/init.luau` are at the 200-local limit: require inside a function.
- Studio PC tests (Remote Control on DESKTOP-DFOGFG7, folder `Downloads\catch a cat cafe`) run as data checks while the 3D view is black; frame time is capped at 16.7 ms there, so read numbers as relative. Results sit on the PC under `qa-2026-11-15\`, not in this repo.
- Library: `main` only, no per-project branches, never force-push, files under 95 MB, secret scan before every push (`ghp_`, `github_pat_`, `sk-ant-`, `AKIA`, `BEGIN ... PRIVATE KEY`). Details `library/Setup/4-library-and-sync.md`.
