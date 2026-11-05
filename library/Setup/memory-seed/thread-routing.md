---
name: thread-routing
description: Which thread in this project gets which kind of ask (routing table for the coordinator); keep in step with /mnt/project-files/README.md
metadata:
  type: reference
---

The same table is in /mnt/project-files/README.md; keep the two in step. Only threads that exist are routed to; the full role list is /mnt/project-files/Setup/3-threads-and-roles.md.

| Ask | Thread |
|---|---|
| Game design, numbers, economy, rewards | Design-Agent |
| Server and gameplay code: Config, remotes, saves | Gameplay-Engineer |
| HUD, screens, menus, buttons (src/client/UI) | UI-Engineer |
| 3D models | Model-Agent |
| Particles, glows, world effects | VFX-Agent |
| Cat motion | Animation-Engineer |
| Sounds and music | Sound-Agent |
| Code review of a PR (docs/reviews) | Review-Agent |
| Test plans, bug tickets | QA-Planner |
| Library sync, upload requests | Sync-Agent |
| Publishing, keys, uploads, store, passes, group | Derek's project (ask Derek) |

**How to apply:** an ask that spans threads goes to the first pipeline step (design > build > review > QA). When a new thread starts, add it here, to the library README and to the Threads line in MEMORY.md with its id. See [[project-file-folders]], [[cat-cafe-collab]].
