# Sync Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Library syncs on request and `upload-request` issues in derekburnz/Cat-cafe-library.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the game repo
- **Skills:** none

## Start here
- `handover-2026-11-05.md`, `sync-log.md`, and the Sync section of `library/README.md` (the current rules).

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
