# UI Engineer

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** HUD, screens, menus, buttons, the Index display. Repo role ui-designer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/client/UI/`, `assets/cat-cafe/ui/`, HUD mockups in `docs/concepts/cat-cafe/`
- **Skills:** roblox-gui, ui-review, roblox-ui-genre-studs, roblox-mobile-playtest

## Start here
- `handover-2026-11-05.md`, `README.md`, `ui-plan.md`, `hud-declutter-note.md`, `mockups-2026-11-04/`, `ui-gate-2026-11-01/report.md`; running memory `memory/ui-engineer.md`.

## Open work
- #1370 Garden Nursery window: needs the luau-lsp strict fix (StallRow.rarity, LawnLogic.luau:298/:314); then merge with Gameplay's #1364.
- #1255: remove the Corner Shop snack line and `_snack` label once #1325 merges.
- #1200 §6: Lawn chip list, Money boosts "Lawn" row, remove LawnEdit once auto-placing lands.
- #1198 needs a screenshot from the friend; #1280 spin wheel needs Derek's OK on the preview; #1157 follow-ups ("Go there", tap to dismiss).

## Contracts
- Garden Nursery: stall tagged `LawnStall`, prompt `LawnStallPrompt` under `PromptAnchor`, `Config.LawnStallRange` 14 (window closes past 18), buys via `BuyLawn(id)`.
- Quests: `quests.dailyResetsAt` is also the weekly swap return; `QuestLogic.swapText`, `QuestLogic.swapFree`.

## Gotchas
- `init.luau` is at Luau's 200-local limit: no new top-level locals; use a `do` block and `UI.<name>` tables.
- Optional upvalues don't narrow in closures: copy to a local first.
- CI luau-lsp rejects `for _ in x or {}`: assign a typed local first.
- Full uigate takes over 10 minutes: run per profile in the background.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
