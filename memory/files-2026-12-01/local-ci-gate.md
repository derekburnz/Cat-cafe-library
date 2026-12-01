---
name: local-ci-gate
description: cloudcheck analyze misses luau-lsp 1.70.1 errors; how to run the real CI type check in a cloud thread
metadata:
  type: feedback
  modified: 2026-11-22T16:10:31.665Z
---

cloudcheck `node analyze.mjs --tests` passes code that CI's "Rojo sourcemap, luau-lsp, Selene, StyLua" job fails (Nov 22: four GE PRs went red on singleton string unions like kind = "decor", `tableAnchors[i] == nil` on a non-optional BasePart, a local narrowed to nil after `if not x then x = ...`, and table.freeze making fields read-only).

**Why:** Review-QA asked (Nov 22 16:08 UTC) that threads run the real luau-lsp before handing a PR over.

**How to apply:** download into scratchpad bin/: rojo 7.7.1 (github.com/rojo-rbx/rojo/releases v7.7.1 rojo-7.7.1-linux-x86_64.zip), luau-lsp 1.70.1 (JohnnyMorganz/luau-lsp releases 1.70.1 luau-lsp-linux-x86_64.zip) and the types from raw.githubusercontent.com/JohnnyMorganz/luau-lsp/1.70.1/scripts/globalTypes.None.d.luau. In games/cat-cafe: `rojo sourcemap default.project.json -o sourcemap.json`, then `luau-lsp analyze --sourcemap=sourcemap.json --definitions=<types> --ignore "src/server/Vendor/**" src`, exit 0 means clean. Selene cannot fetch its Roblox API dump through the proxy, so skip it. StyLua 2.1.0 is in node_modules. Related: [[one-branch-reset-trap]].
