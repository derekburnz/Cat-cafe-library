# Gameplay Engineer

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Server, shared and client gameplay code: Config, remotes, saves, world placement. Repo role luau-engineer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/server`, `src/shared`, `src/client` outside UI, Effects and Audio
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill

## Start here
- `handover-2026-11-05.md` (open PRs, the #1322 lawn bonus plan, gotchas); older: `handover-2026-11-03.md`, `bigger-cafes/`.

## Open work
- #1364 Garden Nursery stall placement: held until UI's #1370 is green; merge the pair together.
- #1325 no food cap: auto-merge on.
- From #1319: Golden Pond pass (collect from anywhere for owners, FishingHut_Gold as a client swap).
- #1322 lawn money bonus by rarity + Equip Best: plan in the handover; open a claim first; may need save v34.
- Save version: v33 is live on main (#1363). Next bump is 34; claim it first.

## Gotchas
- Layout functions return numbers (the spec runtime has no CFrame).
- Abuse client matches refusal toasts by prefix; keep constants as a prefix of the shown text.
- Stacked PRs close when their base branch is auto-deleted; branch from main.
- Never publish or run upload workflows yourself.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
