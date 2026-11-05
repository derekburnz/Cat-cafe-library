# Planning Manager (Derek's project)

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Library upkeep: this README, cleaning up old files and artifacts. A natural home for the cleanup agent.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the repo
- **Skills:** none

## Start here
- `three-game-sketches-2026-10-25.html`: offline copy of the retired Three Game Sketches page (game 2 ideas).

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
