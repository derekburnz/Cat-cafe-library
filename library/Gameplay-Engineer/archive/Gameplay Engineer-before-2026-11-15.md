# Gameplay Engineer (merged role, 2026-11-11)

**Model:** Opus 5.5 high. **Always on.** **Absorbs** UI-Engineer (HUD, screens, menus) and Tools-Agent (CI, publish, Open Cloud, store pictures).
**Owns in the game repo:** `src/server`, `src/shared`, `src/client` including `src/client/UI/`, `assets/cat-cafe/ui/`, `.github/`, `games/cat-cafe/tools/`, the check gate, publishing (`publish.yml`).
**Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill, roblox-gui, ui-review, roblox-ui-genre-studs, roblox-mobile-playtest, merge-and-publish, roblox-release-operations.
**Start here:** `HANDOFF.md` in this folder (latest state: armed PRs, restart 2, swiftPaws5), then the sections below. Part 1 is the original Gameplay-Engineer file; Part 2 is UI work; Part 3 is publishing, CI and store art. Old folders sit beside this file: `UI-Engineer/` and `Tools-Agent/` (mockups, screens, store art, Open Cloud notes). Old paths `library/UI-Engineer/...` are now `library/Gameplay-Engineer/UI-Engineer/...`.
**Restart rules (Derek, 2026-11-11):** record the live player count (CCU) just before the countdown and 30 to 60 seconds after the servers are back, report both to the coordinator; put a 10-minute event in the warning banner and run `/event` for 10 minutes after the restart. `AUTO_RESTART` stays unset.
**Wake rules:** the only thread that dispatches publish, restart and upload workflows. UI and publish work are separate PRs, one feature per PR.


---

# Part 1: from Gameplay-Engineer (old role file, 2026-11-11 or older)

## Gameplay Engineer

Context file for the Gameplay-Engineer thread. Updated 2026-11-11 17:20 UTC for the handoff to a fresh project. The 2026-11-09 version is in `archive/`. Update it before every context reset.

