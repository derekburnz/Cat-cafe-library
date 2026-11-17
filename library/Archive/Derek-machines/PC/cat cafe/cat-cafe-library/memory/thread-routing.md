---
name: thread-routing
description: Which thread gets which kind of ask (routing table for the coordinator), updated 2026-11-01 (Research-Agent added)
metadata:
  type: reference
  modified: 2026-10-27T19:50:32.954Z
---

Routing table (Derek 2026-10-27 19:49 asked for it so the coordinator knows what goes where). The same table is in /mnt/project-files/README.md; keep the two in step.

| Ask | Thread |
|---|---|
| Game design, numbers, economy, rewards, Gavin's questions, deciding what gets built next | Design-Agent |
| Server and gameplay code: Config, remotes, saves, world placement | Gameplay-Engineer |
| HUD, screens, menus, buttons, the Index display (src/client/UI) | UI-Engineer |
| 3D models: cats, outfits, props, areas, body and pose sheets, model fixes, toolkit QA | Model-Agent |
| Particles, glows, world effects (client Effects except cat motion) | VFX-Agent |
| Cat motion: breath, z's, walk, stretch, idles, pose transitions | Animation-Engineer |
| Sounds and music, audio uploads, laptop upload queue | Sound-Agent |
| Code review of a PR (docs/reviews) | Review-Agent |
| Test plans, bug report tickets, notes for friends testing | QA-Planner |
| Intro cutscene and tutorial flow (storyboards, shot lists, Tutorial button) | Tutorial-Agent |
| Studio tests on Derek's laptop (refuses thread messages, coordinator relays; can't merge) | Laptop-Tester |
| Roblox experience settings, publishing, store page, icon and thumbnails, GitHub notifications | Tools-Agent |
| Research that need not run inside a working thread (tools, mods, Roblox platform questions, comparisons); reports back to the asking thread | Research-Agent (cmsg_013qN89qm42ki2LesckytTSM6yi37Kj9dieczZfXkretq6) |
| Library sync with Gavin's project (derekburnz/Cat-cafe-library), upload requests | Sync-Agent (cmsg_013qN89qm42ki2LesckytTSMJvYW64iVRZpR9iPxjm9pRh, Sonnet, started 11-02 15:35). Guide: Research-Agent/collab-package/5-sync-agent-guide.md |
| Library layout, its README, cleanup of old files and artifacts | Planning-Manager (cmsg_013qN89qm42ki2LesckytTSMX5taDtCLoCWXWn4zDKq9Fv) |

**How to apply:** an ask that spans threads goes to the first pipeline step (design > build > review > QA). A new cat, for example, starts at Design-Agent, which hands the model to Model-Agent and the data to Gameplay-Engineer. Thread ids are in MEMORY.md "Thread names". When a new thread role appears, add it here and to the library README. Folder rules: [[project-file-folders]]. Animation vs VFX split: [[cat-cafe-animation-engineer]].
