# Gameplay Engineer

Context file for the Gameplay-Engineer thread. Updated 2026-11-09 06:55 UTC, after merging Derek's synced old-project `SKILL.md` and `context.md` (this folder) into this file. Update it before every context reset.

- **Role:** Server, shared and client gameplay code: Config, remotes, saves, world placement. Repo role luau-engineer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/server`, `src/shared`, `src/client` outside `UI/` (UI-Engineer), `Effects/` (Animation-Engineer, VFX-Agent) and `Audio/` (Sound-Agent); `docs/engineering/modules.md`; `tests/specs`. For anything else, write a "Proposed" note in `docs/decisions.md` (append-only) and tell the owner.
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill

## Start here
- This file first, then the repo `CLAUDE.md` (rule 15: claims, two projects share the repo, friend branches start `friend/`), `docs/plan.md`, `docs/studio-plan.md`, `docs/engineering/modules.md`, the GDD and `docs/decisions.md`. Then `library/Setup/3-working-rules.md` and `library/Coordinator/handover-2026-11-05.md`.
- Older notes: `handovers/handover-2026-11-05.md`, `handovers/handover-2026-11-03.md`, `bigger-cafes/` world scans, `leaderboards/` diagnostics. `SKILL.md` and `context.md` are Derek's old-project copies, merged here.
- First steps: list open `gameplay` issues (REST), skip ones another project `claim`ed, post a checklist, claim one (add `claim`, comment) and work it on a branch.

## Standing rules from Derek2
- **Never wait for "continue".** Work every open gameplay issue that isn't needs-derek. Keep the thread open and never resolve it. Tell the Coordinator when the lane is empty.
- New asks from Derek become issues first: the Task form, the gameplay label, then the claim label and a claim comment. "Closes #n" in the PR that finishes one; "Refs" while other lanes still owe work.
- Auto-merge on for every PR, except one that bumps `ProfileSchema.VERSION` (that one waits for the restart publish). Fix every PR myself (CI, reviews). Keep summaries brief; plain status lines.
- **Never create new threads** (Derek2, 2026-11-09: "stop making threads without me saying you can"). Route questions to the Coordinator or an existing thread.
- **Secrets** stay in environment variables or repo secrets, never in memory, files, chat or the repo. The game repo is public, so nothing private goes in it.
- After each paid-item PR, message Monetization-Agent with the PR number.
- UI edits need UI-Engineer's OK; Effects/ is Animation-Engineer's. Never force-push, never push to another thread's branch.
- Derek's older rules: finish the current task first, new asks go to the bottom of the queue, optional review nits never start a push, do not subscribe to other threads' PRs.
- **Publishing (2026-11-09 03:57):** Derek went to sleep with "publish all of them to the main public game with a restart" once everything doable without him is merged; "make assumptions ... don't wait on me"; "always go for publish once all are done, publish all at once". The Tools-Agent thread was deleted, so Gameplay-Engineer owns the publish. The 03:30 "live game freeze" in the old SKILL.md is lifted.
- **Overnight waves (Derek2 04:33, 2026-11-09):** after the main publish, keep watching, fix errors, follow the funnel and change things if needed. Batch the restart-worthy changes into waves: at most one restart about every 3 hours, and only when something restart-worthy is waiting (sooner only if players are broken). Non-restart changes auto-publish on merge. I am the release owner for every wave and post one summary line per wave in the thread.

## State 2026-11-09 06:20 (after the main publish)
- **Shipped:** version 440 (main e02654ab, #2628) live 05:57:45Z, all servers restarted 06:07:47Z (save 43 -> 44). Versions 441/442 (5ccde1c8: Model-Agent's wagon #2645, intro shot 8 #2646) at 06:09Z/06:12Z, no restart. Times on #2391.
- **In it:** Mystery Market open (#2609, #2619 Long Net, #2623 gift tiers, `Config.MysteryOpen = true`), Backpack (#2627), Net drop summary log (#2634), onboarding funnel v6 (`onboarding_v6`, 49 steps, tackle lesson out, `next_goal_shown` in; `first_hour_v2`), south-west corner (#2643: codesCat (-41, -25), mysteryCart (-27, -17), dayCart (-15, -25), six benches; Layout.spec guard: stations 8 studs apart, 6.5 from every square prop).
- **Save version is 44.**
- **Next wave (no restart unless needed, at most one restart about every 3 h, next no sooner than ~09:00Z):** Model-Agent's ring icon disc fix, UI #2648 "!" above the wagon, #2632 (15 s script timeout, needs a Studio repro). Skipped: badges 16-20 (need the 00:10Z 11-10 slot reset), Tier 6/7 (#2580-#2586).
- **Automatic publish** restarts by itself when ProfileSchema.VERSION changes (with 10/5/3/1 min + 10 s warnings); the publish concurrency group queues runs, so a follow-up merge doesn't restart twice. No manual dispatch needed for a save bump.
- Earlier tonight: #2605, #2606, #2613, #2615, #2618. Earlier (11-08): Cafe Events in four parts (#2504, #2520, #2521, #2534), #2540, #2518 Tier 4, #2508, #2511/#2523 tackle lesson, #2512, #2545. `Config.Badges.partyGuest` is still 0.

## Tier 6/7 build (claim #2651, epic #2580; tier6-7-areas.md)
- Part 1 #2652 merged: `shared/LateTiers` (areas desert/ruins, tiers Sunstone/Wonder Cafe, 20 cats), read by nothing yet.
- Part 2a #2655 merged: Config.World Desert*/Ruins*, `Layout.desert`/`Layout.ruins` (placeholder grid spots, 5 traps each, sets `CatCafe_Desert_Set`/`CatCafe_Ruins_Set`) in `Layout.lateAreas`/`lateCamps`, apart from Layout.areas. `Layout.cannonAim` aims at the pad now (Alleyway -132, Desert 128.3, Ruins 52.2).
- Part 2b #2665: Ruins mist catch (`catchBelow` 20, `catchMargin` 40, `Layout.fallCaught`, FallCatchService, `CatService.dropForFall`, `CannonService.landOnPad`), dormant until the Ruins join Layout.areas. Part 3 must add a `CatService.inFlight(player)` skip in check() (Review-Agent), so a flight arc under the plateau is never cut short.
- Part 3 (open: LateTiers rows into Catalog/Types.Area/Layout.areas, crates and Index prizes from Design's 7b #2659 (12 decor per area, CratePrice 40, traps all "bar"), espresso/lucky_cat 6 and 7 levels, PityAreaWeights 35/40, EventShowerAreaWeights, stuck poses for the 6 trap kinds, Pace run, ProfileSchema v45, restart wave) waits on Model-Agent's sets and decor. No flat-placeholder opening (Derek: "no flat grassland").
- Other lanes: UI #2658 (colours, names, Index pages; reads Catalog.areas), VFX #2660/#2663 (AreaFx reads Config.World), Sound heads-up given.

## How things fit
- **Cafe Events:** `shared/CafeEvents` (pure: parse, caps, shower keys and picks, `test` presets, `reward`, `rewardKey`). `EventService` polls `CatCafe_Events`, sets effects and ReplicatedStorage attributes. `EventRewardService` pays on a secure (from CatService.checkIn) and everyone at an early end; a test event pays only in Studio or to an owner. `PityService` runs showers. `OwnerTestService`: `/event <preset> <minutes>`, Studio and private servers only. EventService can't require CafeService (a cycle).
- **Mystery Market:** weekly rotation from `Config.MysteryEpoch` (Sat 2026-11-07), `MysteryRotateSeconds` 604800, sale share 0.75. `Config.MysteryOpen` is true since v44 (an older server would drop `profile.mystery`). Backpack: `CatService.isLoaded`/`packedOf`, attribute `PackedCatId`, model `PackedCat`.
- **Pity / cross-server catch:** `markCaught(c, winner?)` and `showerCaught(s, winner?)` take nil for another server's catch; `pity: boolean?` rides on Stray, Carry and Kept.
- **Rally laps:** `Rally.lapMultiplier`, `Rally.prizeFor(index, lap)`; `RallyLapFishStep` 0.10, `RallyLapCap` 4, `RallyMaxLaps` 10.
- **Net swing:** the server judges NetSmackDelay after arrival. `NetHidden` (carrying or on the Town Square) hides the net and blocks the swing. Long Net reach via `NetSwing.extraFor(profile.mystery)`.
- **Cannon timing** is split: Config beats are mine, the arc preset in Effects is Animation-Engineer's. Change both together.
- **Leaderboards:** writes on join, every 300 s, on rank up and on leave; reads every 120 s; `Leaderboards.withPresent` merges in players in the server.
- **Bellhop stand:** client `Effects/Bellhop.luau` sitCopy clones `Assets.CatCafe_Cat_BellhopCat_Sit`; server `StarterCatService` handles ClaimStarterCat.

## Tools and process
- Branch `friend/<topic>` from origin/main in a worktree (`git worktree add -b friend/<x> ../wt-xx origin/main`); remove merged ones (`git worktree remove --force` plus `git branch -D`), the disk fills up.
- PR via REST: create draft, add `gameplay` label, `ready_for_review`, auto-merge (merge method merge), subscribe. Body starts with the claude-projects attribution comment and a requested-by line, then `## What` and `## Test plan`. Review-Agent reviews; no thread signs off its own work.
- Gate: `cd games/cat-cafe && ./check.sh` (rojo sourcemap, luau-lsp analyze, selene, stylua --check). In a cloud container use the binaries from rokit.toml in the scratchpad.
- Specs: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>`. CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0, run only on `src` (and new spec files) from `games/cat-cafe`. Never reformat old tests with drift. Lines at most 100 columns, tab 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Publish: `.github/workflows/publish.yml` (workflow_dispatch: version_type Published, restart_servers, warn_players). Auto-publish restarts only when the save version changes.
- Live read-only checks: `run-luau.yml` with a script in tools/opencloud/ (returned 403 after the group move). Studio debug: `game.ServerStorage.CatCafeDebug:Invoke(...)`.
- GitHub comments end with the Claude Code footer. Never put ids, names or model ids in the public repo or CI logs.

## Gotchas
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
