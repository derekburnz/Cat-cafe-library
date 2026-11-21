---
name: cloud-luau-testing
description: How Luau unit tests and a strict type check run in cloud threads for the cat cafe (no Studio, GitHub downloads blocked), and where the harness lives
metadata:
  type: project
  modified: 2026-10-27T03:29:51.945Z
---

Cloud threads cannot download Rokit tools (github.com and api.github.com return 403 through the proxy; raw.githubusercontent.com, registry.npmjs.org and pypi.org work). The QA thread built a harness that runs real Luau anyway, set up on 2026-10-26:

- `games/cat-cafe/tools/cloudcheck/` (Node 20, npm package `@luau-rs/luau` 0.739, Luau compiled to WebAssembly). `npm install --no-bin-links` (symlinks fail on the /mnt/project-files network mount), then `npm test` runs `tests/specs/*.spec.luau`, `npm run analyze` type checks `src/` in strict mode with luau-lsp's Roblox API definitions (fetched from raw.githubusercontent.com, cached in `.cache/`).
- `run-tests.mjs` builds a fake instance tree from `tests.project.json` so `require(script.Parent.X)` and `game:GetService("ReplicatedStorage").Shared.X` resolve to files; `roblox-shim.luau` provides game, task, Enum, Color3, Vector3, UDim2, Random. Modules needing Instance.new, events, DataStores or RunService:IsServer are Studio-only.
- `games/cat-cafe/tests/TestKit.luau` is a TestEZ-compatible subset (describe/it/expect, hooks, skip, focus) that also runs inside Studio via `tests/StudioRunner.luau` when `rojo serve tests.project.json` is used.
- CI disagreement (2026-10-26): the GitHub Actions gate runs luau-lsp 1.70.0 and reports type errors the WASM analyzer passes (non-optional class types compared with nil, e.g. `{ [string]: Model }` indexed then `~= nil`; `local ok, err = pcall(voidFn)` arity; string vs literal unions like Types.Rarity). All branches (PR #1, #3, #4) were red on the gate for these as of 07:00 UTC, all in the engineer's files; list with proposed fixes in the comment on PR #4. Treat `analyze.mjs` green as necessary, not sufficient.
- Known limits: full Roblox `Enum` list is too big for the WebAssembly checker, so `enum-keep.txt` lists the enums that stay typed; `Instance.new("X")` and `GetService("X")` are cast by text rewrite. `./check.sh` with luau-lsp on Derek's PC remains the real gate. luau-lsp 1.70 (old solver, CI) is stricter than the WebAssembly checker in three ways (engineer commit 82f8566, 2026-10-26): comparing a map lookup typed `Model`/`BasePart` with nil is an error unless the local is annotated optional; `pcall` on a function that returns nothing types as returning only `ok`, so wrap it in a closure returning a value; a singleton union (Rarity, RingResult) bound to an unannotated local widens to `string`, so annotate those locals.

- Since 2026-10-27 (PR #98), `run-tests.mjs` runs each spec file in a fresh Luau state. In one shared state, the WebAssembly build failed 24 ProfileSchema tests that pass on their own, once the suite grew; any small code change hid it again. `--shared` brings back the single state to reproduce it. A spec that fails in CI but passes with `--filter` and in Studio is most likely this; say so in the PR.

- LIVE DATA reads (since 2026-11-03, #997): Actions run-luau.yml runs a bare-named read-only .luau from games/cat-cafe/tools/opencloud/ in a real Roblox server against the newest place version (or a given one), real DataStores; dispatch on a branch to test a script before it merges. Logs are public: print counts only. LeaderboardCheck.luau and ProfileActivityCheck.luau (#1008) found all leaderboard stores empty and newest profile lastSeen 10-31 (Studio playtests don't save live).

**Why:** every thread (engineer, reviewer, QA) can run tests before handing work over without Derek's PC.
**How to apply:** after editing `src/shared`, run `npm test` and `npm run analyze` from `games/cat-cafe/tools/cloudcheck`; treat red as real, green as likely. Related: [[cat-cafe-qa-status]].
