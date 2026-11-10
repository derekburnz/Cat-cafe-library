# Planning Manager (Derek's project)

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Library upkeep: this README, cleaning up old files and artifacts. A natural home for the cleanup agent.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the repo
- **Skills:** none

## Start here
- `notes/three-game-sketches-2026-10-25.html`: offline copy of the retired Three Game Sketches page (game 2 ideas).

## Cleanup agent job (started by hand)
- List stale, duplicated or superseded files; delete or merge only what the person OKs, in one commit that says what went and why.
- First candidates: the seven files with a "Merged from branch `friend`" section, `library/Setup/old-package-2026-11-03/old-readmes-2026-11-05.md`, dated handovers once the thread files cover them, outdated `Setup/` guides once rewritten.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


## Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

### From the old SKILL.md

### Planning-Manager (Cat Cafe project library)

Written 2026-11-09 for the thread handover. A fresh thread that picks up this role starts here.

#### Role
Owns the shared project file library (`/mnt/project-files/`, mirrored to the private repo `derekburnz/Cat-cafe-library` under `library/`). Three jobs:
1. Layout: one folder per thread, named exactly like the thread, nothing loose at the root except `README.md` and `uploads/`.
2. The root `README.md`: the "Where to send what" routing table the coordinator uses, the folder index and the library rules.
3. Cleanup: retire stale files and artifacts once the owning thread agrees.

It does not own game code, design or assets. The game repo `derekburnz/Cat-Cafe` is the source of truth for those, and this role never writes to it.

#### Rules
- Folder names are thread names (Design-Agent, Model-Agent, UI-Engineer), never role names like asset-artist. A thread gets a folder only once it has files.
- Never copy repo files into the library. Link to the repo instead.
- Artifacts and Claude Docs are allowed (Derek, 2026-11-02 19:05), but every important deliverable must also be a file in the owning thread's folder, because only the library syncs to `Cat-cafe-library` for the friend's project. Never name the friend; say "friend".
- `uploads/hearth/` stays in place, since threads read it by path. `6ece5e83-...` is the plan doc (`roblox-dev-plan.md`).
- `Friend/` is read only; each sync replaces it. `_to-delete/` is not synced.
- No secrets in any file.
- Ask the owning thread before deleting anything that is not a plain duplicate of something in git.
- GAME FREEZE (Derek 2026-11-09 03:30): the game is live. No PRs, merges or publishes on `derekburnz/Cat-Cafe` until Derek lifts it.
- Pushes to `Cat-cafe-library` are add-only commits to main. Never force-push.

#### Processes
**Cleanup pass.** List the folder, sort files into: in git already (retire), superseded draft (retire), current (keep), unknown (ask the owner with `message_thread`). Move everything to retire into `/mnt/project-files/_to-delete/<Thread>/`, then ask Derek with one `request_decision` card. Delete only after he picks the delete option.

**Artifact retirement.** Read the artifact, save its content as a file in the owner's folder (`.html` or `.md`), then delete the artifact. Derek cannot approve Artifact delete prompts from the phone app (they are auto-denied), so give him the gallery link (claude.ai/code/artifacts) and let him delete from a computer.

**New thread role.** Add a row to the README routing table and to the `thread-routing` memory file in the same turn, keeping the two in step. Add a folder row only once the thread has files.

**Routing rule.** An ask that spans threads goes to the first pipeline step (design, then build, then review, then QA).

#### Tools and gotchas
- `/mnt/project-files` is a network mount: use a trailing slash, never grep the whole tree, re-read a shared file about 10 seconds after writing it, and re-read before editing because other threads write there too (last write wins).
- The auto-mode safety check blocks `rm` and `rm -rf` in other threads' folders unless Derek OKs it directly. Move to `_to-delete/` and ask with a decision card instead.
- Memory writes can collide with the coordinator; on a conflict, re-read and re-apply.
- `Cat-cafe-library` is not in a new session's scope by default. Attach it with `add_repo` (push access). For a single file, the GitHub file tools are faster than cloning.
- Requesting a reviewer on your own PR fails when you are the author; ignore it.

#### Key ids
- Thread: Planning-Manager, `cmsg_013qN89qm42ki2LesckytTSMX5taDtCLoCWXWn4zDKq9Fv`.
- Repos: game `derekburnz/Cat-Cafe` (local clones were named purr-pot and cat-cafe), library `derekburnz/Cat-cafe-library`.
- Memory files: `project-file-folders` (layout, rules, cleanup history), `thread-routing` (routing table).
- Sync: Sync-Agent owns the daily library sync; guide at `Research-Agent/collab-package/5-sync-agent-guide.md`.

#### Files in this folder
- `notes/three-game-sketches-2026-10-25.html`: offline copy of the deleted Three Game Sketches page (game 2 ideas: wandering merchant, cat auto battler).
- `SKILL.md`: this file.

#### History
- 2026-10-27: retired the old ~448-file repo mirror, old setup files, sketches and mockups; wrote the README; added the routing table at 19:50; moved all artifacts into files by 21:57 (Derek's no-artifacts rule, relaxed 2026-11-02). Concept-visuals skill updated in game repo PR #229 (merged).

#### Open issues
- README footer and some rows are stale: it still says Gameplay-Engineer and Review-Agent have no folder (both now do), and Laptop-Tester has been replaced by Device-Tester (parked). Refresh once the freeze and thread handover settle.
- Old threads are being deleted after this handover; when replacement threads start, check each one's folder still matches its thread name.
