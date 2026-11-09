# Cat Cafe project library (both projects, updated 2026-11-05, paths fixed 2026-11-09)

The GitHub repo `derekburnz/Cat-Cafe` is the source of truth for code, design docs, assets, reviews and playtests. This library holds what doesn't belong in the repo: previews, sheets to pick from, references, hand-offs and each thread's context file. It is shared by Derek's project and the friend's project, on one branch (`main`). This file is also the routing guide.

## Start here (any new or reset thread)
1. Your folder's own file: `library/<Thread>/<Thread Name>.md` (for example `library/Model-Agent/Model Agent.md`). It holds your role, model, folders, tools and processes, open work and gotchas. A new Project starts from the repo's root `README.md`; the process is in `Setup/`.
2. The latest handover in your folder (`handover-2026-11-05.md` where there is one).
3. `library/Coordinator/handover-2026-11-05.md` for the overall state.
4. In the game repo: `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD, `docs/decisions.md`, then the skill for your task.

## Threads, models and what each one gets

| Thread | Ask it for | Model and effort |
|---|---|---|
| Coordinator | Routing every ask, the issue board, the library | Opus 5.5 medium |
| Design-Agent | Game design, numbers, economy, rewards, pricing and policy calls, deciding what gets built next | Opus 5.5 medium (Fable only for a hard design call) |
| Gameplay-Engineer | Server and gameplay code: Config, remotes, saves, world placement | Opus 5.5 high |
| UI-Engineer | HUD, screens, menus, buttons, the Index display | Opus 5.5 high |
| Model-Agent | 3D models: cats, outfits, props, areas, body and pose sheets, model fixes | Opus 5.5 high |
| VFX-Agent | Particles, glows and world effects (client Effects except cat motion) | Opus 5.5 medium |
| Animation-Engineer | Cat and customer motion: breathing, walking, idles, poses, cannon flight | Opus 5.5 medium |
| Review-Agent | Code review of a PR, merge order | Opus 5.5 medium (high only for a feature's first security review) |
| Tools-Agent | Publishing, CI, Open Cloud (analytics, bug reports, uploads, permission grants), store page and pictures | Sonnet 5.5 |
| Sound-Agent | Sounds and music, audio uploads | Sonnet 5.5 |
| Monetization-Agent | Key stats, store copy, shop and pass plans (pricing and policy calls go to Design-Agent) | Sonnet 5.5 |
| QA-Planner | Test plans, bug tickets, notes for friends testing, Pace specs | Sonnet 5.5 |
| Research-Agent | Research outside a working thread; reports back to the thread that asked | Sonnet 5.5 |
| Sync-Agent | Library syncs on request and `upload-request` issues | Sonnet 5.5 |
| Device-Tester / Laptop-Tester | Studio tests on a person's own PC through Remote Control | Sonnet 5.5 |
| Tutorial-Agent (Derek's) | Intro cutscene and tutorial flow | Opus 5.5 medium |
| Planning-Manager (Derek's) | Library upkeep and cleanup of old files | Sonnet 5.5 |

Default for anything not listed: **Opus 5.5 medium**. A Sonnet thread that hits breakage it can't explain (a CI or publish failure) asks the Coordinator to hand that one task to an Opus medium thread.

When an ask spans threads, send it to the first step of the pipeline: design, then build, then review, then QA. No thread signs off its own work.

### Proposed role merges (not decided yet; the friend chooses when setting up the new Project)
- VFX-Agent + Animation-Engineer → Motion-FX-Agent (same repo role vfx-animator, same `src/client/Effects/`, conflicting effects-list line).
- Design-Agent + Monetization-Agent + Research-Agent → Design-Agent (economy and shop were one conversation).
- Review-Agent + QA-Planner → Review-QA-Agent (neither builds, so sign-off still holds).
- Tools-Agent + Sync-Agent → Ops-Agent (all pipeline jobs).
- Optional: Sound into Motion-FX; Gameplay + UI into one Feature-Engineer if load stays low.

## Fresh context instead of long threads
Each thread finishes its current task, then updates its own `<Thread Name>.md` with everything it would need after a /compact: open PRs and issues, decisions, the **tools and processes it uses** (commands, workflows, skills, gotchas), and who it hands off to. It syncs that file, then its context is cleared and it restarts by reading the file and what the task needs. Keep the file current before every reset. Derek's project was asked whether threads can clear in place or must be remade; record the answer here.

Research ask (both projects): ways to cut usage (smaller briefs, fewer check-ins, batching issues, Sonnet for routine work, shorter memory files), written to `library/Research-Agent/usage-2026-11-05.md`. Both projects ran out of weekly usage in under 2 days on 11-04/11-05.

## Sync (decided 2026-11-05)
- One branch, `main`. On 11-05 the branches `friend` and `cloud-files/session_01QtKGKzNN8BYAJ2wejC5nN6` were merged in with nothing deleted. Seven files both sides had (both READMEs, `memory/MEMORY.md`, `memory/blender-skills-usage.md`, `memory/library-sync.md`, `memory/project-file-folders.md`, `memory/thread-routing.md`) keep main's text first and the friend's after a "Merged from branch `friend`" heading. The two old branches were deleted afterwards; `main` is the only branch.
- **On request only:** sync when another collaborator asks for info, when a hand-off issue needs info from the library, or when the person asks. No schedule.
- **Add only:** `git pull`, add files, commit, `git push`. No snapshot, no force-push. Never delete in a sync.
- **Each thread pushes its own folder** (both repos are attached to the Project, so no relay is needed): `git pull --rebase`, commit, `git push`. Full steps in `Setup/4-library-and-sync.md`.
- **Secret scan before every push** (ghp_/gho_/github_pat_, sk-ant-, AKIA, PRIVATE KEY blocks).
- **Never run `library_sync.sh`.** It force-pushed a snapshot over `main` (last on 2026-11-09). Copies are kept only as history in `Setup/archive/` and `Research-Agent/collab-package/`.
- **Cleanup agent, now and then (started by hand):** lists stale, duplicated or superseded files, and deletes or merges only what the person OKs, in one commit that says what went and why. First jobs: fold the seven "Merged from branch `friend`" files into one text each; retire `Setup/archive/old-package-2026-11-03/old-readmes-2026-11-05.md` and old dated handovers once the thread files cover them.

## Folders

| Folder | Holds |
|---|---|
| `Coordinator/` | The coordinator's `Coordinator.md`, the handover at the move to Projects, `cloud-coordinator/` (Derek's cloud coordinator notes from 11-04/11-05) and `old-project-uploads/` (Derek's first project's uploads by id; `6ece5e83-...` is the plan doc) |
| `Design-Agent/` | Round 3 pictures for the friend's questions, concept references, idea lists, the feedback gap list |
| `Gameplay-Engineer/` | Bigger-cafes world scans, handovers |
| `UI-Engineer/` | `ui-plan.md` and its HUD drawing, Derek's UI reference screenshots, mockups, ui-gate reports |
| `Model-Agent/` | Cat body, pose and mouth sheets, themed cats, area drafts, toolkit QA, potion checkpoints, `wip/` Blender scripts |
| `VFX-Agent/` | `effect-drafts.html`, previews, handoffs |
| `Animation-Engineer/` | Motion previews, the trailer storyboard, stuck placements |
| `Sound-Agent/` | Sound previews, audio test cases, trailer audio |
| `QA-Planner/` | Bug report list, friends alpha tester note, fixing-phase plan, world scans, Studio tickets |
| `Tools-Agent/` | Icons, thumbnails, store art, store pictures, desktop tester setup, going-public plan, group description |
| `Monetization-Agent/` | Key stats plan, shop and pass plan, under-16 unlock notes, description examples |
| `Research-Agent/` | Research write-ups and `collab-package/` (the original setup package) |
| `Review-Agent/` | Handover (reviews themselves live in the repo under `docs/reviews/`) |
| `Sync-Agent/` | Sync log and handover |
| `Tutorial-Agent/` | Intro cutscene spec, storyboard, doc texts |
| `Laptop-Tester/` | `studio_mcp.py` and `qa.py` for Studio runs on a PC |
| `Planning-Manager/` | Offline copy of the Three Game Sketches page (game 2 ideas) |
| `Setup/` | How a Project is set up and run: `0-project-instructions.txt`, `1-coordinator-guide.md`, `2-threads-and-models.md`, `3-working-rules.md`, `4-library-and-sync.md`, `memory-seed/`; old setups in `archive/` (never run anything there) |
| `<Thread>/old-project-2026-11-09/` | Superseded skill and context files from Derek's first project, already merged into each `<Thread Name>.md` |

## Rules
- **Files first.** Pages, plans and previews are files (`.md`, `.html`, `.png`, `.mp4`) in your own thread folder. Artifacts and Claude Docs are allowed but never on their own: the content also lives as a file here.
- Each thread keeps its files in the folder named exactly like the thread. Nothing loose at the root except this README.
- No copies of repo files; link to the repo instead. Never copy private library files into the public game repo.
- Clean up after yourself: replace stale files you own rather than adding new versions. Move files to delete into `_to-delete/` and ask the person once.
- Keys and secrets stay in environment variables or repo secrets, never in a file here.

## Waiting at the move to Projects (from the Coordinator handover)
- Game repo PRs: #1325 (auto-merge on), #1357 (Pace.spec memory crash; re-run, then hand-merge), #1370 + #1364 (Garden Nursery; #1370 needs a luau-lsp fix, then merge together).
- Needs the friend: #1369 potion redo (pictures may already be in the game; make a draft for review). Needs Derek: #1367, #1280. Needs a screenshot: #1198.
