---
name: luau-200-locals-limit
description: Luau fails to compile a module whose main chunk has over 200 live locals; which modules are near it and how to check
metadata:
  type: project
  modified: 2026-11-15T13:14:14.600Z
---

Luau stops compiling a chunk with more than 200 live locals ("Out of local registers ... exceeded limit 200"). On 2026-11-15 this broke every main publish from 11:35 UTC (engine smoke test, CatService had 226 top-level locals) until PR #4449 grouped 31 requires into a table `M` (196).

Checked 2026-11-15 13:10 UTC with the cloudcheck WebAssembly Luau (0.739) on main 44eddd9: every module compiles at optimization 1 and 2. At level 0 three client modules fail: UI/init.luau, UI/Screens/HUD.luau, Audio/init.luau (constant locals only fold away at 1 and 2, so they are close to the edge). The engine smoke test only requires Shared and Server modules, so a client module going over would NOT be caught before publish.

How to check: in games/cat-cafe/tools/cloudcheck after npm ci, a small node script using `Lua.create()`, `lua.setCompiler({optimizationLevel})` and `lua.load(source)` on each file (copy kept in Gameplay-Engineer notes).

**Why:** a new top-level local in one of those modules can silently break the live client or the publish.
**How to apply:** any PR adding top-level locals to CatService, UI/init, HUD or Audio/init must stay under 200; require inside functions or group into a table. See [[ci-and-actions-traps]].