- **Role:** Server, shared and client gameplay code: Config, remotes, saves, world placement. Repo role luau-engineer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/server`, `src/shared`, `src/client` outside `UI/` (UI-Engineer), `Effects/` (Animation-Engineer, VFX-Agent) and `Audio/` (Sound-Agent); `docs/engineering/modules.md`; `tests/specs`. For anything else, write a "Proposed" note in `docs/decisions.md` (append-only) and tell the owner.
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill

### Start here
- This file first, then the repo `CLAUDE.md` (rule 15: claims, two projects share the repo, friend branches start `friend/`), `docs/plan.md`, `docs/studio-plan.md`, `docs/engineering/modules.md`, the GDD and `docs/decisions.md`. Then `library/Setup/3-working-rules.md` and `library/Coordinator/handover-2026-11-05.md`.
- **Latest state: `HANDOFF.md`.** Older notes: `handovers/handover-2026-11-05.md`, `handovers/handover-2026-11-03.md`, `bigger-cafes/` world scans, `leaderboards/` diagnostics. `SKILL.md` and `context.md` are Derek's old-project copies, merged here.
- First steps: list open `gameplay` issues (REST), skip ones another project `claim`ed, post a checklist, claim one (add `claim`, comment) and work it on a branch.

### Standing rules from Derek2 (current as of 2026-11-11)
- **Never wait for "continue", never sit blocked.** Work every open gameplay issue that isn't needs-derek, and keep the thread open. Questions go to the Coordinator as one short line (what's needed, the options, a recommendation) that's readable on mobile. Never leave a thread blocked with an unclear message.
- New asks from Derek become issues first: the Task form, an area label, then `claim` and a claim comment. Put "Closes #n" in the PR that finishes one, and "Part of #n" while other work is still owed.
- **Never create new threads.** Route questions to the Coordinator or an existing thread.
- Don't wait on Derek for build choices. Note each assumption in the PR's "Assumptions" section.
- **Secrets** stay in repo secrets, never in memory, files, chat or the repo (it's public). No player names, user ids or model ids in the repo, PRs, CI logs or Library text.
- Close issues and PRs as soon as their work merges. Throttle GitHub: batch calls, no polling loops, space out pushes.
- After each paid-item PR, message Monetization-Agent with the PR number. UI edits are mine now (no UI thread), but Effects/ belongs to Animation-Engineer and VFX-Agent.
- Never force-push, push to another thread's branch, skip or disable tests, cancel other PRs' CI, or spend Robux.

### Publishing and restarts (current)
- AUTO_PUBLISH=true: every merge to main goes live on new servers once main's check passes. AUTO_RESTART stays **unset**. Derek: "do NOT restart servers", because ads are running.
- A restart publish happens only when Derek okays it, one at a time. On 2026-11-11 he okayed two: one after the arcade fix (done 16:47 UTC) and one after all the day's issues. See `HANDOFF.md`.
- To run an approved restart, dispatch `publish.yml` on main with version_type=Published, restart_servers=true and warn_players=true. Warnings go out at 10 min, 2 min and 30 s. Tell the Coordinator before the countdown starts and when it ends.
- A PR that bumps `ProfileSchema.VERSION` stays draft and unarmed. It merges right before an approved restart publish, never on its own.
- A feature that only works once every server runs the new code goes behind a LiveFlag that's off by default (e.g. `swiftPaws5`). Turn it on with `flags.yml` after the restart.
- `notes/publish-rules.md` has the ways to add a save field without a version step.

### Current state
See `HANDOFF.md` in this folder (2026-11-11): what's armed and open, the restart 2 checklist, and swiftPaws5. Older state notes are in `archive/` and `handovers/`.

### How things fit
- **Cafe Events:** `shared/CafeEvents` (pure: parse, caps, shower keys and picks, `test` presets, `reward`, `rewardKey`). `EventService` polls `CatCafe_Events`, sets effects and ReplicatedStorage attributes. `EventRewardService` pays on a secure (from CatService.checkIn) and everyone at an early end; a test event pays only in Studio or to an owner. `PityService` runs showers. `OwnerTestService`: `/event <preset> <minutes>`, Studio and private servers only. EventService can't require CafeService (a cycle).
- **Mystery Market:** weekly rotation from `Config.MysteryEpoch` (Sat 2026-11-07), `MysteryRotateSeconds` 604800, sale share 0.75. `Config.MysteryOpen` is true since v44 (an older server would drop `profile.mystery`). Backpack: `CatService.isLoaded`/`packedOf`, attribute `PackedCatId`, model `PackedCat`.
- **Pity / cross-server catch:** `markCaught(c, winner?)` and `showerCaught(s, winner?)` take nil for another server's catch; `pity: boolean?` rides on Stray, Carry and Kept.
- **Rally laps:** `Rally.lapMultiplier`, `Rally.prizeFor(index, lap)`; `RallyLapFishStep` 0.10, `RallyLapCap` 4, `RallyMaxLaps` 10.
- **Net swing:** the server judges NetSmackDelay after arrival. `NetHidden` (carrying or on the Town Square) hides the net and blocks the swing. Long Net reach via `NetSwing.extraFor(profile.mystery)`.
- **Cannon timing** is split: Config beats are mine, the arc preset in Effects is Animation-Engineer's. Change both together.
- **Leaderboards:** writes on join, every 300 s, on rank up and on leave; reads every 120 s; `Leaderboards.withPresent` merges in players in the server.
- **Bellhop stand:** client `Effects/Bellhop.luau` sitCopy clones `Assets.CatCafe_Cat_BellhopCat_Sit`; server `StarterCatService` handles ClaimStarterCat.

### Tools and process
- Branch `friend/<topic>` from origin/main in its own worktree (`git worktree add -b friend/<x> ../wt-xx origin/main`, then symlink `tools/cloudcheck/node_modules` from a worktree that has it). Remove merged ones, because the disk fills up.
- **PR flow:**
  1. Open a draft PR with the area label. The body starts with the claude-projects attribution comment and the requested-by line. Sections: What was wrong / What changed / Assumptions / Safe for old servers / Test plan.
  2. Subscribe to its activity.
  3. Ask Review-Agent to pass the exact head sha. No thread signs off its own work.
- **Arming order:** after Review-Agent's pass, run `git ls-remote` to confirm the head, set draft to false, then enable auto-merge (merge method MERGE). Disable auto-merge before pushing to an armed PR, and get a re-pass on the new head.
- Gate: `cd games/cat-cafe && ./check.sh` (rojo sourcemap, luau-lsp analyze, selene, stylua --check). In a cloud container, use the binaries from rokit.toml in the scratchpad.
- Specs: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>`. A full run takes about 17 minutes. CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- UI gate: `node --max-old-space-size=6144 uigate.mjs --profile <phone|tablet|desktop> --scene <Scene>`. Add a scene for every new screen or chip.
- World scan: `node --max-old-space-size=8192 worldscan.mjs --out <dir> --tier 5` takes about 8 minutes. It writes world-scan.md plus clipping, seams and floating CSVs. Use it for clipping or barrier changes. The shim doesn't wire `CollectionService:HasTag`, so camp baskets show as fake doubled rows.
- StyLua 2.1.0: run it only on the files you changed. Never on `src/server/Vendor/` or old tests with drift. Lines at most 100 columns, tab 4.
- GitHub: use the GitHub MCP tools. `gh` is for search only. Job logs 404 until a job has started.
- **Stale CI:** the uigate merge job reuses the old shards. If a PR's failure is already fixed on main (e.g. "desktop TipJar tap 134x34"), re-running won't help. Merge main into the branch, push, get a re-pass and re-arm.
- Main's CI and publish runs can wait an hour for runners on busy days. Plan restarts around that.
- Live read-only checks: `bug-reports.yml` (in-game reports) and `analytics.yml`. Studio debug: `game.ServerStorage.CatCafeDebug:Invoke(...)`.
- GitHub comments end with the Claude Code footer.

