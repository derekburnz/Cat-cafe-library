# Old READMEs (kept 2026-11-05 when the library moved to one branch)

Kept so no info is lost. Superseded by `README.md` (repo root) and `library/README.md`. The cleanup agent may delete this file once nobody needs it.

## Old repo-root README.md

# Cat Cafe library mirror: branch main

This branch is one Claude project's library (library/, one folder per thread) and project memory
(memory/, start at memory/MEMORY.md). Only that project writes it, and every sync replaces it whole.

## Rules for every project

- Each project owns one branch: Derek's project is main, the friend's is friend. Never push to another
  project's branch. Its sync would wipe your change anyway.
- Each sync imports the other branches into the project library as read-only folders named after
  their owner (Derek/, Friend/). Read them freely, never edit inside them.
- Syncs run once a day, and sooner when an upload request is open.
- Usage rule (Derek, 2026-11-02): when a project's Claude usage nears 95% of its limit, the coordinator
  makes a full re-sync of project files and memory to this repo the priority and tells Sync-Agent
  ("usage sync now"), so collaborators are not missing important info until usage resets. Sync-Agent
  runs the sync at once.
- Need newer files than the copy you have? Open an issue here with the Upload request form
  (label `upload-request`): whose files, which folders and a link to your `claim` issue on
  derekburnz/Cat-Cafe. Then work on something else until it closes. The owner's Sync-Agent runs its
  sync, comments with the time and closes it; your own Sync-Agent's next run brings the files in.
- Work claims live on the game repo, not here (CLAUDE.md rule 15 in derekburnz/Cat-Cafe).
- Artifacts and Claude Docs are allowed, but every important deliverable must also be saved as a file in
  its thread's folder in the library, because only the library and memory sync to this repo.
- No secrets here: no keys, tokens or passwords in any library or memory file.

Last sync: 2026-11-04 12:42 UTC


---

## Merged from branch `friend` (the friend's project), 2026-11-05

# Cat Cafe library mirror: branch friend

This branch is the friend's project library (library/, one folder per thread) and memory (memory/, start at memory/MEMORY.md). Only the friend's project writes it. Derek's project owns branch main.

Since 2026-11-03 the friend's account runs without Claude Code Projects, so sessions push here directly with normal commits instead of a sync snapshot. See library/Setup/0-without-projects.md. Never push to main from the friend's side, and never force-push this branch. No secrets in any file.

## Old library/README.md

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
| `uploads/hearth/` | Derek's uploads by id. Leave them in place, since threads read them by path. `6ece5e83-...` is the plan doc. |

Gameplay-Engineer and Review-Agent work only in the repo, so they have no folder.

## Rules

- Artifacts and Claude Docs are allowed again (Derek, 2026-11-02 19:05), but never on their own: every important page, plan or preview is also a file (`.md`, `.html`, `.png`, `.mp4`) in your own thread folder, because only this library syncs to the private repo for the friend's project. Update the file when you update the artifact.
- Each thread keeps its files in a folder named exactly like the thread. A new thread gets a folder only once it has files.
- Nothing loose at the root except this README.
- Don't copy repo files here. Link to the repo instead.
- The owning thread deletes or replaces its files when they go stale.
- Everything here except `_to-delete/` and `Friend/`, plus project memory, is copied once a day to the private repo `derekburnz/Cat-cafe-library` for the friend's project. No secrets in any file.

Updated 2026-10-27 by Planning-Manager. Research-Agent rows added 2026-11-01, Sync-Agent and Friend/ rows 2026-11-02; Tools-Agent and Monetization-Agent rows refreshed 2026-11-01 by Tools-Agent.


---

## Merged from branch `friend` (the friend's project), 2026-11-05

# Cat Cafe project library (the friend's project)

> **Moving to Projects (2026-11-05, see "Next" below). Until then (since 2026-11-03):** this library is `library/` on branch `friend` of `derekburnz/Cat-cafe-library`, and `Derek/` below means branch `main` of the same repo. See `Setup/0-without-projects.md`.

