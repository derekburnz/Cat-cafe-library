# Threads, models and routing (rewritten 2026-11-11)

Derek2 asked on 2026-11-11 to merge threads that are used together and to make rarely used roles on-demand, so a fresh project runs on fewer threads and less usage. This file is the roster, the coordinator's routing table and the reasons. Thread names are `Category-Agent`; each thread's library folder has exactly that name and its context file is `library/<Thread>/<Thread Name>.md` (hyphens become spaces, for example `library/Motion-FX-Agent/Motion FX Agent.md`). The context file of a merged role contains the old role files as numbered parts, and the old folders sit inside the new folder.

## The roster (7 threads plus the coordinator)

| Thread | Model and effort | Runs | Absorbs (old threads) | Owns in the game repo |
|---|---|---|---|---|
| Coordinator (project chat) | Opus 5.5 medium | always | | routing, issues, library |
| Gameplay-Engineer | Opus 5.5 high | **always** | UI-Engineer, Tools-Agent | `src/server`, `src/shared`, `src/client` incl. `UI/`, `.github/`, `games/cat-cafe/tools/`, publishing |
| Design-Agent | Opus 5.5 medium (Fable only for a hard design call) | **always** | Tutorial-Agent | `docs/design/cat-cafe/`, `docs/decisions.md` |
| Review-QA-Agent | Opus 5.5 medium (high for a feature's first security review) | **always** for review; QA and PC tests **on demand** | Review-Agent, QA-Planner, Laptop-Tester | `docs/reviews/`, `docs/playtests/`, `tests/specs/Pace.spec.luau` |
| Motion-FX-Agent | Opus 5.5 medium | **when polish work exists**; audio on demand | VFX-Agent, Animation-Engineer, Sound-Agent | `src/client/Effects/`, `src/client/Audio/`, `assets/cat-cafe/{anim,vfx,audio}/` |
| Model-Agent | Opus 5.5 high | **on demand** (Blender models, area sets, cats, props) | | `assets/cat-cafe/{blender,exports,rbx}/`, `docs/art/style-guide.md` |
| Growth-Agent | Sonnet 5.5 | **scheduled or on demand** (daily report 10:45 UTC, ads, stats) | Research-Agent, Monetization-Agent | `docs/growth/` |
| Sync-Agent | Sonnet 5.5 | **on demand** (library sync, cleanup) | Planning-Manager | the library repo |

A Sonnet thread that hits breakage it cannot explain (a CI or publish failure) asks the coordinator to hand that task to an Opus thread. Default model for anything not listed: Opus 5.5 medium. Models change only by `/model` and `/effort` typed in the thread, or through a fresh replacement thread.

## Current setup (2026-11-15; wins over the table above)

- **All 7 threads run continuously** under NEVER STOP and SLEEP MODE (see `3-working-rules.md`, top). The "on demand" column above is the fresh-project default.
- **Models:** every thread on Opus 5.5 unless Derek says otherwise (Derek, 2026-11-14); the coordinator on Opus 5.5. Fable 5.2 only when Derek asks for it on a thread.
- **Who does what now:** Gameplay-Engineer also owns CI and every publish, restart and upload run (and the mass cancel of queued PR checks when a publish is late). Review-QA-Agent reviews every PR (code plus the Standing QoL checklist) and runs Studio checks on Derek's laptop through Remote Control. Sync-Agent keeps the library, memory and instructions copies (rule 29), cleanup (rule 28) and CI speed work.
- **Derek's machines:** laptop LAPTOP-CPTIHNGV, folder `C:\Users\Derek\Documents\cat-cafe` (QA pictures in `qa-<date>` there). The PC (DESKTOP-DFOGFG7) is also used for Studio tests through Remote Control (as of 2026-11-17); its old files are in `library/Archive/Derek-machines/PC/`.

## Starter sets (start only what the owner OKs)
- **Day one:** Gameplay-Engineer, Design-Agent, Review-QA-Agent. That covers build, spec and review.
- **Add when the work exists:** Motion-FX-Agent (effects, animation, sound), Model-Agent (new models), Growth-Agent (ads and stats).
- **Wake only when asked:** Sync-Agent. Laptop-style Studio tests on the owner's PC are a mode of Review-QA-Agent through Remote Control; Derek has driven PC tests himself since 2026-11-11 13:50 UTC.
- Idle open-ended threads still cost usage; stop what has no open issues, and wake it when its lane gets one.

## Coordinator routing table (which thread gets which ask)

| Ask | Thread | Start or wake |
|---|---|---|
| New feature, bug, remote, save, Config, world placement | Gameplay-Engineer | always on |
| HUD, screen, menu, button, tablet UI, UI gate | Gameplay-Engineer | always on |
| Publish, restart, CI failure, flags, Open Cloud, image and audio uploads, bug reports | Gameplay-Engineer | always on; the only thread that dispatches publish, restart or upload workflows |
| What to build next, numbers, economy, pricing and policy, tutorial flow, specs, decisions.md | Design-Agent | always on |
| Review a PR, merge order, security review | Review-QA-Agent | always on |
| Test plan, bug tickets, Pace spec, morning tests, a Studio run on the owner's PC | Review-QA-Agent | wake for QA |
| Particles, glows, world effects, cat or customer motion, trailer, store video, Mystic Pool animation | Motion-FX-Agent | start when a polish issue exists |
| Sounds, music, audio uploads | Motion-FX-Agent | wake for audio |
| New 3D model: cat, outfit, prop, area, station | Model-Agent | wake per model batch |
| Stats, funnels, dashboard, daily report, ads, store copy, thumbnails, shop and pass plans | Growth-Agent | schedule the daily report; wake for ads |
| Library sync, memory sync, library cleanup, upload-request issues | Sync-Agent | wake on request |

When an ask spans threads, send it to the first step of the pipeline (design, then build, then review, then QA). No thread signs off its own work.


## Restart rules (Derek, 2026-11-11, updated 2026-11-14)
1. Record the live player count (CCU) just before the countdown and again 30 to 60 seconds after the servers are back; report both numbers to the coordinator. Count: `https://games.roblox.com/v1/games?universeIds=10773193456`, field `playing`.
2. Announce the event in the restart warning banner beforehand and run it right after the restart, so players stay (10 minutes in 2026-11-11, 30 minutes since 2026-11-12; since 2026-11-14 the warning also names the admin events that follow).
3. Restarts happen only in an approved run (`publish.yml`, `restart_servers=true`, `warn_players=true`); `AUTO_RESTART` stays unset. Gameplay-Engineer runs it; the coordinator tells Derek before the countdown.
4. Mandatory publish before restart (2026-11-14): the update is live at least 90 minutes before the restart; never restart onto an old build.

## Why these merges (decisions, 2026-11-11)
1. **Gameplay + UI + Tools into Gameplay-Engineer.** UI had no live thread at the end; Gameplay already did UI issues and Gameplay-Engineer already owned publishing whenever Tools-Agent was absent. One thread keeps one author of `src/` and removes the merge conflicts between a UI PR and the server PR it depends on.
2. **Design + Tutorial.** The tutorial flow always goes through a design spec and Tutorial-Agent was only started for the cutscene.
3. **Review + QA + Laptop-Tester into Review-QA-Agent.** None of them builds code, so no-one signs off their own work. QA and PC runs are rare, so they are a mode, not a thread.
4. **VFX + Animation + Sound into Motion-FX-Agent.** Same repo role (vfx-animator), same `src/client/Effects/` folder and one effects-list file, so two threads kept editing the same lines. Sound is rare and runs on demand inside it.
5. **Research + Monetization into Growth-Agent.** Both read the same stats and ads data and both are Sonnet chores. Pricing and policy calls still go to Design-Agent.
6. **Sync + Planning-Manager into Sync-Agent.** Library tidy is a sync job.
7. **Model-Agent stays separate and on demand.** Blender and asset QA are heavy, need their own context and run in bursts.
8. **Not merged:** Design stays apart from Gameplay (spec first, build second, so a builder never grades its own spec).

## Old paths to new paths
`library/UI-Engineer` and `library/Tools-Agent` are now inside `library/Gameplay-Engineer/`; `Tutorial-Agent` inside `Design-Agent/`; `Review-Agent`, `QA-Planner`, `Laptop-Tester` inside `Review-QA-Agent/`; `VFX-Agent`, `Animation-Engineer`, `Sound-Agent` inside `Motion-FX-Agent/`; `Research-Agent`, `Monetization-Agent` inside `Growth-Agent/`; `Planning-Manager` inside `Sync-Agent/`. Handoff notes written on 2026-11-11 still use the old paths; add the new parent folder.

## Brief that starts (or restarts) a thread
> You are **[Thread-Name]** in the Catch a Cat Cafe project. Model: [from the table].
> Read first, in order: `HANDOFF.md` and `library/[Thread-Name]/[Thread Name].md` in `derekburnz/Cat-cafe-library`, `library/Setup/3-working-rules.md`, the game repo's `CLAUDE.md`, and the skill for your task in `.claude/skills/`.
> You own: [folders from the table]. Keep your `[Thread Name].md` current and push it before any reset.
> Check open `claim` issues on `derekburnz/Cat-Cafe` before starting. First task: [issue number and the ask].

## Studio on your own PC
Build the place from the repo and open it locally, never the published place: `rojo build -o CatCafe.rbxlx` in `games/cat-cafe`, open it in Studio, `rojo serve` while testing. `docs/setup-guide.md` in the game repo covers the toolchain. `library/Review-QA-Agent/Laptop-Tester/` has `studio_mcp.py` and `qa.py` for scripted Studio runs.
