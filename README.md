# Catch a Cat Cafe: library and memory

Shared library for the Roblox game **Catch a Cat Cafe** (game repo: `derekburnz/Cat-Cafe`). Branch `main` only.

**New project? Read [library/START-HERE-new-project.md](library/START-HERE-new-project.md) first.** It is the one handoff file: what the game is, Derek's rules, the 7 roles, where memory, instructions and scheduled jobs live, what to set up and what waits on Derek.

**Latest backup 2026-11-20 17:20 UTC (Sync-Agent):** memory word for word in `memory/project-memory.md` plus `memory/files-2026-11-20/` (all 187 topic files), project instructions unchanged in `memory/project-instructions.md`, every thread context md has a "State 2026-11-20" block on top with the current thread ids and open work, and all new project-files folders up to Nov 20 are copied (superseded video drafts skipped).

| Path | Holds |
|---|---|
| `library/START-HERE-new-project.md` | The handoff for the next coordinator (entry point) |
| `memory/project-instructions.md` | Project instructions word for word (paste into the Project) |
| `memory/project-memory.md` | Full project memory word for word (index plus every topic file) |
| `memory/files-2026-11-20/` | Every current topic file of project memory, word for word (Nov 20) |
| `memory/MEMORY.md`, `memory/files-2026-11-15/` | Older shared memory index and previous generation of topic files |
| `library/Coordinator/` | Coordinator notes, `scheduled-tasks-2026-11-17.md` (every timed job), `setup-2026-11-17/` |
| `library/Setup/` | Working rules, roster and routing, library rules, instruction templates, memory seed |
| `library/<Thread>/` | One folder per role (Gameplay-Engineer, Design-Agent, Review-QA-Agent, Motion-FX-Agent, Model-Agent, Growth-Agent, Sync-Agent, plus Research-Agent notes; `library/Motion-FX/` holds Motion-FX page video and story clip tools). Context md on top (`Gameplay Engineer.md`, `Design Agent.md`, ...), then live notes, task folders and pictures. Each folder has an `archive/` with superseded versions. Old merged roles sit inside as subfolders |
| `library/Derek-uploads/`, `library/Uploads/` | Files Derek uploaded |
| `library/Archive/` | Retired entry files (2026-11-11 HANDOFF and START-HERE), the old PC and Laptop folder copies |

Library rules: add or update your own folder, secret scan, never force-push, files under 95 MB. See `library/Setup/4-library-and-sync.md`.