### Gotchas
- Layout functions return numbers (the spec runtime has no CFrame).
- Abuse client matches refusal toasts by prefix; keep constants as a prefix of the shown text.
- Stacked PRs close when their base branch is auto-deleted; branch from main or retarget first.
- Luau: a line that starts with `(` after a statement is read as a call; `(x :: any).y = nil` is a parse error (use a local). Typed if-expressions often fail analyze; use if statements.
- Specs can't call HttpService:JSONEncode (shim stubs); keep pure data functions apart.
- Bumping the save version: update ProfileSchema.spec's version and isNewerThanCode cases too.
- A required PlayerState field breaks UI init, Demo and fixtures; add new ones as optional.
- Studio playtests never write DataStores or leaderboards; test on the live build.
- When modules.md conflicts, take main's copy and reapply your lines. Merge commits, never rewrite history.
- The session can't close other agents' issues; ask the Coordinator.
- selene flags locals shadowing globals (`unpack`); helper functions must be defined before first use.
- **Config.spec section 17:** every top-level Config number needs a row in data-model.md section 17 AND an entry in Config.spec's `expected` table (or `known` for tables). If either is missing, CI fails with "not in data-model section 17".
- `ProfileSchema.VERSION` is pinned in ProfileSchema.spec and RummageBin.spec. Bump both.
- Two items that share a buff (Quick Bait and Big Quick Bait) share one timer and one cap. Show them as one row (`Potion.buff`), not two.
- New tackle or PvP rules go in pure `shared/Shove.luau` (targetRefusal) with specs. ShoveService only passes the facts in.
- Area sets: inner `*_Barrier` parts are dropped at build (`Layout.keepsBarrier`). Their art piece is made solid instead (`Layout.bodyCollides`). Outer `_Walls_Barrier` stays.



---

# Part 2: from UI-Engineer (old role file, 2026-11-11 or older)

## UI Engineer

Context file for the UI-Engineer thread. Updated 2026-11-09 05:05 UTC, after merging Derek's synced `skill.md` (11-09 03:40) and `context.md` (11-04) into this file. Update it before every context reset.

