---
name: cat-cafe-scaffold
description: Cat Cafe GitHub repo, how threads contribute (branch from main + PR, CI gate), folder ownership per role, and the setup decisions of 2026-10-25/26
metadata:
  type: project
  modified: 2026-10-26T11:56:00.795Z
---

Derek picked the cat cafe (slug `cat-cafe`; placeholder name Cat Cafe since 2026-10-27, see [[cat-cafe-name]]) as game 1 on 2026-10-25. Source of truth since 2026-10-26: private GitHub repo https://github.com/derekburnz/purr-pot (saved to this project, so new threads get it). The lead thread pushed the project folder `/mnt/project-files/cat-cafe/` as the first commits on main after Derek approved; that folder is only a stale mirror now. Threads branch from main and open a PR; CI (`.github/workflows/check.yml`) runs games/cat-cafe/check.sh (rojo sourcemap, luau-lsp analyze with tag-matched Roblox types, selene, stylua) and the QA thread's Node cloudcheck tests. Open PRs and merge order: [[cat-cafe-pr-stack]].

What is there: CLAUDE.md (rules + folder ownership table), .mcp.json (Windows: Roblox_Studio via %LOCALAPPDATA%\Roblox\mcp.bat, blender via uvx), rokit.toml at the repo root (luau-lsp pinned 1.70.0), `.claude/agents/` (game-designer, luau-engineer, luau-reviewer, asset-artist, ui-designer, qa-playtester, growth-analyst), `.claude/skills/` (luau-conventions, remote-security-checklist, asset-pipeline, gdd-onepager, playtest-report, monetization-policy, concept-visuals, devlog), `games/cat-cafe/` (default.project.json with `{ "optional": "dir" }` paths, wally/selene/stylua/.luaurc, check.ps1 and check.sh gate, tools/cloudcheck), docs/{plan.md, studio-plan.md (section 9 = model per thread), setup-guide.md, decisions.md, devlog.md}.

Folder ownership (parallel threads write only in their own): engineer `games/cat-cafe/src` (ui-designer owns `src/client/UI`), designer `docs/design/cat-cafe`, artist `assets/cat-cafe` + `docs/art` + `docs/concepts/cat-cafe`, reviewer `docs/reviews`, QA `docs/playtests`, growth `docs/growth`, sound-designer `docs/audio` + `assets/cat-cafe/audio` + `src/client/Audio` ([[cat-cafe-audio]]), vfx-animator `src/client/Effects` + `assets/cat-cafe/anim` + `assets/cat-cafe/vfx` + `docs/vfx/cat-cafe` ([[cat-cafe-vfx-animation]]), lead root configs, CI, tool pins and decisions/devlog.

Setup decisions: UI built in Luau under src/client/UI; Rojo maps `assets/cat-cafe/rbx/*.rbxm` to ReplicatedStorage.Assets; placeholders are named `PH_<Thing>`; game-designer agent uses `model: inherit` (run from a Fable session) because the `fable` alias may not be accepted; coins are not buyable with Robux at launch so lure food is not a paid random item (odds shown anyway).

**Why:** every later thread needs the paths and ownership rules without re-reading the scaffold.
**How to apply:** point new threads at CLAUDE.md and docs/studio-plan.md in the repo; clone with add_repo (push access), branch from main, PR, let CI decide. Related: [[cat-cafe-model-per-thread]], [[cloud-session-tooling-limits]].
