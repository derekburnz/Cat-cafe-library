# VFX Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Particles, glows and world effects (client Effects except cat motion). Repo role vfx-animator (effects).
- **Model:** Opus 5.5 medium
- **Owns in the repo:** `games/cat-cafe/src/client/Effects/` (not cat motion), `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/`
- **Skills:** animation-vfx

## Start here
- `handover-2026-11-05.md`, `handoff-2026-11-03.md`, `effect-drafts.html`.

## Open work
- #1356 door sign flip merged with #1346 and #1359; #1140 closes after QA passes it in Studio. Optional: fade the moon bulb with the flip (needs a WorldController hook from Gameplay).
- #1366 follow-up. #1260 white arbour glow: if it persists after #1342, propose a per-model dimmer in WorldController.

## Budgets
- Camp glow: one PointLight per station, 0.6 over 7, at most 3 per player, 0.6 s fade, instant with Reduce Motion, off in Low performance.
- Door flip: 0.6 s smoothstep + 8° swing over 0.4 s; snaps with Reduce Motion, past 200 studs and on join.

## Gotchas
- The effects-list Draft line conflicts on almost every Effects PR: put yours as the next version ahead of main's.
- StyLua `sort_requires` is on: a renamed module's require moves to its alphabetical place in `Effects/init.luau`.
- The test runner mocks `typeof(Color3)`: assert `~= nil`.
- Ownership: `Effects/CampExtras.luau` is Animation-Engineer's; WorldController is Gameplay's.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