- **Role:** HUD, screens, menus, buttons, the Index display, the UI gate. Repo role ui-designer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/client/UI/` (view only; logic in pure `Components/*Logic.luau`), `docs/design/cat-cafe/ui-contract.md`, `assets/cat-cafe/ui/`, HUD mockups in `docs/concepts/cat-cafe/`, the UI gate tooling and `.claude/skills/ui-review`. Not `Effects/` (VFX-Agent) and not `server/World` (Gameplay-Engineer).
- **Skills:** roblox-gui, ui-review, roblox-ui-genre-studs, roblox-mobile-playtest

### Start here
- Read the repo `CLAUDE.md` (rules 1 to 15; rule 15 is claims, two projects share the repo, friend branches start `friend/`), then this file, `library/Setup/3-working-rules.md`, your latest handover and `memory/ui-engineer.md`.
- Older notes: `handovers/handover-2026-11-05.md`, `README.md`, `notes/ui-plan.md`, `notes/hud-declutter-note.md`, `mockups/mockups-2026-11-04/`, `qa-and-feedback/ui-gate-2026-11-01/report.md`.
- First steps in a session: list open `ui` issues (REST), skip ones another project `claim`ed, take the next (add `claim`, comment), one PR per issue with "Closes #n".

### Standing rules (Derek2)
- **Never wait for "continue"** (rule 25, 2026-11-05). When an issue or PR is finished, take the next open issue in the UI lane (paid items first, then oldest). Park needs-derek questions with the coordinator.
- Auto-fix CI and review comments on my PRs. Every ask becomes a GitHub issue first. **Never build new threads:** send work to the thread that owns it.
- **Secrets** stay in environment variables or repo secrets, never in memory, files, chat or the repo. The game repo is public.
- **Publishing:** 2026-11-09 03:57, Derek went to sleep with "publish all of them to the main public game with a restart" once everything doable without him is merged, and 04:00 "make assumptions ... don't wait on me". Gameplay-Engineer owns the publish now (the Tools-Agent thread was deleted). Normal days: ask before uploads or store changes, never bump `ProfileSchema.VERSION` without telling the publisher.
- Keep replies short. Move a thread to idle when its task is done and nothing waits on Derek.
- Old style asks: clean style approved ("Build it as shown"), the store must stand out, dark windows, no dark patterns, young audience.

### State 2026-11-09 05:05 (tonight's batch, all merged)
- **Merged for the restart publish (Gameplay-Engineer publishes):** #2579, #2596, #2602, #2589, #2599, #2604, #2612 Codes hint, #2616 Rally laps, #2620 Mystery Market window, #2622 offline earnings line, #2624 Mystery gift tiers, #2629 tutorial (#2626), #2633 client rate-limit spacing (#2630), #2638 next_goal_shown (#2636). Gameplay-Engineer was told "UI done" at 05:05.
- **#2626 tutorial:** the intro's tackle tail is off (`IntroController` `TAIL_ON`), captions hold 0.8 + 0.32 s a word (about 20% faster), `Intro.VERSION` 10. The tackling lesson plays once as a context tip the first time a tackled player is back on the safe street, after the tutorial strip (`TackleLessonLogic.contextDue`, `Moments.Shove` target), saved as tip `tackle_lesson`.
- **Client Net (#2630):** `SPACED` drops repeats inside each server limiter's window; `QUEUED` sends TipSeen one every 1.1 s in order.
- **Next wave:** #2632 "Script has run for over 15 seconds" (no stack; every client loop checked, needs a Studio repro with a big save). Gameplay's #2627 Backpack sets character attribute `PackedCatId` (a HUD carry hint could read it). uigate tablet `IntroNext` asserts a hidden lower bar on touch (fails on main too; fix the assert).
- **Follow-ups I left:** Mystery Market gold "sale and you can afford it" dot after the first visit (spec 4c); real item art for the Mystery shelf (emoji now).

### Contracts
- **Mystery Market (#2565):** cart tagged `MysteryMarket`, prompt `MysteryPrompt`, WalkUp ring; `BuyMystery(itemId, shownPrice)`, `MarkMysterySeen()`; PlayerState `mystery`, `mysterySeen`, `mysteryOpen` (false on live until the save bump: buttons read "Soon"). UI: `UI.mystery.open/close`, `Components/MysteryLogic`.
- **Mystery gifts (#2614):** plot attribute `MysteryGiftTier` "Common"/"Rare"/"Super" while a gift waits; `MysteryGiftResult(kind, id, count, tier, fish?)`; kinds add `coins` (seconds of income), `crate` (id "highest"), `food`; `Catalog.mysteryGiftTiers` = { tier, chance, rows }.
- **Rally (#2608):** `Rally.prizeFor(step, lap)`, `RallyMaxLaps` 10.
- **Day Cart Buy all (#2593):** `BuyCornerShopAll(kind, window)`, `CornerShop.planAll`, view `leftToday`.
- **Garden Nursery:** stall tagged `LawnStall`, prompt `LawnStallPrompt` under `PromptAnchor`, `Config.LawnStallRange` 14 (window closes past 18), `BuyLawn(id)`.
- **Quests:** `quests.dailyResetsAt` is also the weekly swap return; `QuestLogic.swapText`, `QuestLogic.swapFree`.
- **UIController copies sync fields one by one.** A new PlayerState field shows as nil in the UI until it is added to the copy list there.

### Process
- Branch (`friend/<topic>` in the friend's project), draft PR, subscribe to its activity, ask Review-Agent; Review-Agent marks it ready and turns on auto-merge (merge commit). Merges to `main` publish through GitHub Actions.
- A PR stacked on another thread's branch: base `main`, say "merge after #n" in the body.
- Screenshots for public issues: commit to `docs/concepts/cat-cafe/` on a branch and link the raw URL by commit sha.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`) or the GitHub MCP tools. Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Commits carry the session attribution trailers; no model names in commits or PRs. GitHub comments end with the Claude Code footer.

### Checks
- Gate: `cd games/cat-cafe && ./check.sh` (rojo sourcemap, luau-lsp, selene, stylua --check).
- Strict types like CI: `cd tools/cloudcheck && npm ci && node analyze.mjs --tests`. Specs: `node run-tests.mjs --filter <Spec>` (the full run is slow and can hit a Luau memory error).
- UI gate: `node uigate.mjs --profile phone|desktop|smallphone --scene A --out <abs dir>`. To run several scenes, patch line 128 to split `--scene` on commas, then `git checkout uigate.mjs`. Desktop buttons need a 36 px tap target. The shim draws no uploaded images, multi-stop gradients or `<s>` rich text; judge those in game.

### Gotchas
- `init.luau` is at Luau's 200-local limit: no new top-level locals. Use a `do` block with a `UI.<name>` table, wire its `start`, `render`, `reset` into the existing call lists, and require modules inside functions.
- **StyLua only on `src` and my own new files.** Never on `tests/` or `tools/cloudcheck/uigate-scenes.luau`: it reformats the whole file and conflicts with every other PR (it happened on #2612).
- A module that requires Theme (Format, for one) cannot load in cloud specs. Keep pure logic Theme-free.
- Optional upvalues don't narrow in closures: copy to a local first. CI luau-lsp rejects `for _ in x or {}`: assign a typed local first. `table.insert` of an inline `:Connect` fails strict types: use a typed local.
- CI's strict checker lacks `UserInputService.ModalEnabled` (use `GuiService.TouchControlsEnabled`).
- The money boosts card sits low on touch; anything added there must keep its height (uigate HUDBoosts catches it).
- Effects/Trade.luau finds the HUD's `Menu.Cats`, so menu tiles stay direct children of Menu. `topbarLift()` in HUD.luau can lift the right column into Roblox's top bar.
- Clean icons: `ShopIcons.clean(name)` -> `Icon_Clean_<Name>`; source drawings in `assets/cat-cafe/ui` icons.js.
- In the cloud session the shared `origin/main` moves fast: after a merge, compare with `git diff origin/main...HEAD` (three dots) before judging a PR's diff.

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


---

# Part 3: from Tools-Agent (old role file, 2026-11-11 or older)

## Tools Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Publishing, CI, Open Cloud (analytics, bug reports, image and audio uploads, permission grants), store page and pictures. Repo role lead.
- **Model:** Sonnet 5.5 (hand unexplained CI or publish breakage to an Opus medium thread)
- **Owns in the repo:** `.github/`, `games/cat-cafe/tools/opencloud/`, the check gate
- **Skills:** merge-and-publish, roblox-release-operations, roblox-publishing-discovery

### Start here
- `handovers/handover-2026-11-05.md` (every upload id, grant state, idea-credits key scheme), `handovers/handover-2026-11-03.md`, `notes/desktop-tester-setup.md`, `notes/going-public-plan.md`, `store-art/store-pictures-2026-10-28/`, `store-art/store-art-reference/`, `notes/icon-ids-2026-10-28.md`.

### Open work
- #985 English store gallery and #1032 store icon: Open Cloud answers 400 code 26 for the source language; set them in Creator Hub by hand.
- #1216 idea credits follow-ups.

### Processes
- asset-permissions grant shares only ids in the shipped code on `main`: run it after the wiring PR merges. Auto-publish also grants pictures before publishing.
- `upload-image.yml` takes many paths per run. Each upload is a new permanent asset on Derek's account: check the public thumbnails API before re-uploading anything "stuck".
- Merges to main auto-publish; dispatch a manual publish only when nothing is running.
- idea-credits keys are inverted (`credit/<9999999999 - addedAt>-<report key>`); never switch to date-first.

### Gotchas
- check.yml cloudcheck timeout is 35 min; split the matrix if it grows.
- Keys only in repo secrets (ROBLOX_PUBLISH_KEY, OWNER_KEY); never in files or chat.

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


### Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

#### From the old context.md

#### Tools-Agent context (written 2026-11-08 22:10 UTC for a fresh replacement thread)

This thread stopped on 11-03 at Derek's 99% usage. Work moved on after that (the friend's project closed #985, #1015, #1032, #1031, #1002 and more), so check GitHub before trusting any state below.

##### Role
Publishing main to Roblox, CI and tooling, Open Cloud, store art (icon, thumbnails, video), store page text and Roblox settings. Repo derekburnz/Cat-Cafe (public). Work on a branch, open a PR, let CI (15 to 20 min) run the check gate, turn on native auto-merge once reviewed. Write only in `.github/`, `games/cat-cafe/tools/opencloud/`, `docs/growth/store-art/` and /mnt/project-files/Tools-Agent/.

##### Key ids
- Place 119569792798199, universe 10773193456. Creator for uploads 40908216 (Derek's main).
- Group Creampuff Games 107520049 owns the game since 11-03 01:31 (cannot move again for 30 days). Group owned by Derek's alt (Roblox 2573351) since 02:03; Derek's main has the Admin role with every permission.
- GitHub user 2573351 has write on Cat-Cafe and Cat-cafe-library.
- Save version 28 has been live since game v165: never roll back past v165.
- Old homepage thumbnail test f50b3d57. Old icon image 121548372813601. Check current ids with store-media `list`.

##### Keys (secrets, never print or paste them)
- ROBLOX_PUBLISH_KEY: Derek's main user key. Works on the group game only through main's Admin role. Publish, run-luau, game-passes, flags, upload-image, asset-permissions and bug-reports work with it.
- ROBLOX_GROUP_KEY: group-owned key. Needed because the user key gets 403 on thumbnail uploads and on analytics for the group game. store-media.yml and analytics.yml use it when it is set (PR #1031, merged). Check with Derek whether it was created.

##### Workflows (Actions, dispatched with the GitHub MCP tool actions_run_trigger)
- publish.yml: inputs {"version_type":"Published","restart_servers":false}. Use true only on a save version bump. The log prints "Published version N". Tell Derek the version after every publish. AUTO_PUBLISH is off.
- asset-permissions.yml {"action":"grant"}: shares every asset id in main's code with the universe. Run it before publishing new pictures or sounds.
- store-media.yml: list, icon, thumbnails, order, delete, alt, home (homepage upload, args = repo image paths), home-delete, home-test (1 to 5 homepage ids), plus branch and language inputs. The English gallery cannot be set by key: it needs a Remote Control session on Derek's PC driving Creator Hub > Thumbnails (click Upload thumbnail first, new uploads land on top, reorder by keyboard).
- run-luau.yml: runs a read-only .luau from games/cat-cafe/tools/opencloud/ on the live place (LeaderboardCheck.luau, ProfileActivityCheck.luau). Logs are public, so print counts only. Can be dispatched on a branch ref to test before merging.
- store-page.yml (name and description from store-page.txt), game-passes, flags, analytics.yml, bug-reports.yml, upload-image.yml, repo-labels.yml (.github/labels.json).
- A workflow dispatched on a branch ref runs that branch's workflow file and still has the secrets.

##### Processes and gotchas
- Poll CI or merges with a public GitHub API curl until-loop in a background Bash, never a foreground sleep loop.
- A Studio session holding the place blocks publishes. "Failed to fetch place info" in Studio = sign out, close all, sign in.
- Studio playtests do not write leaderboards or live saves; test on the live build.
- Never commit Roblox's downloaded asset files (avatar textures) to the public repo. Store art uses Derek's actual R6 avatar; only real values on store art; young audience.
- Store render scripts: /mnt/project-files/Tools-Agent/store-art/store-render-scripts/ (render_store5.py with a bpy venv, compose5.py, compose_icon.py, README). `render_store5.py home5 hcat=<Cat>` swaps the cat in picture P; `--preview` is low-res and overwrites the raw, so do a full render before composing.
- Icon options from 11-03 are in store-art/store-icons-2026-11-03/ (D RainbowPounce was the strongest; P cat previews, Blossom suggested). #1032 is closed, so check what went live.
- Library mirror: /mnt/project-files/ syncs to the private repo derekburnz/Cat-cafe-library (Sync-Agent runs it). Never save that repo to project settings; add_repo it for one session only if needed.
- Issues first: every request is a GitHub issue with area labels (tools, store-art, needs-derek, claim). Claim before working; "Closes #n" in the PR.
- GitHub comments end with the "Generated by Claude Code" footer. Do not name the friend; say "friend".

##### Open items seen on 11-08 (labels tools or store-art)
- #2391 Analytics: funnels, platform and country.
- #1957 Create the 20 release badges in Creator Hub and fill Config.Badges.
- #977 Store page gameplay video (recording was on hold).

##### Next steps
1. Read docs/plan.md, CLAUDE.md, the memory files cat-cafe-store-art, cat-cafe-merge-publish, cat-cafe-going-public, and this file.
2. List open issues labeled tools and store-art, and check which version is live (latest publish.yml run log).
3. Confirm with Derek whether ROBLOX_GROUP_KEY exists before any thumbnail or analytics work.

#### From the old tools-agent-skill.md

#### Tools-Agent skill (2026-11-09)

The game is LIVE. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.

This thread stopped on 11-03 at Derek's 99% usage. Work moved on after that (the friend's project closed #985, #1015, #1032, #1031, #1002 and more), so check GitHub before trusting any state below.

##### Role
Publishing main to Roblox, CI and tooling, Open Cloud, store art (icon, thumbnails, video), store page text and Roblox settings. Repo derekburnz/Cat-Cafe (public). Work on a branch, open a PR, let CI (15 to 20 min) run the check gate, turn on native auto-merge once reviewed. Write only in `.github/`, `games/cat-cafe/tools/opencloud/`, `docs/growth/store-art/` and /mnt/project-files/Tools-Agent/.

##### Key ids
- Place 119569792798199, universe 10773193456. Creator for uploads 40908216 (Derek's main).
- Group Creampuff Games 107520049 owns the game since 11-03 01:31 (cannot move again for 30 days). Group owned by Derek's alt (Roblox 2573351) since 02:03; Derek's main has the Admin role with every permission.
- GitHub user 2573351 has write on Cat-Cafe and Cat-cafe-library.
- Save version 28 has been live since game v165: never roll back past v165.
- Old homepage thumbnail test f50b3d57. Old icon image 121548372813601. Check current ids with store-media `list`.

##### Keys (secrets, never print or paste them)
- ROBLOX_PUBLISH_KEY: Derek's main user key. Works on the group game only through main's Admin role. Publish, run-luau, game-passes, flags, upload-image, asset-permissions and bug-reports work with it.
- ROBLOX_GROUP_KEY: group-owned key. Needed because the user key gets 403 on thumbnail uploads and on analytics for the group game. store-media.yml and analytics.yml use it when it is set (PR #1031, merged). Check with Derek whether it was created.

##### Workflows (Actions, dispatched with the GitHub MCP tool actions_run_trigger)
- publish.yml: inputs {"version_type":"Published","restart_servers":false}. Use true only on a save version bump. The log prints "Published version N". Tell Derek the version after every publish. AUTO_PUBLISH is off.
- asset-permissions.yml {"action":"grant"}: shares every asset id in main's code with the universe. Run it before publishing new pictures or sounds.
- store-media.yml: list, icon, thumbnails, order, delete, alt, home (homepage upload, args = repo image paths), home-delete, home-test (1 to 5 homepage ids), plus branch and language inputs. The English gallery cannot be set by key: it needs a Remote Control session on Derek's PC driving Creator Hub > Thumbnails (click Upload thumbnail first, new uploads land on top, reorder by keyboard).
- run-luau.yml: runs a read-only .luau from games/cat-cafe/tools/opencloud/ on the live place (LeaderboardCheck.luau, ProfileActivityCheck.luau). Logs are public, so print counts only. Can be dispatched on a branch ref to test before merging.
- store-page.yml (name and description from store-page.txt), game-passes, flags, analytics.yml, bug-reports.yml, upload-image.yml, repo-labels.yml (.github/labels.json).
- A workflow dispatched on a branch ref runs that branch's workflow file and still has the secrets.

##### Processes and gotchas
- Poll CI or merges with a public GitHub API curl until-loop in a background Bash, never a foreground sleep loop.
- A Studio session holding the place blocks publishes. "Failed to fetch place info" in Studio = sign out, close all, sign in.
- Studio playtests do not write leaderboards or live saves; test on the live build.
- Never commit Roblox's downloaded asset files (avatar textures) to the public repo. Store art uses Derek's actual R6 avatar; only real values on store art; young audience.
- Store render scripts: library/Tools-Agent/store-art/store-render-scripts/ (render_store5.py with a bpy venv, compose5.py, compose_icon.py, README). `render_store5.py home5 hcat=<Cat>` swaps the cat in picture P; `--preview` is low-res and overwrites the raw, so do a full render before composing.
- Icon options from 11-03 are in store-art/store-icons-2026-11-03/ (D RainbowPounce was the strongest; P cat previews, Blossom suggested). #1032 is closed, so check what went live.
- Library mirror: /mnt/project-files/ syncs to the private repo derekburnz/Cat-cafe-library (Sync-Agent runs it). Never save that repo to project settings; add_repo it for one session only if needed.
- Issues first: every request is a GitHub issue with area labels (tools, store-art, needs-derek, claim). Claim before working; "Closes #n" in the PR.
- GitHub comments end with the "Generated by Claude Code" footer. Do not name the friend; say "friend".
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer.

##### Open items seen on 11-08 (labels tools or store-art)
- #2391 Analytics: funnels, platform and country.
- #1957 Create the 20 release badges in Creator Hub and fill Config.Badges.
- #977 Store page gameplay video (recording was on hold).

##### Next steps
1. Read docs/plan.md, CLAUDE.md, the memory files cat-cafe-store-art, cat-cafe-merge-publish, cat-cafe-going-public, and this file.
2. List open issues labeled tools and store-art, and check which version is live (latest publish.yml run log).
3. Confirm with Derek whether ROBLOX_GROUP_KEY exists before any thumbnail or analytics work, and do not publish while Derek says the game is live and frozen.
