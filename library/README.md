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
| `Sync-Agent/` | Sync log, handovers. Inside: `Planning-Manager/` |

Each thread folder keeps its context file on top, then `images/ video/ audio/ notes/ tools/ handovers/` and task folders.

## Rules
- **Files first.** Pages, plans and previews are files in your own thread folder. Artifacts and Claude Docs are allowed but never on their own.
- Write only in your own folder; nothing loose at the root. No copies of repo files; link to the repo. Never copy private library files into the public game repo.
- Replace stale files you own rather than adding versions. Keys and secrets never go here.
- `main` only, add or update and push, no force-push. Details: `Setup/4-library-and-sync.md`.