The GitHub repo `derekburnz/Cat-Cafe` is the source of truth for code, design docs, assets, reviews and playtests. This library holds only what doesn't belong in the repo: previews, sheets to pick from, references and handoffs. This file is also the routing guide for which thread gets which ask.

## Next: the move to Projects (proposal, 2026-11-05, waiting on the friend's decision)

All 14 sessions in the table below were archived on 11-05; their handovers are listed at the bottom of this file. The friend now has Claude Projects (beta), so the setup is being reworked before any thread starts again. Nothing below is decided yet.

### 1. Merge roles (14 threads down to 9)
What 11-03 to 11-05 showed: several threads were mostly idle, pairs of threads kept conflicting on the same files, and the Coordinator had to relay between them.

| New thread | Merges | Why | Model |
|---|---|---|---|
| Coordinator | (unchanged) | Routes asks, keeps the issue board and the library in order | Opus |
| Design-Agent | Design-Agent + Monetization-Agent + Research-Agent | Economy, shop and passes were one conversation (pass stacking, Golden Pond, golden fish never for Robux, Tier 2 cost). Research was occasional. Owns `docs/design/cat-cafe/` and `docs/growth/` | Fable for design calls, Sonnet for research |
| Gameplay-Engineer | (unchanged) | Server, shared and saves | Opus |
| UI-Engineer | (unchanged) | Screens and HUD. Kept apart from Gameplay because both are busy, but a feature split between them (like #1364 + #1370) gets one claim issue naming both PRs | Opus |
| Model-Agent | (unchanged) | Blender pipeline is its own skill set | Opus |
| Motion-FX-Agent | VFX-Agent + Animation-Engineer | Same repo role (vfx-animator), same folder (`src/client/Effects/`), and their PRs conflicted on the effects-list version line | Opus |
| Sound-Agent | (unchanged, start only when there is sound work) | Low volume | Sonnet |
| Review-QA-Agent | Review-Agent + QA-Planner | Neither builds, so "no thread signs off its own work" still holds. Review, merge order, Pace specs and test plans sat in one loop anyway (#1357) | Opus for security reviews, Sonnet for test plans |
| Ops-Agent | Tools-Agent + Sync-Agent | Uploads, grants, CI, publishing and the library sync are all pipeline jobs. Sync-Agent spent most checks saying nothing | Sonnet (Opus for CI breakage) |

Still a choice for the friend: Sound-Agent could fold into Motion-FX-Agent; Gameplay and UI could become one Feature-Engineer if the load stays low. Device-Tester stays on demand (Studio on the friend's PC).

### 2. Rework the sync (decided by the friend, 2026-11-05)
**One branch: `main`. No per-project branches.** On 11-05 the branches `friend` and `cloud-files/session_01QtKGKzNN8BYAJ2wejC5nN6` were merged into `main` with nothing deleted: files only on one side were added; the 7 files both sides had (`README.md`, `library/README.md`, `memory/MEMORY.md`, `memory/blender-skills-usage.md`, `memory/library-sync.md`, `memory/project-file-folders.md`, `memory/thread-routing.md`) keep main's text first and the friend's text after a "Merged from branch `friend`" heading.

How sync works from now on:
- **Add, don't replace.** A sync pulls `main`, adds new files and updates changed ones, commits on top and pushes. Normal commits only: no snapshots, no force-push, no orphan branches. If the push is rejected because someone else pushed first, pull and push again.
- **Never delete during a sync.** Old files stay until they are no longer needed. Deleting is the cleanup agent's job (below).
- **Shared folders.** Each thread keeps its own folder under `library/<Thread>/`. When both projects run a thread with the same name, both write there; name files so they don't collide (for example add `-derek` or `-friend` when both write the same kind of file), and when a file both sides edit gets two versions, keep both texts in it.
- **One writer per project.** In each project, one thread (Ops-Agent in the friend's) commits to the library, so threads that can't add the library repo just save files for it.
- **On request only (friend, 2026-11-05).** Sync when another collaborator asks for info, when a hand-off issue needs info from the library, or when the friend asks for it by hand. No schedule and no hourly or daily trigger.
- **Secret scan before every push** (same patterns as before); stop and tell the person on a hit.
- **Cleanup agent, now and then (the friend starts it by hand).** It reads the library, finds files that are stale, duplicated or superseded (for example older handovers once a newer one covers them, or merged copies of the same note), lists them for the person, and deletes or merges only what the person OKs, in one commit that says what went and why. It also folds the "Merged from branch `friend`" duplicates in the 7 files above into one text.
- **Sync script removed (2026-11-05).** `library_sync.sh` (it force-pushed a one-commit snapshot to `main`) is deleted from `Setup/tools/` and `Research-Agent/collab-package/tools/`; the friend is reworking Derek's library and the sync. Until a new add-only script exists, syncs are plain `git pull`, add files, commit, `git push`. Derek's project must not run an old copy of the script, since it would wipe `main`. `Setup/0-without-projects.md`, `3-threads-and-roles.md`, both `5-sync-agent-guide.md` copies and `memory/library-sync.md` still describe the old script and get rewritten in the rework.
- **Old branches:** `friend` and `cloud-files/...` are kept for now as a backup; delete them once the person OKs it.

### 2b. Models, effort and fresh context (friend, 2026-11-05; also sent to Derek's project)
Both projects ran out of weekly usage in under 2 days (partly the issue backlog, partly heavy threads). Rules for both projects:
- **Default: Opus 5.5 at medium effort.** High was too much for most work.
- **Per thread (decided 2026-11-05: the lower of the friend's chart and the README proposal). This overrides the Model column in the merge table above.**

| Model and effort | Threads |
|---|---|
| Opus 5.5, high | UI-Engineer, Gameplay-Engineer, Model-Agent |
| Opus 5.5, medium | Coordinator, Design-Agent, Animation-Engineer, VFX-Agent (or Motion-FX-Agent if merged), Review-Agent (switch to high only for the first security review of a feature) |
| Sonnet 5.5 | Tools-Agent (or Ops-Agent), Sync-Agent, Sound-Agent, Monetization-Agent, QA-Planner, Research-Agent, Device-Tester |

- Monetization-Agent on Sonnet does stats, store copy and chores; pricing and policy calls (what is sold for Robux, paid random items) go to Design-Agent.
- A Sonnet thread that hits real breakage (a CI or publish failure it can't explain) asks the Coordinator to hand that one task to an Opus medium thread.
- **Fresh context instead of long threads.** Each thread finishes its current task, then writes `library/<Thread>/context.md` with everything it would need after a /compact: open PRs and issues, decisions, **tools and processes it uses** (commands, workflows, skills, gotchas), and who it hands off to. It syncs that file to the library, then its context is cleared and it restarts by reading `context.md` plus what the task needs. Update `context.md` before every reset; it replaces the dated handover files going forward.
- **Research ask (both projects):** Research-Agent looks for further ways to cut usage (smaller briefs, fewer check-ins, batching issues, Sonnet for routine reviews, shorter memory files) and writes the results to `library/Research-Agent/usage-2026-11-05.md`.
- Derek's project was asked to report back whether its threads can clear their context in place or have to be deleted and remade. Record the answer here.

### 3. Seed the new Project
Start from this branch (`friend`): `library/Coordinator/handover-2026-11-05.md` first, then the handover of each thread being started, then `memory/MEMORY.md`.

## Where to send what (sessions archived 2026-11-05; kept for reference)

The Coordinator (session_01DW2up2ZRv25mT87d9T3UqT) routes every ask to one session. All sessions run Opus 5.5, start with derekburnz/Cat-Cafe attached and add derekburnz/Cat-cafe-library themselves (2026-11-03 16:44).

| Ask | Session | Id |
|---|---|---|
| Game design, numbers, economy, rewards | Design-Agent | session_01DW2uoxuW3gyhTC1WYbSZAg |
| Server and gameplay code: Config, remotes, saves, world placement | Gameplay-Engineer | session_01DW2uoyYgvkHfeEjwpqSa5h |
| HUD, screens, menus, buttons | UI-Engineer | session_01DW2uoy8yAmnkvei9XXSDMk |
| 3D models: cats, outfits, props, areas (EL4CTEO/blender-skills on every asset) | Model-Agent | session_01DW2up1EW6NmZYyqcn98uWj |
| Particles, glows and world effects | VFX-Agent | session_01DW2uozxfc7p4WemhyXLGzx |
| Cat and player motion | Animation-Engineer | session_01DW2up2xkrpkq2XmDjYJqTf |
| Sounds and music | Sound-Agent | session_01DW2uoyW8tgtSzJaYGtJiQo |
| Code review of a PR, merges | Review-Agent | session_01DW2uozjtQBi1SHpMx96HRB |
| Test plans, bug tickets, playtest notes (Sonnet) | QA-Planner | session_01DW2uoyXQY4VLpVaTuoSH2M |
| Shop, passes, key stats, analytics | Monetization-Agent | session_01DW2uozn9LQUpcDRTsX9qKT |
| Research (Sonnet) | Research-Agent | session_01DW2uoyp8My9dQ8v2zmKf1y |
| Studio tests on the laptop (LAPTOP-CPTIHNGV) | Device-Tester | archived 11-04 (start on Sonnet when needed) |
| Publishing (on Derek's or the Coordinator's ask), CI, Open Cloud, store pictures | Tools-Agent | session_01DW2uozic1LgLztGAciVT6B |
| Library checks, upload requests, secret scan (Sonnet) | Sync-Agent | session_01DW2uoyJXtkokNwskcPp6Q5 |

When an ask spans sessions, send it to the first step of the pipeline: design, then build, then review, then QA.

## Folders

| Folder | Holds |
|---|---|
| `Setup/` | The collaborator package: how this project is set up. Every thread reads `Setup/4-working-rules.md`. |
| `Derek/` | Derek's project, imported by each sync: `Derek/library/<Thread>/` and `Derek/memory/` (start at `MEMORY.md`). Read only; each sync replaces it. |
| `Sync-Agent/` | Sync-Agent files, once it has any. The sync script stays in `Setup/tools/` and is not used while there are no Projects. |
| `<Thread-Name>/` | Each thread's own files, named exactly like the thread. A thread gets a folder once it has files. |
| `uploads/` | Files the friend uploads, by id. Leave them in place, since threads read them by path. |

## Rules

- **Files first.** Pages, plans and previews are files (`.md`, `.html`, `.png`, `.mp4`) in your own thread folder. Update the file rather than making a new one.
- **Artifacts are allowed, never on their own.** An artifact or Claude Doc can present the work, but its content also lives as a file in your folder, since only this library syncs to Derek's project.
- **Nothing loose at the root** except this README.
- **No copies of repo files.** Link to the repo instead.
- **Clean up after yourself.** The owning thread deletes or replaces its files when they go stale. Move files to delete into `_to-delete/` and ask the friend once. The sync skips that folder.
- **Everything here except `_to-delete/` and `Derek/` goes to Derek's project** with each daily sync. No secrets, ever.

## Handovers 2026-11-05
Each agent's final notes are in `library/<Agent>/handover-2026-11-05.md`: Coordinator, Animation-Engineer, Design-Agent, Gameplay-Engineer, Model-Agent, Monetization-Agent, QA-Planner, Review-Agent, Sound-Agent, Sync-Agent, Tools-Agent, UI-Engineer, VFX-Agent.
