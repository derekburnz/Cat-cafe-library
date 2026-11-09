# Roblox Dev project library

The GitHub repo `derekburnz/Cat-Cafe` is the source of truth for code, design docs, assets, reviews and playtests. This library holds only what doesn't belong in the repo: previews, sheets for Derek to pick from, references and handoffs. This file is also the routing guide for which thread gets which ask.

## Where to send what

| Ask | Thread |
|---|---|
| Game design, numbers, economy, rewards, the friend's questions, deciding what gets built next | Design-Agent |
| Server and gameplay code: Config, remotes, saves, world placement | Gameplay-Engineer |
| HUD, screens, menus, buttons, the Index display | UI-Engineer |
| 3D models: cats, outfits, props, areas, body and pose sheets, model fixes | Model-Agent |
| Particles, glows and world effects (anything in client Effects except cat motion) | VFX-Agent |
| Cat motion: breathing, z's, walking, stretching, idles, pose changes | Animation-Engineer |
| Sounds and music, audio uploads | Sound-Agent |
| Code review of a PR | Review-Agent |
| Test plans, bug report tickets, notes for friends testing | QA-Planner |
| Intro cutscene and tutorial flow (storyboards, shot lists, the Tutorial button) | Tutorial-Agent |
| Testing in Studio on Derek's PC (relayed by the coordinator; it can't merge). Moving from the laptop to the desktop, see `Tools-Agent/desktop-tester-setup.md` | Laptop-Tester |
| Roblox experience settings, publishing each merge, Open Cloud (analytics, bug reports, image uploads), CI and GitHub settings, store page, icon and thumbnails, going public and the group | Tools-Agent |
| Key stats, ad benchmarks and the ad test, shop and pass plans, trends | Monetization-Agent |
| Research that doesn't need to happen inside a working thread: tools, mods, Roblox platform questions, comparisons. It reports back to the thread that asked | Research-Agent |
| The library sync with the friend's project and upload requests in the private repo `derekburnz/Cat-cafe-library` | Sync-Agent (Research-Agent until it starts) |
| This library, this README, cleaning up old files and artifacts | Planning-Manager |

When an ask spans threads, send it to the first step of the pipeline (design, then build, then review, then QA). For example, a new cat starts with Design-Agent, which hands the model to Model-Agent and the data to Gameplay-Engineer.

## Folders

| Folder | Holds |
|---|---|
| `Design-Agent/` | Round 3 pictures for the friend's questions, the friend's concept references |
| `Model-Agent/` | Current cat body, pose and mouth sheets, `themed-cats/`, `area-drafts/`, `toolkit-qa/`, `wip/` Blender scripts |
| `UI-Engineer/` | `ui-plan.md` and its HUD layout drawing, Derek's 24 UI reference screenshots (its README maps them to uploads), button tiles |
| `Animation-Engineer/` | Cat motion previews (breath, stretch, walk, paws) |
| `VFX-Agent/` | `effect-drafts.html` (today vs draft for each effect; open it in a browser), previews |
| `Tutorial-Agent/` | Intro cutscene spec, storyboard page, doc texts |
| `Sound-Agent/` | Previews of the current sound batch, audio test cases |
| `QA-Planner/` | Bug report list, the friends alpha tester note, the fixing-phase plan, world scan results and scripts |
| `Laptop-Tester/` | `studio_mcp.py` and `qa.py` for Studio runs on the laptop |
| `Tools-Agent/` | Icon, thumbnails, store description draft, `cat-cafe-comps/`, `store-pictures-2026-10-28/`, the desktop tester checklist, the going-public plan, the like and favourite check |
| `Monetization-Agent/` | Key stats plan, shop and pass plan, the under-16 unlock notes |
| `Research-Agent/` | Research write-ups, such as `claude-mods-2026-11-01.md`, and `collab-package/` (the setup package for the friend's project, with the sync script) |
| `Friend/` | The friend's project, imported by each sync once that project pushes: `Friend/library/<Thread>/` and `Friend/memory/`. Read only, since each sync replaces it. |
| `Planning-Manager/` | Offline copy of the retired Three Game Sketches page (game 2 ideas) |
| `Coordinator/` | The coordinator's context file, handovers, `cloud-coordinator/` notes and `old-project-uploads/` (Derek's first project's uploads by id; `6ece5e83-...` is the plan doc) |
| `Setup/` | How to set up a Project; old setups in `Setup/archive/` |
| `<Thread>/old-project-2026-11-09/` | Superseded skill and context files from Derek's first project, merged into each `<Thread Name>.md` |

Gameplay-Engineer and Review-Agent work only in the repo, so they have no folder.

## Rules

- Artifacts and Claude Docs are allowed again (Derek, 2026-11-02 19:05), but never on their own: every important page, plan or preview is also a file (`.md`, `.html`, `.png`, `.mp4`) in your own thread folder, because only this library syncs to the private repo for the friend's project. Update the file when you update the artifact.
- Each thread keeps its files in a folder named exactly like the thread. A new thread gets a folder only once it has files.
- Nothing loose at the root except this README. Each thread's context file is `<Thread>/<Thread Name>.md`.
- Don't copy repo files here. Link to the repo instead.
- The owning thread deletes or replaces its files when they go stale.
- Everything here except `_to-delete/` and `Friend/`, plus project memory, is copied once a day to the private repo `derekburnz/Cat-cafe-library` for the friend's project. No secrets in any file.

Updated 2026-10-27 by Planning-Manager. Research-Agent rows added 2026-11-01, Sync-Agent and Friend/ rows 2026-11-02; Tools-Agent and Monetization-Agent rows refreshed 2026-11-01 by Tools-Agent.
