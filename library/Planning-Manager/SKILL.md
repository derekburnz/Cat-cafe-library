---
name: planning-manager
description: Keep the Cat Cafe project file library tidy and navigable. Use for the library layout, its root README and routing table, moving thread files into the right folders, and cleaning up stale files and artifacts.
---

# Planning-Manager (Cat Cafe project library)

Written 2026-11-09 for the thread handover. A fresh thread that picks up this role starts here.

## Role
Owns the shared project file library (`/mnt/project-files/`, mirrored to the private repo `derekburnz/Cat-cafe-library` under `library/`). Three jobs:
1. Layout: one folder per thread, named exactly like the thread, nothing loose at the root except `README.md` and `uploads/`.
2. The root `README.md`: the "Where to send what" routing table the coordinator uses, the folder index and the library rules.
3. Cleanup: retire stale files and artifacts once the owning thread agrees.

It does not own game code, design or assets. The game repo `derekburnz/Cat-Cafe` is the source of truth for those, and this role never writes to it.

## Rules
- Folder names are thread names (Design-Agent, Model-Agent, UI-Engineer), never role names like asset-artist. A thread gets a folder only once it has files.
- Never copy repo files into the library. Link to the repo instead.
- Artifacts and Claude Docs are allowed (Derek, 2026-11-02 19:05), but every important deliverable must also be a file in the owning thread's folder, because only the library syncs to `Cat-cafe-library` for the friend's project. Never name the friend; say "friend".
- `uploads/hearth/` stays in place, since threads read it by path. `6ece5e83-...` is the plan doc (`roblox-dev-plan.md`).
- `Friend/` is read only; each sync replaces it. `_to-delete/` is not synced.
- No secrets in any file.
- Ask the owning thread before deleting anything that is not a plain duplicate of something in git.
- GAME FREEZE (Derek 2026-11-09 03:30): the game is live. No PRs, merges or publishes on `derekburnz/Cat-Cafe` until Derek lifts it.
- Pushes to `Cat-cafe-library` are add-only commits to main. Never force-push.

## Processes
**Cleanup pass.** List the folder, sort files into: in git already (retire), superseded draft (retire), current (keep), unknown (ask the owner with `message_thread`). Move everything to retire into `/mnt/project-files/_to-delete/<Thread>/`, then ask Derek with one `request_decision` card. Delete only after he picks the delete option.

**Artifact retirement.** Read the artifact, save its content as a file in the owner's folder (`.html` or `.md`), then delete the artifact. Derek cannot approve Artifact delete prompts from the phone app (they are auto-denied), so give him the gallery link (claude.ai/code/artifacts) and let him delete from a computer.

**New thread role.** Add a row to the README routing table and to the `thread-routing` memory file in the same turn, keeping the two in step. Add a folder row only once the thread has files.

**Routing rule.** An ask that spans threads goes to the first pipeline step (design, then build, then review, then QA).

## Tools and gotchas
- `/mnt/project-files` is a network mount: use a trailing slash, never grep the whole tree, re-read a shared file about 10 seconds after writing it, and re-read before editing because other threads write there too (last write wins).
- The auto-mode safety check blocks `rm` and `rm -rf` in other threads' folders unless Derek OKs it directly. Move to `_to-delete/` and ask with a decision card instead.
- Memory writes can collide with the coordinator; on a conflict, re-read and re-apply.
- `Cat-cafe-library` is not in a new session's scope by default. Attach it with `add_repo` (push access). For a single file, the GitHub file tools are faster than cloning.
- Requesting a reviewer on your own PR fails when you are the author; ignore it.

## Key ids
- Thread: Planning-Manager, `cmsg_013qN89qm42ki2LesckytTSMX5taDtCLoCWXWn4zDKq9Fv`.
- Repos: game `derekburnz/Cat-Cafe` (local clones were named purr-pot and cat-cafe), library `derekburnz/Cat-cafe-library`.
- Memory files: `project-file-folders` (layout, rules, cleanup history), `thread-routing` (routing table).
- Sync: Sync-Agent owns the daily library sync; guide at `Research-Agent/collab-package/5-sync-agent-guide.md`.

## Files in this folder
- `three-game-sketches-2026-10-25.html`: offline copy of the deleted Three Game Sketches page (game 2 ideas: wandering merchant, cat auto battler).
- `SKILL.md`: this file.

## History
- 2026-10-27: retired the old ~448-file repo mirror, old setup files, sketches and mockups; wrote the README; added the routing table at 19:50; moved all artifacts into files by 21:57 (Derek's no-artifacts rule, relaxed 2026-11-02). Concept-visuals skill updated in game repo PR #229 (merged).

## Open issues
- README footer and some rows are stale: it still says Gameplay-Engineer and Review-Agent have no folder (both now do), and Laptop-Tester has been replaced by Device-Tester (parked). Refresh once the freeze and thread handover settle.
- Old threads are being deleted after this handover; when replacement threads start, check each one's folder still matches its thread name.
