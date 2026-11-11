# Sync Agent

> **State 2026-11-11 (read this first).** Derek2 is handing the project to a fresh project. The top-level entry point is `HANDOFF.md` in the library repo root (`derekburnz/Cat-cafe-library`), linked from its README. This file is the role description; `handovers/pause-2026-11-11-1225.md` has the GitHub-suspension pause notes.

## Role in full (2026-11-11)
- **Model:** Sonnet 5.5. **Lane:** library syncs (`/mnt/project-files` and project memory into `derekburnz/Cat-cafe-library`, `main` only, add-only, never force-push), `upload-request` issues, keeping `memory/project-memory.md` and `memory/project-instructions.md` word for word equal to the project memory and instructions (rule 29), keeping the repo tidy.
- **Sync routine:** `git pull --rebase`; confirm the last known head is an ancestor of origin/main; copy newer-wins from the shared folder (never let a `.md` shrink; a shared copy can be a short tail stub, so merge); restore committed media when the only difference is 5700-5900 bytes (the app adds about 5.8 KB metadata to PNG/MP4/JPG); file loose top-level files into `images/ video/ audio/ notes/ tools/ handovers/` in both the repo and the shared folder; secret scan (`ghp_`, `gho_`, `github_pat_` + 30 chars, `sk-ant-` + 20, `AKIA` + 16, `BEGIN ... PRIVATE KEY`); keep files under 95 MB; one plain push per sync.
- **Throttle (after the 11-11 suspension):** batch GitHub calls, no polling loops, one push per sync. GraphQL is blocked; use REST (`gh api`).
- **Layout:** each thread folder holds `<Thread Name>.md` on top plus `images/ video/ audio/ notes/ tools/ handovers/ archive/` and task folders. Live folders that stay in place are listed in `library/README.md`.
- **Never** run `library_sync.sh` (archived as `.DO-NOT-RUN`); never dispatch publish, restart or upload workflows (Gameplay-Engineer/Tools-Agent own publishing); never merge game PRs; Derek uploads store media and videos himself.
- **Open:** library PR #5 duplicates work already on `main`; I could not close it, so Derek or the next Sync-Agent may close it.
- **Handoff sync on 11-11:** every thread wrote `HANDOFF.md`; the repo-root `HANDOFF.md` summarises them. After the new project starts, sync again from its shared folder, not from this one.


Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Library syncs on request and `upload-request` issues in derekburnz/Cat-cafe-library.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the game repo
- **Skills:** none

## Start here
- `handovers/handover-2026-11-05.md`, `sync-log.md`, and the Sync section of `library/README.md` (the current rules).

## How a sync works now
1. Only on request: another collaborator asks for info, a hand-off issue needs library info, or the person asks.
2. `git pull origin main`, add or update files, run the secret scan (ghp_/gho_/github_pat_ + 30 chars, sk-ant- + 20, AKIA + 16, PRIVATE KEY blocks), commit, `git push origin main`. Never force-push, never delete.
3. Answer and close the `upload-request` issue it covers (use REST: `gh api 'repos/derekburnz/Cat-cafe-library/issues?state=open&labels=upload-request'`).
4. Check the indexes: every `memory/*.md` linked from `memory/MEMORY.md`; every library folder in `library/README.md`.

## Gotchas
- `library_sync.sh` was deleted: never run an old copy (it force-pushed a snapshot and would wipe `main`).
- No scheduled trigger: the old hourly one was removed.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).

## Merged 2026-11-09 from Derek's project (skill.md and context.md in this folder)
- Derek's project ran its own Sync-Agent with `library_sync.sh` on a 3-hourly trigger. Its 2026-11-08 22:05 snapshot became a new root commit on `main` (f8cf17e) and dropped 319 files this project had added. They were restored from 7b58fb5 in 0812a95. Never run `library_sync.sh` from this project, and check `git merge-base --is-ancestor <last known head> origin/main` before every sync. If it fails, history was replaced: restore the missing files additively from the old head.
- Derek rules from that project: do not open, merge or publish anything on `derekburnz/Cat-Cafe` while the game is live (Derek 11-09). Style: no emojis, no em or en dashes, no Oxford commas, lead with the answer, short replies.
- Two-way sync script (this project): new files go both ways. For files that differ, the newer side wins (library commit time vs shared mtime). A just-restored file looks new, so compare against the old head's commit time after a restore. Skip `library/uploads/` and `/mnt/project-files/uploads/`.
