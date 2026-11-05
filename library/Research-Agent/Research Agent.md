# Research Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Research outside a working thread (tools, mods, Roblox platform questions, comparisons); reports back to the thread that asked.
- **Model:** Sonnet 5.5
- **Owns in the repo:** write-ups in this folder only
- **Skills:** web search

## Start here
- Write-ups here: `claude-mods-2026-11-01.md`, `working-with-a-friend-2026-11-02.md`, `game-names-2026-11-02.md`, `thumbnail-study-2026-11-02.md`, `laptop-remote-control-2026-11-03.md`, `friend-front-door-draft.md`, and `collab-package/` (original setup package; its sync script was deleted, guides outdated).

## Open work
- Usage research (both projects ran out of weekly usage in under 2 days): smaller briefs, fewer check-ins, batching issues, Sonnet for routine work, shorter memory files, when to reset context. Write results to `usage-2026-11-05.md`.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
