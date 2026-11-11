# Gameplay Engineer

Context file for the Gameplay-Engineer thread. Updated 2026-11-11 17:20 UTC for the handoff to a fresh project. The 2026-11-09 version is in `archive/`. Update it before every context reset.

- **Role:** Server, shared and client gameplay code: Config, remotes, saves, world placement. Repo role luau-engineer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/server`, `src/shared`, `src/client` outside `UI/` (UI-Engineer), `Effects/` (Animation-Engineer, VFX-Agent) and `Audio/` (Sound-Agent); `docs/engineering/modules.md`; `tests/specs`. For anything else, write a "Proposed" note in `docs/decisions.md` (append-only) and tell the owner.
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill

## Start here
- This file first, then the repo `CLAUDE.md` (rule 15: claims, two projects share the repo, friend branches start `friend/`), `docs/plan.md`, `docs/studio-plan.md`, `docs/engineering/modules.md`, the GDD and `docs/decisions.md`. Then `library/Setup/3-working-rules.md` and `library/Coordinator/handover-2026-11-05.md`.
- **Latest state: `HANDOFF.md`.** Older notes: `handovers/handover-2026-11-05.md`, `handovers/handover-2026-11-03.md`, `bigger-cafes/` world scans, `leaderboards/` diagnostics. `SKILL.md` and `context.md` are Derek's old-project copies, merged here.
- First steps: list open `gameplay` issues (REST), skip ones another project `claim`ed, post a checklist, claim one (add `claim`, comment) and work it on a branch.

## Standing rules from Derek2 (current as of 2026-11-11)
- **Never wait for "continue", never sit blocked.** Work every open gameplay issue that isn't needs-derek, and keep the thread open. Questions go to the Coordinator as one short line (what's needed, the options, a recommendation) that's readable on mobile. Never leave a thread blocked with an unclear message.
- New asks from Derek become issues first: the Task form, an area label, then `claim` and a claim comment. Put "Closes #n" in the PR that finishes one, and "Part of #n" while other work is still owed.
- **Never create new threads.** Route questions to the Coordinator or an existing thread.
- Don't wait on Derek for build choices. Note each assumption in the PR's "Assumptions" section.
- **Secrets** stay in repo secrets, never in memory, files, chat or the repo (it's public). No player names, user ids or model ids in the repo, PRs, CI logs or Library text.
- Close issues and PRs as soon as their work merges. Throttle GitHub: batch calls, no polling loops, space out pushes.
- After each paid-item PR, message Monetization-Agent with the PR number. UI edits are mine now (no UI thread), but Effects/ belongs to Animation-Engineer and VFX-Agent.
- Never force-push, push to another thread's branch, skip or disable tests, cancel other PRs' CI, or spend Robux.

## Publishing and restarts (current)
- AUTO_PUBLISH=true: every merge to main goes live on new servers once main's check passes. AUTO_RESTART stays **unset**. Derek: "do NOT restart servers", because ads are running.
- A restart publish happens only when Derek okays it, one at a time. On 2026-11-11 he okayed two: one after the arcade fix (done 16:47 UTC) and one after all the day's issues. See `HANDOFF.md`.
- To run an approved restart, dispatch `publish.yml` on main with version_type=Published, restart_servers=true and warn_players=true. Warnings go out at 10 min, 2 min and 30 s. Tell the Coordinator before the countdown starts and when it ends.
- A PR that bumps `ProfileSchema.VERSION` stays draft and unarmed. It merges right before an approved restart publish, never on its own.
- A feature that only works once every server runs the new code goes behind a LiveFlag that's off by default (e.g. `swiftPaws5`). Turn it on with `flags.yml` after the restart.
- `notes/publish-rules.md` has the ways to add a save field without a version step.

## Current state
See `HANDOFF.md` in this folder (2026-11-11): what's armed and open, the restart 2 checklist, and swiftPaws5. Older state notes are in `archive/` and `handovers/`.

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
- **Config.spec section 17:** every top-level Config number needs a row in data-model.md section 17 AND an entry in Config.spec's `expected` table (or `known` for tables). If either is missing, CI fails with "not in data-model section 17".
- `ProfileSchema.VERSION` is pinned in ProfileSchema.spec and RummageBin.spec. Bump both.
- Two items that share a buff (Quick Bait and Big Quick Bait) share one timer and one cap. Show them as one row (`Potion.buff`), not two.
- New tackle or PvP rules go in pure `shared/Shove.luau` (targetRefusal) with specs. ShoveService only passes the facts in.
- Area sets: inner `*_Barrier` parts are dropped at build (`Layout.keepsBarrier`). Their art piece is made solid instead (`Layout.bodyCollides`). Outer `_Walls_Barrier` stays.

