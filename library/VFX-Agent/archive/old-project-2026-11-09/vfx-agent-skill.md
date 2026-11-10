# VFX-Agent skill (start here in a fresh VFX thread)

Role: vfx-animator for Catch a Cat Cafe (Roblox, Rojo + Luau). Repo derekburnz/Cat-Cafe (GitHub MCP repo param "purr-pot"), branch `claude/project-thread-55vx3z`. Read CLAUDE.md, `.claude/skills/animation-vfx/SKILL.md`, `games/cat-cafe/src/client/Effects/README.md` and `docs/vfx/cat-cafe/effects-list.md` first.

## Owned folders
- `games/cat-cafe/src/client/Effects/` except Animation-Engineer's parts: Pose, Cats, Avatar, CannonGlide, CafeWalk, NetHold, CampExtras.luau, LuckyPaw, PullHop, PalWave and the cat-motion parts of Logic and Presets.
- `assets/cat-cafe/anim/`, `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/`.
- Effects are client only. They read tags and attributes, and they never fire remotes or change game state. Tune numbers only in Presets.luau.

## State (written 11-03, refreshed 11-09; nothing in flight, no open VFX PRs)
- Live:
  - F90: order puffs, oven glow and door (#779, #783), serve, tip sweep and till (#893).
  - F100: camp water (#755) and collect bursts (#897, Effects/CampCollect.luau).
  - F98: crown glint and earned burst (#899, Effects/Crown.luau; `Crown` is nil until the save loads, see Logic.crownSeen).
  - F101: Rally pop fix (#830).
  - Earlier F84 to F103 effects, listed in effects-list.md.
- Open issues: none. #1018 (cannon 4 s flight follow-up) closed 11-03 and #1019 (Studio checks) closed 11-06. Before new work, list open issues labeled `claim` and any VFX ones on derekburnz/Cat-Cafe (CLAUDE.md rule 15), and check effects-list.md for status.
- Live game: do not open, merge or publish on derekburnz/Cat-Cafe unless Derek says so (his 11-09 rule while live).
- Handoff note: /mnt/project-files/VFX-Agent/handoff-2026-11-03.md. Memory: cat-cafe-vfx-animation.md.

## Process
1. Restart the branch from main: `git fetch origin main && git checkout -B claude/project-thread-55vx3z origin/main`. Force-push it after each merge.
2. Never stack new work on the branch while a PR from it is open. Build in the working tree or a stash.
3. Gate. The binaries are in the scratchpad `bin/` (stylua, rojo, luau-lsp, selene). Rebuild them if the scratchpad is gone; the versions are in rokit.toml. From games/cat-cafe:
   - `stylua --check src ../../docs/vfx/cat-cafe/specs`
   - `rojo sourcemap default.project.json -o sourcemap.json`
   - `luau-lsp analyze --sourcemap=sourcemap.json --definitions=globalTypes.None.d.luau --ignore "Packages/**" --ignore "ServerPackages/**" --ignore "src/server/Vendor/**" src`
   - selene with robloxlite.yml
   - Expected: 0 errors, and main's own 5 warnings: PalService and TradeService IsFriendsWith, ResetSaveService GetRankInGroup, CustomerController and RescueBar LocalShadow.
   - Cloud check: copy the spec into tests/specs (check for a same-named file first), run `tools/cloudcheck` with `node analyze.mjs --tests` and `node run-tests.mjs --filter Effects`, then delete the copy.
4. Specs go in docs/vfx/cat-cafe/specs; QA moves them to tests/specs.
5. Docs: add the next "Draft v0.4.N" line at the top of effects-list.md (it was at v0.4.78; keep one Draft line), a section with a Look and Hook table, and the README rows for the module, hooks, reads and budget.
6. PR: create it ready for review, subscribe, and message Review-Agent with the head SHA and a summary. No GitHub App events arrive, so check CI directly (the tests job takes about 8 to 13 min) or set a send_later check.
7. Merge: once Review-Agent passes and CI is green, merge_pull_request with MERGE and the full 40-char expectedHeadSha. Use the `automerge` label only if that is refused. If the PR is dirty: `git -c merge.directoryRenames=false merge origin/main`, rerun the gate, push.
8. After each merge: tell Tools-Agent "client only, publish with the next build", unsubscribe, restart the branch.

## Gotchas
- Cloud check is the strict new solver: an array index gives T?, and a string-keyed map needs an indexer type.
- luau-lsp is the old solver: it rejects `~= nil` on non-optional types, so declare locals and maps optional (`boolean?`).
- Tagged templates in ReplicatedStorage.Assets carry tags, so check IsDescendantOf(Workspace).
- At most 31 Highlights.
- Every burst must stay at or under the low tier's maxBurst (12).
- Low performance must be at or under the phone budget in every field.
- Hook new moments with `(Moments :: any).X` when present.
- Commits end with the Co-Authored-By and Claude-Session lines. PR bodies end with the Generated with Claude Code line and the session URL. No model names in repo text.

## Style for Derek
Prose, no emojis, no em or en dashes, no Oxford commas, no filler. Lead with the answer. Keep it under 80 words when he has been away.
