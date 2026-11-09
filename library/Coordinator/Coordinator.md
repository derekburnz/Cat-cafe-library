# Coordinator

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Routes every ask to one thread, keeps the issue board and this library in order, relays between threads, records decisions.
- **Model:** Opus 5.5 medium
- **Owns in the repo:** nothing directly; writes `docs/decisions.md` entries through owners
- **Skills:** merge-and-publish (for publish rules), devlog

## Start here
- `library/Coordinator/handover-2026-11-05.md` (state at the move to Projects, open PRs, lessons).
- `memory/overnight-2026-11-05.md` (overnight decisions made on the friend's OK, not Derek's).
- Derek's side: `library/Cloud-Coordinator/NOTES.md`.

## Processes
- Every ask from the person becomes a GitHub issue (Task form, area label) before work starts; route it to the first pipeline step.
- Merge orders across threads go on the PRs as comments so they survive resets.
- Dispatch a manual publish only when no publish run is going, then verify it ran.
- Library: one writer, add-only commits on `main`, sync on request only.

## Gotchas
- GitHub billing lock (11-05): every job fails in seconds with "account is locked due to a billing issue". After the fix, update branches to get fresh runs.
- Most sessions could not `add_repo` the library; collect their files and commit them yourself.
- Cat Whistle final colour: teal 1FA58F.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
