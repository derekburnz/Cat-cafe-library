---
name: cat-cafe-engineering-state
description: Where the Cat Cafe code lives now (GitHub repo, branches, PRs), the grab ring rule the server enforces, which checks run in the cloud, and engineering gotchas (updated 2026-10-26 17:48 UTC)
metadata:
  type: project
  modified: 2026-10-26T06:56:20.808Z
---

Code lives in GitHub derekburnz/purr-pot; the old shared folder /mnt/project-files/cat-cafe/ was removed 2026-10-27, so nothing goes there. PRs #1 to #14 are merged (main f151a797 at 17:16 UTC 2026-10-26). Design v0.2 (#11) is in: ClockService plus pure shared/Clock.luau (day 180, night 120, first night 120 s after start, ReplicatedStorage.Clock Phase and PhaseEndsAt on GetServerTimeNow time), night waves, gloves renamed net (Catalog.renamedUpgrades), rescue spots (RescueBegin/RescueEnd, 4 s hold, 6 s lock from the holder's latest press, a player's run of presses capped at 12 s then a 6 s cooldown on that spot, rescued 1.10x inside CatStats.rating), Debug.setPhase and spawnStuckCat. startCarry refuses a second carry and resolveGrab refuses while carrying. Asset hookup (#16, #21, #23): client night look by part-name suffix under World (_Bulb/_Bulbs/_Pane/_Tube; HangingLamp skipped; one created light per model), Layout.stuckPoses holds the manifest's 12 body_cframe_roblox numbers per rescue prop, held cat welded to HRP at poses.carried. Use the manifest's `_roblox` fields, never convert axes by hand. Head/tail joint angles not applied yet.

Grab rule (data-model section 10, enforced in CatService): GrabEnd(strayId) only. Server scores from lock age with Catching.ringResultFromHold: nil under 0.15 s (dropped), miss under 0.70 s, good 0.70 to 1.20 s, perfect 1.20 to 1.75 s (hold 1.5 plus RingLatencyGraceSeconds 0.25), miss after. A hold that completes sends no GrabEnd; the server resolves it as a ring miss at 1.75 s. UIController suppresses the GrabEnd for a completed hold.

**Why:** eight threads edit the same game; the repo plus CI is now the only source of truth, and the ring rule is the one place client and server must agree.

**How to apply:**
- Cloud toolchain and the selene stand-in: [[cloud-session-tooling-limits]]. Tools built earlier sit in the scratchpad (tools/cargo/bin, dl/luau-lsp); Rojo 7.7 needs the `{ "optional": "dir" }` project syntax.
- The CI gate is luau-lsp with the OLD solver and all FFlags; games/cat-cafe/tools/cloudcheck (`npm test`, `npm run analyze`) is looser. Rules that keep the real gate green: a map lookup typed `{ [K]: Model }` compared with nil is an error, so annotate the local `Model?` (or `if x then`); never re-compare a value with nil in an elseif after refining it in the if; `pcall(fn)` on a void fn returns only `ok`, so wrap in a closure that returns `nil :: any`; the old solver widens singleton unions (Rarity, RingResult) to `string` on unannotated locals and for-in variables, so annotate them; assigning `string?`/`boolean?` into `{ [K]: string }` fails, so split into `= value` / `= nil`.
- A ModuleScript must not `return nil`; types-only modules return {}.
- Any new Config constant needs a row in data-model.md section 17 or QA's Config.spec fails (it also rejects unknown top-level numbers). Rate-limit policy beyond RemoteRateLimitPerSecond lives inside Net.luau for that reason.
- Luau table properties are invariant: catalogs with literal-union fields are passed to the UI module as `any`.
- Only stylua `src`; tests/ formatting belongs to QA.
- The cloud clone is shallow and single-branch: `git fetch origin <branch>` does not move origin/<branch>. Run `git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'` then `git fetch origin` before branching off another branch, or you branch from a stale base.
- The old solver also widens multiple-return locals: annotate `local phase: Types.ClockPhase, left: number = Clock.phaseAt(...)`.
- addCaughtCat is (player, def, notify, profile?, charm?, rescued?) after cat stats and v0.2 merged.

Related: [[cat-cafe-growth-research]], [[concept-visuals-draft]]
