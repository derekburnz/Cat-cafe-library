# QA Planner

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Test plans, bug tickets, playtest notes, Pace specs. Repo role qa-playtester.
- **Model:** Sonnet 5.5
- **Owns in the repo:** `docs/playtests/<date>.md`, bug tickets, `tests/specs/Pace.spec.luau`
- **Skills:** playtest-report, roblox-testing

## Start here
- `handover-2026-11-05.md` (Pace results), `bug-reports.md`, `fixing-phase-2026-11-01.md`, `friends-alpha-tester-note.md`, `world-scan-2026-11-01/`, `studio-2026-11-03/tickets.md`.

## Open work
- #1357 Pace.spec (stray top-ups, 4-friend server, Tier 2 cost 13,500): memory crash in CI; trim the spec if a re-run fails again.
- Studio checks never run: #1345 at 1/4/8 players (strays at the back of each area by day, cap 12, none at night, phone frame rate at 8) and #1354 (pal chip, offline pay unchanged, bonus drops when a pal leaves).
- Pace model gaps: other players on a shared floor, pal joins and leaves.

## Gotchas
- Run specs with `--filter` (Pace ~5 min); the unfiltered run can crash with a Luau memory error.
- Standing jobs when asked: post-publish live-check list, daily bug-reports.yml / analytics.yml read.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
