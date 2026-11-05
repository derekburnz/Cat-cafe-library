# Cat Cafe project library (the friend's project)

The GitHub repo `derekburnz/Cat-Cafe` is the source of truth for code, design docs, assets, reviews and playtests. This library holds only what doesn't belong in the repo: previews, sheets to pick from, references and handoffs. This file is also the routing guide for which thread gets which ask.

## Where to send what

Only threads that exist are listed. Add a row when the coordinator starts a thread.

| Ask | Thread |
|---|---|
| Game design, numbers, economy, rewards | Design-Agent |
| Server and gameplay code: Config, remotes, saves, world placement | Gameplay-Engineer |
| HUD, screens, menus, buttons | UI-Engineer |
| 3D models: cats, outfits, props, areas | Model-Agent |
| Particles, glows and world effects | VFX-Agent |
| Cat motion: breathing, walking, idles, poses | Animation-Engineer |
| Sounds and music | Sound-Agent |
| Code review of a pull request | Review-Agent |
| Test plans, bug tickets, playtest notes | QA-Planner |
| Shop, passes, key stats | Monetization-Agent |
| Research that doesn't need a working thread | Research-Agent |
| Studio tests on my PC | Device-Tester |
| The library sync with Derek's project, upload requests | Sync-Agent |
| Publishing, keys, uploads, store page, passes, the Roblox group | Derek's project (ask Derek) |

When an ask spans threads, send it to the first step of the pipeline: design, then build, then review, then QA.

## Folders

| Folder | Holds |
|---|---|
| `Setup/` | The collaborator package: how this project is set up. Every thread reads `Setup/4-working-rules.md`. |
| `Derek/` | Derek's project, imported by each sync: `Derek/library/<Thread>/` and `Derek/memory/` (start at `MEMORY.md`). Read only; each sync replaces it. |
| `Sync-Agent/` | The sync script. |
| `<Thread-Name>/` | Each thread's own files, named exactly like the thread. A thread gets a folder once it has files. |
| `uploads/` | Files the friend uploads, by id. Leave them in place, since threads read them by path. |

## Rules

- **Files first.** Pages, plans and previews are files (`.md`, `.html`, `.png`, `.mp4`) in your own thread folder. Update the file rather than making a new one.
- **Artifacts are allowed, never on their own.** An artifact or Claude Doc can present the work, but its content also lives as a file in your folder, since only this library syncs to Derek's project.
- **Nothing loose at the root** except this README.
- **No copies of repo files.** Link to the repo instead.
- **Clean up after yourself.** The owning thread deletes or replaces its files when they go stale. Move files to delete into `_to-delete/` and ask the friend once. The sync skips that folder.
- **Everything here except `_to-delete/` and `Derek/` goes to Derek's project** with each daily sync. No secrets, ever.
