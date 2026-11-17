# Library folders and routing (rewritten 2026-11-11)

Start at the repo root `README.md` (setup) and `HANDOFF.md` (state). The game repo `derekburnz/Cat-Cafe` is the source of truth for code, design docs, assets, reviews and playtests; this library holds what does not belong there: previews, sheets, references, handoffs and each thread's context file.

**Which thread gets which ask, the models, and why threads were merged: `Setup/2-threads-and-models.md`.**

## Start here (any new or reset thread)
1. Your folder's context file: `library/<Thread>/<Thread Name>.md`, and `HANDOFF.md` or `handovers/HANDOFF*.md` in it.
2. `Setup/3-working-rules.md`.
3. In the game repo: `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD, `docs/decisions.md`, then the skill for your task.

## Folders

| Folder | Holds |
|---|---|
| `Setup/` | Project instructions template, coordinator guide, roster and routing, working rules, library and sync rules, memory seed |
| `Coordinator/` | `Coordinator.md`, handovers, `cloud-coordinator/` notes |
| `Gameplay-Engineer/` | Code, UI and publishing work. Inside: `UI-Engineer/` (screens, mockups, UI reference) and `Tools-Agent/` (store art, group notes, Open Cloud) |
| `Design-Agent/` | Specs, concept pictures, round 3 pictures, reference. Inside: `Tutorial-Agent/` |
| `Review-QA-Agent/` | Review and QA. Inside: `Review-Agent/` (handovers), `QA-Planner/` (morning tests, bug reports, world scans, scripts) and `Laptop-Tester/` (`studio_mcp.py`, `qa.py`, test runs, video) |
| `Motion-FX-Agent/` | Polish work. Inside: `VFX-Agent/`, `Animation-Engineer/` (motion previews, trailer, store video, home video v2 in `video/`) and `Sound-Agent/` (audio, music drafts) |
| `Model-Agent/` | Cat body, pose and mouth sheets, themed cats, area sets, props, icons and badges, Blender scripts |
| `Growth-Agent/` | Growth work. Inside: `Research-Agent/` (dashboard, funnels, thumbnails, ads campaign 2, event, research) and `Monetization-Agent/` (ads, shop and pass plans) |
| `Sync-Agent/` | Sync log, handovers, today's merges and the Sunday launch checklist. Inside: `Planning-Manager/` |
| `PC/` | Full copy of the retired PC's project folder (2026-11-14): QA pictures, ads, dev place files, videos |
| `Laptop/` | Laptop QA pictures (`qa-2026-11-14/`) |

Each thread folder keeps its context file on top, then `images/ video/ audio/ notes/ tools/ handovers/` and task folders.

## Task folders added 2026-11-14 and 2026-11-15 (index, Sync-Agent)

Dated task folders made in the last two days, by thread. Each name says the task and the day; open the folder for the files. `PC/` is the retired PC's full copy (2026-11-14) and `Laptop/` holds the laptop QA pictures.

| Thread | Folders |
|---|---|
| `Design-Agent/` | `admin-wheel-2026-11-14`, `afk-tile-2026-11-14`, `auto-bowl-2026-11-14`, `booth-week-2026-11-15`, `cafe-pass-2026-11-14`, `cats-menu-2026-11-14`, `console-2026-11-14`, `decor-index-2026-11-14`, `decor-tabs-2026-11-14`, `dropoff-2026-11-15`, `for-derek-2026-11-14`, `harvest-hollow-2026-11-14`, `loading-screen-2026-11-14`, `mailbox-2026-11-14`, `milestones-arrows-2026-11-15`, `money-card-2026-11-15`, `secret-per-area-2026-11-14`, `secret-trait-odds-2026-11-14`, `spawn-popups-2026-11-14`, `store-deal-tab-2026-11-14`, `store-info-2026-11-14`, `store-pack-hero-2026-11-14`, `todays-deal-2026-11-14`, `touch-catch-2026-11-14` |
| `Gameplay-Engineer/` | `starter-suggest-2026-11-14`, `vip-tag-2026-11-14` |
| `Growth-Agent/` | `admin-events-2026-11-14`, `ads-2026-11-14`, `copy-2026-11-14`, `funnel-2026-11-15`, `group-post-2026-11-14`, `half-price-2026-11-15`, `harvest-2026-11-25`, `launch-2026-11-15`, `restart-2026-11-15-0100`, `store-copy-2026-11-14`, `telemetry-2026-11-15`, `thumbnails-2026-11-14`, `tier-ladder-2026-11-15`, `touch-leave-2026-11-14`, `weekend-2026-11-14` |
| `Laptop/` | `qa-2026-11-14` |
| `Model-Agent/` | `ads-2026-11-14`, `ads-2026-11-14b`, `areas-update-poster-2026-11-15`, `dragon-keep-2026-11-15`, `group-post-2026-11-14`, `harvest-week-2026-11-25`, `home-thumbs-2026-11-14`, `icons-countdown-2026-11`, `late-station-icons-2026-11-15`, `secret-cats-ten-2026-11-14`, `secrets-event-2026-11-21`, `starter-bundle-cat-2026-11-14`, `ticket-booth-2026-11-15`, `update-posters-2026-11-15` |
| `Motion-FX-Agent/` | `for-derek-2026-11-14` |
| `PC/` | `qa-2026-11-14` |
| `Review-QA-Agent/` | `2026-11-14`, `laptop-qa-2026-11-14` |

## Rules
- **Files first.** Pages, plans and previews are files in your own thread folder. Artifacts and Claude Docs are allowed but never on their own.
- Write only in your own folder; nothing loose at the root. No copies of repo files; link to the repo. Never copy private library files into the public game repo.
- Replace stale files you own rather than adding versions. Keys and secrets never go here.
- `main` only, add or update and push, no force-push. Details: `Setup/4-library-and-sync.md`.
