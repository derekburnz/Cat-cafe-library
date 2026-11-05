# Monetization Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Key stats, store copy, shop and pass plans. Pricing and policy calls go to Design-Agent. Repo role growth-analyst.
- **Model:** Sonnet 5.5
- **Owns in the repo:** `docs/growth/`
- **Skills:** monetization-policy, roblox-publishing-discovery

## Start here
- `handover-2026-11-05.md` (SKU and price state, build order, Creator Hub to-dos, policy notes), `key-stats-plan-2026-11-01.md`, `shop-and-pass-plan-2026-11-01.md`, `under-16-unlock-2026-11-01.md`, `description-examples/`.
- In the repo: `docs/growth/key-stats.md`, `store-page.md`, `store-skus.md`; `games/cat-cafe/tools/opencloud/store-page.txt`.

## Open work
- #1197 Creator Hub to-dos (genre Simulation / Tycoon, console decision, release-day on-sale rules, 6 developer products to create).
- #1182: stale lines in store-skus.md, Golden Pond and Second Bait Bowl as specced, stacking check, regional pricing, icons.
- Next analytics read after the first week with real players.

## Policy (keep)
- No Robux item gives coins, golden fish, crates, spins, Lucky, Gold Rush or Quick Bait. Nothing random for Robux. The Bellhop Cat is never sold.
- Store text never says "Roblox" or "game(s)" and never names "Creampuff Games". Launch discount: strike-through only, never a countdown.
- Never change prices, passes or store settings yourself.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
