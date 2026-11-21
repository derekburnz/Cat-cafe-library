---
name: ci-and-actions-traps
description: Traps in the Cat Cafe repo's CI, publish and flags workflows found on launch day 2026-11-12
metadata:
  type: reference
  modified: 2026-11-12T15:37:57.020Z
---

- publish.yml and restart-servers.yml share concurrency group `publish`; a newer pending run cancels an older pending one, and every finished check run on main fires an auto publish. Before a manual publish, cancel the stale queued auto publish, dispatch, then verify the manual run is "queued" not "pending". 2026-11-13 01:44 UTC: Gameplay-Engineer's first restart dispatch died this way; FIXED by #3777 (merged 2026-11-13 02:53 UTC): it gives hand dispatches their own group (publish-hand) plus a wait step, and puts main pushes in one check-main group (34 main checks had queued ahead of everything; Gameplay-Engineer cancelled them at 01:43 UTC). Since then a hand-started publish or restart waits up to 25 minutes for an earlier automatic publish (step "Wait for the other lane"), and a label-merge publish counts as automatic.
- When runners are slow (jobs wait 5 to 25 minutes) main's check runs sit queued and the auto publish never fires. Dispatch publish.yml by hand (Published, restart_servers false, warn_players false) and dispatch early.
- An armed PR can sit "clean" and unmerged after its checks pass; merge it by hand with the reviewed head sha.
- GitHub returns 503 on single PR reads now and then; retry or use list_pull_requests.
- The restart warning text lives in running servers (shared/RestartNotice.luau) and cannot be changed for them.
- CI luau-lsp is stricter than local analyze: type intermediate values or cast.
- Never run the whole test suite locally (12 minutes); use run-tests.mjs --filter. A new worktree needs node_modules symlinked into tools/cloudcheck.
- Only one Roblox event card may exist; never dispatch events.yml roblox-create.
- Each PR adding a LiveFlags OFF_BY_DEFAULT key must fix the count and lists in LiveFlags.luau, its spec, flags.sh and flags.yml; two such PRs always conflict.
- No thread can see the live game; Review-QA sees the dev copy only, Growth-Agent's PC session is Chrome only.
- Seen 2026-11-12: CI luau-lsp reads a `{[string]: CustomEvent}` lookup and a union-returning function's result as plain string (cast `(x :: any) :: T` at the use); CI selene fails on any unused `local X = require(...)`, which local analyze does not report. After a merge that moves code, grep the touched files for imports no longer used.
- CI luau-lsp rejects a bare `_` on the left of a plain assignment (`_, x = f()` is "Unknown global _"); the cloudcheck analyzer passes it. Use `local _, x` or a named variable (Motion-FX-Agent, #3798, 2026-11-13).

- UI/init.luau: reading a `UI.<table>` that is filled further down the file, even as `local x: any = UI.perks`, makes CI's luau-lsp lose the whole UI table's shape. Use `local cards: any = UI`, then `cards.perks`.
- Swapping picture ids: specs AND tools/cloudcheck/uigate-scenes.luau name ids; grep both for every old id before pushing.
- CI luau-lsp (stricter than cloudcheck analyze): an untyped table lookup (`local x = pool[key]`) compared `~= nil` fails "cannot be compared ... same metatable"; type it `local x: T? = pool[key]`. Reassigning a `T?` local to a fresh value does not narrow it; use a new local, then store it.
- CI's luau-lsp 1.70.1 catches type errors the wasm analyze misses. Before pushing Luau: luau-lsp 1.70.1 and rojo 7.7.1 from their GitHub releases into scratchpad, `rojo sourcemap default.project.json -o sm.json`, `luau-lsp analyze --sourcemap=sm.json --definitions=globalTypes.None.d.luau --ignore "Packages/**" --ignore "ServerPackages/**" --ignore "src/server/Vendor/**" src`. Scratchpad only (Derek dropped the local checker).
- LiveFlags.spec counts the off-by-default switches (`expect(count).to.equal(N)`): a branch that adds a switch and a main that adds another auto-merge to the wrong N with no conflict. After any main merge on a branch with a new switch, run `run-tests.mjs --filter LiveFlags` (Design-Agent, 2026-11-14).
- UI gate scenes share one UI state in file order (CI runs all 421 in shards), so a `--scene` subset can pass or fail differently: a rank up in an earlier scene leaves "The Park is open!" up for CannonLogic.OPENED_HINT_SECONDS. A scene that reads the tutorial strip should advance past that first.

- More CI traps: [[ci-queue-and-publish-2026-11-15]]
- Local analyze misses some luau-lsp errors: see [[luau-lsp-local-check]].

- CI's luau-lsp rejects `t[key] == nil` when t is `{ [Instance]: CFrame }` ("Types CFrame and nil cannot be compared with == because they do not have the same metatable"); the local cloudcheck analyze.mjs passes it. Use `if not t[key] then` (#5063, 2026-11-17).
- More traps: [[ci-spec-typecheck]].

- Luau 200-local limit files: [[luau-local-limit]].
