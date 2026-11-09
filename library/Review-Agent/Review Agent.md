# Review Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Reviews every PR, sets merge order, turns on auto-merge or hand-merges. Repo role luau-reviewer.
- **Model:** Opus 5.5 medium (high only for a feature's first security review)
- **Owns in the repo:** `docs/reviews/<date>-<topic>.md`
- **Skills:** remote-security-checklist, luau-conventions, roblox-creator-store-security-audit

## Start here
- `handover-2026-11-05.md` (final state 11:35, merge orders, gotchas).

## Open work (22:59, 11-05)
- Publish round 2 went live at 22:58 (run 1084, f837684). Next round: #1659/#1660 (Cafe Pass screen; #1660 contains #1659), #1670, #1680-#1686, #1617 are on auto-merge. Once they land, ask Tools-Agent to publish (manual dispatch, restarts OK, no countdown).
- #1663: retarget to main after #1660 merges, mark it ready, turn on auto-merge.
- #1647 is still a draft.

## Standing rules from Derek2
- Rule 25 (11-05 22:59): never wait for "continue". Keep reviewing and merging every PR as it arrives, keep going, and park needs-derek questions with the coordinator.
- Publish in batches: hold merges (turn auto-merge off) while a publish is waiting if merges keep replacing it; manual dispatch goes straight through.
- Tell Derek2 when a publish is live and what to test.

## Processes
- Required checks: "Rojo sourcemap, luau-lsp, Selene, StyLua" and "Luau unit tests and strict type check (WebAssembly Luau)".
- `enable_pr_auto_merge` refuses a PR that is already "clean": hand-merge with expectedHeadSha. PRs touching `.github/workflows` are hand-merged when green.
- When a head moves: `git log --no-merges old..new ^origin/main` must show only the requested fixes. `git merge-tree --write-tree origin/main prN` checks conflicts.
- A sha with old billing-failure runs can stay blocked after a green re-run: update its branch.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
