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
- Merged by 2026-11-06 morning: #1641, #1670, #1685 (lawn), #1696, #1702, #1736, #1746 (pity cat), #1802 (Lost and Found bulb), #1805 (walker accessory), #1828 (Reduce Motion testing note), #1829 (`Effects/StoreBurst.play(card, kind)`, wired by UI-Engineer's #1835 on `PassShop.changed`; the pack and bundle kinds come with the store v2 cards).
- Lane empty as of 2026-11-06 07:15 UTC (no open vfx issues; #1483 and #1133 are done on VFX's side).
- Handed off: the booth's `_Bell` ring-wobble to Animation-Engineer (Effects/CampExtras is theirs). Garden trough butterflies wait on Model-Agent naming the troughs `_Flowers`.
- #1260 arbour glow: needs-derek for a live night check.
- #1562 money pop distance cap: UI-Engineer's.

## Budgets
- Camp glow: one PointLight per station, 0.6 over 7, at most 3 per player, 0.6 s fade, instant with Reduce Motion, off in Low performance. Lost and Found bulb: a Neon swap 0.6 s on and 0.6 s off, kept on with Reduce Motion and Low performance.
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
