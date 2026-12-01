# Catch a Cat Cafe: library and rebuild guide

> **START HERE: [HANDOFF-2026-12-01.md](HANDOFF-2026-12-01.md).** Derek is moving the project to a new account (Dec 1 2026). The handoff explains the whole setup, the live state and the steps to recreate the project. Where it and this README differ, the handoff wins.

This repo, `derekburnz/Cat-cafe-library`, is the memory and handoff for the Roblox game **Catch a Cat Cafe**. The game code is `derekburnz/Cat-Cafe` (public, the source of truth; its `CLAUDE.md` holds the studio rules). The library has one branch, `main`.

**Last full sync: 2026-12-01 16:00 UTC, before Derek moved the project to a new account.**

## If you are the coordinator of a new project, do this
Derek attaches both repos and says "go through the README of the library repo". Then:

1. **Project instructions.** Paste `memory/project-instructions.md` into the Project instructions, word for word. Ask Derek to save it if you can't.
2. **Project memory.** Copy `memory/project-memory.md` into memory as `MEMORY.md`, word for word. Copy every file in `memory/files-2026-12-01/` into memory as its own topic file, word for word.
3. **Shared folder.** Copy each `library/<Thread>/` folder to `/mnt/project-files/<Thread>/` (`cp -rn`; skip `library/Archive/`). Scheduled read prompts and handoffs use those paths. Also copy `library/Motion-FX-Agent/video-tools/` to `/mnt/project-files/Motion-FX/`, because memory points there for the video cut scripts.
4. **Threads.** Create the 7 role threads below with Derek's OK. That is his top rule 1: no new threads unless he says so, and a rebuild is his ask. Use exactly these names. Tell each thread to read its context file first (its top "State 2026-11-21" section wins), then `library/Setup/3-working-rules.md`. Run every thread on Opus 5.5 unless Derek says otherwise.
5. **Scheduled tasks.** Recreate the ones in `library/Coordinator/scheduled-tasks-2026-11-21.md` that have not fired yet, plus your own idle check every 20 minutes.
6. **Studio.** Restart the PC Remote Control for Sync-Agent: device DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\games\catch a cat cafe`.
7. **Tell Derek** in one short message what is rebuilt and what waits on him.

## The 7 threads
| Thread | Read first | Owns |
|---|---|---|
| Gameplay-Engineer | `library/Gameplay-Engineer/handoff-2026-11-21/README.md`, then `Gameplay Engineer.md` | All Luau code and UI wiring, CI, LiveFlags switch flips (flags.yml), publish and restart workflows, the 1 AM restart. Helper scripts are in `handoff-2026-11-21/scripts/` |
| Design-Agent | `library/Design-Agent/Design Agent.md` | Specs, economy, tutorial, UI looks (`src/client/UI/`), `docs/design`, `docs/decisions.md` |
| Review-QA-Agent | `library/Review-QA-Agent/Review QA Agent.md` | Reviews every PR at its head and arms auto-merge when it passes |
| Motion-FX-Agent | `library/Motion-FX-Agent/Motion FX Agent.md` | Effects, animation and sound (`src/client/Effects`, `src/client/Audio`), video tools (`library/Motion-FX-Agent/video-tools/`) |
| Model-Agent | `library/Model-Agent/Model Agent.md` | Blender models, areas, cats, icons, store pictures, event art |
| Growth-Agent | `library/Growth-Agent/handoff-2026-11-21/README.md`, then `Growth Agent.md` | Stats, funnels, benchmark and go/no-go reads, store copy, icon, event cards, Buffer social posts |
| Sync-Agent | `library/Sync-Agent/Sync Agent.md` | All PC Studio tests and recordings through Remote Control, this library and memory sync |

Thread ids from the old project are dead. Use `list_threads`.

## Top rules (full text in `memory/project-instructions.md`)
1. No new threads unless Derek says so in his own words.
2. Never stop. Always work through open issues and PRs. If stuck, park it with the coordinator in one line and take another issue. Never wait for Derek.
3. Publish silently and never restart servers unless Derek says so.
4. A switch goes on the same hour its PR publishes. Off switches stay for rollback.
5. Auto merge every PR once Review-QA passes it.
6. Every tutorial change ships behind an off switch. Players tap every step themselves: dim plus arrow, and no menu ever opens by itself.

For Derek: answer first in plain short words, with no emojis, no dashes and no Oxford commas. Don't use decision cards in project chat. Never type passwords. Call the second collaborator only "friend". Derek is in Toronto (ET).

## Old state (2026-11-21 00:50 UTC, history only; the live state is in HANDOFF-2026-12-01.md section 7)
- **Board clear.** There are no open PRs or issues in `derekburnz/Cat-Cafe`.
- **Benchmark start:** Nov 20 22:39:07 UTC (5:39 PM ET), the parkCatchNormal publish, stamped after Derek passed the tutorial on his phone and iPad. The sheet is `library/Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md`. Leave 13:33 to 14:33 UTC Nov 20 out of both sides.
- **Read schedule:** +24 h (Nov 22 00:45 UTC), +2 d D1 (Nov 23 14:30), +3 d (Nov 24 00:00), +8 d D7 (Nov 30 15:00).
- **Go/no-go: Mon Nov 30** (16:00 UTC read). Keep going if D1 is 6% or more and playtime is 12 min or more. Stop if D1 is under 4% and playtime under 9 min. In between, run one more two week round only if both moved at least halfway.
- **Last restart:** Nov 21 01:28:03 UTC (restart-servers run 44849268408, 10 min warning). Every server is on main 8eb118371. No restart is pending.
- **Final Studio checks done** (Derek checked them himself, Nov 21 01:17 UTC): tip card X #5630, cat names above the gem #5636, Mystic Pool pad skip #5629, Christmas-only poster #5632.
- **Home recommendations are the lifeline**, because they are the only way the game runs without losing money on ads. The earliest retry is Dec 1 to 7. The levers are tap rate, the first minute, the icon and pictures. Live icon: Moonstag on orange, asset 86982971395403.
- **New start is live** (Alleyway start, one tap coins-only Rank Up, Picnic Party, Tier 3 at 25,000). Details are in memory `MEMORY.md` under NEW START.
- **Switches off on purpose:** adventCalendar (until Nov 29), bowlOptionsList, nightLine, autoRankUp, harvestHollow (vaulted), catchFirst, firstFlightDirect, nightCatch, rally, parkFirstCalm, cherryGrove (Grove PR #5339 merged behind an off switch; spring event, never switch on without Derek).
- **Christmas, Nov 29 to Dec 1:**
  1. Christmas cats go into DragonKeep.eventCat before Dec 1.
  2. On Sun Nov 29, turn on christmasEvent and adventCalendar. The calendar needs one restart, which Derek must OK.
  3. The event runs Dec 1 to Jan 3 (Snowglobe Village). Advent doors open from Dec 1 20:00 UTC (24 doors, four limited cats).
  4. Event cards are made by hand in Creator Hub.
  The spec is `library/Design-Agent/christmas-2026-12-12/advent-calendar-spec.md`, and the build facts are in memory `advent-calendar-build.md`.
- **Social:** the weekend story posts are queued in Buffer itself (story 3 Sat Nov 21 11 AM ET, story 1 Sun Nov 22 11 AM ET). Buffer only pushes on Derek's say.
- **Never recreate** the old "Harvest Hollow on Nov 25" task (vaulted).

## Secrets (names and places only; values are never written anywhere)
- **GitHub Actions secrets** on `derekburnz/Cat-Cafe` (Settings > Secrets and variables > Actions):
  - `ROBLOX_PUBLISH_KEY`: Open Cloud key for publish, flags, restart and uploads.
  - `ROBLOX_GROUP_KEY`: group-owned uploads.
  - `OWNER_KEY`: used by the workflows that need owner access.
- **Repo variables:** `AUTO_PUBLISH` (true: main publishes itself) and `AUTO_RESTART`.
- **Derek holds himself:** the Roblox, Creator Hub, Buffer and social logins, and the ad account. Threads use his browser sessions through the browser tools and never type passwords or codes.
- **Roblox ids** (not secret): place 119569792798199, universe 10773193456, group Creampuff Games 107520049. Uploads must be group-owned.

## What is where
| Path | Holds |
|---|---|
| `memory/project-instructions.md` | Project instructions word for word (Nov 21) |
| `memory/project-memory.md` | Project memory index (`MEMORY.md`) word for word (Dec 1) |
| `memory/files-2026-12-01/` | Every memory topic file word for word (Dec 1) |
| `memory/archive/` | Older memory generations and loose old notes, for history only |
| `library/Coordinator/scheduled-tasks-2026-11-21.md` | Every scheduled task with its time and prompt word for word |
| `library/Coordinator/final-2026-11-21/` | Instructions copy from the old project's settings |
| `library/<Thread>/` | Each thread's context md, handoff, notes, specs, pictures, reads |
| `library/Setup/` | Working rules, roster and routing, library rules, instruction templates |
| `library/Derek-uploads/` | Files Derek uploaded (`hearth/` holds chat uploads by id) |
| `library/Archive/` | Retired entry files (old START-HERE and coordinator guides; this README replaces them). The old copies of Derek's PC and laptop folders were deleted Nov 21; recover them from git history if ever needed |

Each thread folder holds its context md on top, then its wrap-up handoff (where it has one), dated task folders (`<topic>-YYYY-MM-DD/`), older merged roles as subfolders and an `archive/` with superseded versions.

Library rules: write only your own folder, run a secret scan before each push, never force-push, and keep files under 95 MB. Superseded video drafts are not in the library; the finals are. See `library/Setup/4-library-and-sync.md`.
