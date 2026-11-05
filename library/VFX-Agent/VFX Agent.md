# VFX Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Particles, glows and world effects (client Effects except cat motion). Repo role vfx-animator (effects).
- **Model:** Opus 5.5 medium
- **Owns in the repo:** `games/cat-cafe/src/client/Effects/` (not cat motion), `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/`
- **Skills:** animation-vfx

## Start here
- `handover-2026-11-05.md`, `handoff-2026-11-03.md`, `effect-drafts.html`.

## Open work
- Standing rule (Derek2, project rule 25, 2026-11-05): never wait for "continue". When an issue or PR is done, claim the next open issue in the VFX lane and keep going; park needs-derek questions with the coordinator, and tell the coordinator when the lane is empty.
- Merged on 2026-11-05: #1641 (mystery gift "!", #1638) and the earlier #1374, #1375, #1392, #1505, #1508.
- Auto-merge on, waiting on CI: #1670 (Maple Muffin leaves, #1668), #1685 (lawn piece effects, `Effects/Lawn.luau`, part of #1283; add a coin sparkle if Design's lawn bonus gets a payout moment).
- Open: #1696 (gold sky tint on Golden and Rainbow Days, part of #1572).
- Next in the lane: the pity cat's client effects (#1572 section 1h: a gold beam at spawn, a puff when it is caught in another server), once Gameplay's PityService (#1586) sets the `PityCat` attribute.
- #1260 arbour glow: needs-derek for a live night check.
- #1562 money pop distance cap: UI-Engineer's.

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
