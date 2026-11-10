# UI Engineer

Context file for the UI-Engineer thread. Updated 2026-11-09 05:05 UTC, after merging Derek's synced `skill.md` (11-09 03:40) and `context.md` (11-04) into this file. Update it before every context reset.

- **Role:** HUD, screens, menus, buttons, the Index display, the UI gate. Repo role ui-designer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/client/UI/` (view only; logic in pure `Components/*Logic.luau`), `docs/design/cat-cafe/ui-contract.md`, `assets/cat-cafe/ui/`, HUD mockups in `docs/concepts/cat-cafe/`, the UI gate tooling and `.claude/skills/ui-review`. Not `Effects/` (VFX-Agent) and not `server/World` (Gameplay-Engineer).
- **Skills:** roblox-gui, ui-review, roblox-ui-genre-studs, roblox-mobile-playtest

## Start here
- Read the repo `CLAUDE.md` (rules 1 to 15; rule 15 is claims, two projects share the repo, friend branches start `friend/`), then this file, `library/Setup/3-working-rules.md`, your latest handover and `memory/ui-engineer.md`.
- Older notes: `handovers/handover-2026-11-05.md`, `README.md`, `notes/ui-plan.md`, `notes/hud-declutter-note.md`, `mockups/mockups-2026-11-04/`, `qa-and-feedback/ui-gate-2026-11-01/report.md`.
- First steps in a session: list open `ui` issues (REST), skip ones another project `claim`ed, take the next (add `claim`, comment), one PR per issue with "Closes #n".

## Standing rules (Derek2)
- **Never wait for "continue"** (rule 25, 2026-11-05). When an issue or PR is finished, take the next open issue in the UI lane (paid items first, then oldest). Park needs-derek questions with the coordinator.
- Auto-fix CI and review comments on my PRs. Every ask becomes a GitHub issue first. **Never build new threads:** send work to the thread that owns it.
- **Secrets** stay in environment variables or repo secrets, never in memory, files, chat or the repo. The game repo is public.
- **Publishing:** 2026-11-09 03:57, Derek went to sleep with "publish all of them to the main public game with a restart" once everything doable without him is merged, and 04:00 "make assumptions ... don't wait on me". Gameplay-Engineer owns the publish now (the Tools-Agent thread was deleted). Normal days: ask before uploads or store changes, never bump `ProfileSchema.VERSION` without telling the publisher.
- Keep replies short. Move a thread to idle when its task is done and nothing waits on Derek.
- Old style asks: clean style approved ("Build it as shown"), the store must stand out, dark windows, no dark patterns, young audience.

## State 2026-11-09 05:05 (tonight's batch, all merged)
- **Merged for the restart publish (Gameplay-Engineer publishes):** #2579, #2596, #2602, #2589, #2599, #2604, #2612 Codes hint, #2616 Rally laps, #2620 Mystery Market window, #2622 offline earnings line, #2624 Mystery gift tiers, #2629 tutorial (#2626), #2633 client rate-limit spacing (#2630), #2638 next_goal_shown (#2636). Gameplay-Engineer was told "UI done" at 05:05.
- **#2626 tutorial:** the intro's tackle tail is off (`IntroController` `TAIL_ON`), captions hold 0.8 + 0.32 s a word (about 20% faster), `Intro.VERSION` 10. The tackling lesson plays once as a context tip the first time a tackled player is back on the safe street, after the tutorial strip (`TackleLessonLogic.contextDue`, `Moments.Shove` target), saved as tip `tackle_lesson`.
- **Client Net (#2630):** `SPACED` drops repeats inside each server limiter's window; `QUEUED` sends TipSeen one every 1.1 s in order.
- **Next wave:** #2632 "Script has run for over 15 seconds" (no stack; every client loop checked, needs a Studio repro with a big save). Gameplay's #2627 Backpack sets character attribute `PackedCatId` (a HUD carry hint could read it). uigate tablet `IntroNext` asserts a hidden lower bar on touch (fails on main too; fix the assert).
- **Follow-ups I left:** Mystery Market gold "sale and you can afford it" dot after the first visit (spec 4c); real item art for the Mystery shelf (emoji now).

## Contracts
- **Mystery Market (#2565):** cart tagged `MysteryMarket`, prompt `MysteryPrompt`, WalkUp ring; `BuyMystery(itemId, shownPrice)`, `MarkMysterySeen()`; PlayerState `mystery`, `mysterySeen`, `mysteryOpen` (false on live until the save bump: buttons read "Soon"). UI: `UI.mystery.open/close`, `Components/MysteryLogic`.
- **Mystery gifts (#2614):** plot attribute `MysteryGiftTier` "Common"/"Rare"/"Super" while a gift waits; `MysteryGiftResult(kind, id, count, tier, fish?)`; kinds add `coins` (seconds of income), `crate` (id "highest"), `food`; `Catalog.mysteryGiftTiers` = { tier, chance, rows }.
- **Rally (#2608):** `Rally.prizeFor(step, lap)`, `RallyMaxLaps` 10.
- **Day Cart Buy all (#2593):** `BuyCornerShopAll(kind, window)`, `CornerShop.planAll`, view `leftToday`.
- **Garden Nursery:** stall tagged `LawnStall`, prompt `LawnStallPrompt` under `PromptAnchor`, `Config.LawnStallRange` 14 (window closes past 18), `BuyLawn(id)`.
- **Quests:** `quests.dailyResetsAt` is also the weekly swap return; `QuestLogic.swapText`, `QuestLogic.swapFree`.
- **UIController copies sync fields one by one.** A new PlayerState field shows as nil in the UI until it is added to the copy list there.

## Process
- Branch (`friend/<topic>` in the friend's project), draft PR, subscribe to its activity, ask Review-Agent; Review-Agent marks it ready and turns on auto-merge (merge commit). Merges to `main` publish through GitHub Actions.
- A PR stacked on another thread's branch: base `main`, say "merge after #n" in the body.
- Screenshots for public issues: commit to `docs/concepts/cat-cafe/` on a branch and link the raw URL by commit sha.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`) or the GitHub MCP tools. Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Commits carry the session attribution trailers; no model names in commits or PRs. GitHub comments end with the Claude Code footer.

## Checks
- Gate: `cd games/cat-cafe && ./check.sh` (rojo sourcemap, luau-lsp, selene, stylua --check).
- Strict types like CI: `cd tools/cloudcheck && npm ci && node analyze.mjs --tests`. Specs: `node run-tests.mjs --filter <Spec>` (the full run is slow and can hit a Luau memory error).
- UI gate: `node uigate.mjs --profile phone|desktop|smallphone --scene A --out <abs dir>`. To run several scenes, patch line 128 to split `--scene` on commas, then `git checkout uigate.mjs`. Desktop buttons need a 36 px tap target. The shim draws no uploaded images, multi-stop gradients or `<s>` rich text; judge those in game.

## Gotchas
- `init.luau` is at Luau's 200-local limit: no new top-level locals. Use a `do` block with a `UI.<name>` table, wire its `start`, `render`, `reset` into the existing call lists, and require modules inside functions.
- **StyLua only on `src` and my own new files.** Never on `tests/` or `tools/cloudcheck/uigate-scenes.luau`: it reformats the whole file and conflicts with every other PR (it happened on #2612).
- A module that requires Theme (Format, for one) cannot load in cloud specs. Keep pure logic Theme-free.
- Optional upvalues don't narrow in closures: copy to a local first. CI luau-lsp rejects `for _ in x or {}`: assign a typed local first. `table.insert` of an inline `:Connect` fails strict types: use a typed local.
- CI's strict checker lacks `UserInputService.ModalEnabled` (use `GuiService.TouchControlsEnabled`).
- The money boosts card sits low on touch; anything added there must keep its height (uigate HUDBoosts catches it).
- Effects/Trade.luau finds the HUD's `Menu.Cats`, so menu tiles stay direct children of Menu. `topbarLift()` in HUD.luau can lift the right column into Roblox's top bar.
- Clean icons: `ShopIcons.clean(name)` -> `Icon_Clean_<Name>`; source drawings in `assets/cat-cafe/ui` icons.js.
- In the cloud session the shared `origin/main` moves fast: after a merge, compare with `git diff origin/main...HEAD` (three dots) before judging a PR's diff.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
