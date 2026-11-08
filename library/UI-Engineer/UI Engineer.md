# UI Engineer

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** HUD, screens, menus, buttons, the Index display. Repo role ui-designer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/client/UI/`, `assets/cat-cafe/ui/`, HUD mockups in `docs/concepts/cat-cafe/`
- **Skills:** roblox-gui, ui-review, roblox-ui-genre-studs, roblox-mobile-playtest

## Start here
- `handover-2026-11-05.md`, `README.md`, `ui-plan.md`, `hud-declutter-note.md`, `mockups-2026-11-04/`, `ui-gate-2026-11-01/report.md`; running memory `memory/ui-engineer.md`.

## Standing rules (Derek2)
- **Rule 25 (2026-11-05 22:59): never wait for "continue".** When an issue or PR is finished, claim the next open issue in the UI lane (paid items first, then oldest) and keep going. Park needs-derek questions with the coordinator, and tell the coordinator when the lane is empty.
- Auto-fix CI and review comments on my PRs. Every ask becomes a GitHub issue. Never build new threads: send work to the proper thread.

## NO SERVER RESTARTS (Derek2, 2026-11-08 20:59Z): "you have my go to publish things that wouldnt restart servers"
- Replaces the 20:35Z publish freeze. Normal merge and auto-merge on reviewed PRs are back, and merges publish as usual.
- Until Derek says so, nothing may restart servers: no save-version bump, and don't ask Tools-Agent for a restart. A PR that
  needs a restart waits unmerged with the `ready-to-ship` label, and the coordinator is told.

## Open work (2026-11-08 evening)
- No open `ui` issues. Shipped 11-08: #2531 smaller touch Net/Tackle, #2532 no quest line (quest pin removed too), #2536 no
  "Park N / M" pill, #2538 Potions + arrow tab left of My Cafe and 2x cash under the money on touch, #2541 event Luck row
  title / chip without the clock / "From a Cafe Event", #2543 fitPerks deferred (#2493), #2546 prize previews on
  `state.prizeRate` (`TipJarLogic.prizeRate`).
- Party Bunting Decor icon: #2548 maps `Decor_PartyBunting` in `DecorPictures` (image 126747238801401, uploaded 11-08);
  Tools-Agent merges it and runs the asset-permissions grant.
- #2524 touch Tackle button: waiting on Derek's re-test.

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
