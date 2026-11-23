---
name: luau-lsp-local-check
description: The local analyze.mjs misses some CI luau-lsp TypeErrors; how to run CI's exact luau-lsp 1.70.1 locally
metadata:
  type: reference
---
(2026-11-16, Gameplay-Engineer) The local `tools/cloudcheck/analyze.mjs` misses some luau-lsp TypeErrors, e.g. `for _, x in (if a then f() else g())` over a union of two array types ("Cannot call a value of type {T} in union"). Fix by annotating the local (`local xs: { T } = if ...`). To match CI exactly, download luau-lsp 1.70.1 (rokit.toml pin) plus `scripts/globalTypes.None.d.luau` from the same tag and run check.sh's analyze line on a fresh `rojo sourcemap`.

- Second trap (#4824): a new `UI.x` field in client/UI/init.luau that is read (even inside a closure) above the line that assigns it seals the UI table for luau-lsp: 1,600+ "Key not found in table UI" errors, while analyze.mjs shows 0. Declare it near the top (beside `UI.newKind = {}`).

**Why:** #4817 passed local analyze and specs, then failed CI with 26 TypeErrors at CatService:2647.
**How to apply:** before pushing a change that loops over an if-expression or other union value, run the real luau-lsp. Related: [[ci-and-actions-traps]].
