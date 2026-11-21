---
name: cloud-session-tooling-limits
description: How to get the Luau toolchain (rojo, luau-lsp, selene, stylua) running in these cloud threads, and what still cannot run (selene's Roblox API dump)
metadata:
  type: reference
  modified: 2026-10-27T23:48:19.117Z
---

In project threads (cloud containers), verified 2026-10-26 with derekburnz/purr-pot attached:
- GitHub release binaries download fine with curl from the `github.com/<owner>/<repo>/releases/download/<tag>/<asset>` URL even though the GitHub API for other repos returns 403. Working assets: `JohnnyMorganz/luau-lsp/releases/download/1.70.0/luau-lsp-linux-x86_64.zip`, `Kampfkarren/selene/releases/download/0.28.0/selene-0.28.0-linux.zip`, `rojo-rbx/rojo/releases/download/v7.5.1/rojo-7.5.1-linux-x86_64.zip`, `JohnnyMorganz/StyLua/releases/download/v2.1.0/stylua-linux-x86_64.zip`. Unzip into the scratchpad, chmod +x, put on PATH. `raw.githubusercontent.com` also works, so check.sh's type-definition download succeeds.
- With those on PATH, `rojo sourcemap`, `luau-lsp analyze` (real Roblox types, same result as CI) and `stylua --check` all run. `selene src` with `std = "roblox"` fails with "error when getting API dump": selene's own HTTP client does not go through the proxy, and SSL_CERT_FILE does not help. Workaround (verified 2026-10-26 17:00 UTC, reproduces CI's one-arg assert and unused-variable findings): in a scratch folder write robloxlite.yml (`base: luau`, `name: robloxlite`, then `globals:` with game, script, workspace, Enum, Instance, Vector3, Vector2, CFrame, Color3, UDim, UDim2, TweenInfo, Random, task, typeof and the other Roblox globals each `any: true`) and a selene.toml with `std = "robloxlite"`, then from that folder run selene on the src .luau files (Vendor excluded). A cargo debug build of selene needs RUST_MIN_STACK=268435456 or it overflows its stack. Roblox-specific lints still only run in CI.
- npm and crates.io are reachable too. StyLua also works as the WebAssembly npm package `@johnnymorganz/stylua` (fresh `Config.new()` per file because wasm-bindgen moves it; match `stylua.toml`: column_width 100, Tabs, indent_width 4, AutoPreferDouble, CallParenType.Always, CollapseSimpleStatement.Never, sort_requires on, LuaVersion.Luau). The cloudcheck tool under `games/cat-cafe/tools/cloudcheck` (`npm ci && npm run check`) runs the unit tests and a WebAssembly Luau type check, but it misses some strict errors the real luau-lsp reports, so run the binary too before claiming the gate passes.

- 2026-10-26 17:00 UTC, QA thread: the session's auto-mode permission classifier refused the curl download of these release binaries ("Code from External"), so availability varies per session. Without them, cloudcheck still runs from the npm cache in the shared folder; StyLua formatting and the real luau-lsp then fall to CI or Derek's PC.

- 2026-10-27, QA thread: `check.sh` runs `stylua --check src` only, so tests are not format-gated. The npm `@johnnymorganz/stylua@2.1.0` (load `stylua_lib.cjs` with require; the ESM entry fails) panics with "unreachable" on files holding non-ASCII text such as "·" or "★": swap those characters for placeholders before formatting.

- 2026-10-27 23:41, QA thread: the cloud container can be replaced mid-thread. The repo moved from /home/claude to /home/user and the scratchpad, worktrees and local unpushed commits were gone; /mnt/project-files and team memory survived. Push work in progress to its branch (with its PR) or keep patch scripts in /mnt/project-files/<Thread-Name>/ instead of holding commits locally while waiting on another PR. `@johnnymorganz/stylua@2.6.0` imports fine as ESM (`import * as S`).

**How to apply:** download the four binaries into the scratchpad at the start of a thread that needs the gate, run rojo, luau-lsp and stylua locally, and let CI confirm selene. Do not install into the shared folder or the repo.
