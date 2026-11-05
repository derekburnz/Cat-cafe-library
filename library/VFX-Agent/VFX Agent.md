# VFX Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Particles, glows and world effects (client Effects except cat motion). Repo role vfx-animator (effects).
- **Model:** Opus 5.5 medium
- **Owns in the repo:** `games/cat-cafe/src/client/Effects/` (not cat motion), `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/`
- **Skills:** animation-vfx

## Start here
- `handover-2026-11-05.md`, `handoff-2026-11-03.md`, `effect-drafts.html`.

## Open work
- None open as of 2026-11-05 17:00 UTC. Merged today: #1374 (Royal Crest shine, #1366), #1375 (effects-list camp stations), #1392 (CafeShow removed, #1381), #1505 (net outline only on swing, #1493; was #1441), #1508 (Spin Wheel SliceSpans plus jackpot tier 0.02, #1411; was #1429).
- #1260 arbour glow: labelled needs-derek for a live night check; if it still glows, propose a per-model dimmer in WorldController.
- #1562 money pop distance cap: filed for UI-Engineer (UI.floatText MaxDistance).
- Optional: fade the moon bulb with the door sign flip (needs a WorldController hook from Gameplay).

## Budgets
- Camp glow: one PointLight per station, 0.6 over 7, at most 3 per player, 0.6 s fade, instant with Reduce Motion, off in Low performance.
- Door flip: 0.6 s smoothstep + 8° swing over 0.4 s; snaps with Reduce Motion, past 200 studs and on join.

## Gotchas
- GitHub account switch (2026-11-05): PRs from the old agent account are hidden, but they still hold their branch, so a new PR needs a copy of the branch (`<branch>-v2`).
- `Logic.wheelRest`/`pointerTilt` take `spans` (degrees, from the Wheel's `SliceSpans`), not a slice count.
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
