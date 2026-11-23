# Review of Roblox-Game-Template (main, 2026-11-22)

Read only. Compared against Cat-Cafe main and the current project memory.

## Safe to share: nothing private found
- No secrets, tokens or emails. No Cat Cafe place, universe or asset id (checked all 127 ids in Cat-Cafe's workflows, opencloud tools and Config).
- No "Cat Cafe", Moonstag, Creampuff, friend's name, Derek's PC name or Derek beyond the LICENSE line.
- The long numbers left are from the third-party MIT skills (upstream examples, fine).

## Missing, in priority order
1. **Tests.** The gate is only sourcemap, luau-lsp, selene and stylua. Cat Cafe's real safety net is `tests/` plus `tools/cloudcheck` (strict analyze, spec runner, UI gate scenes on phone and iPad sizes) wired into check.yml. Ship a minimal spec runner and one example spec (LiveFlags), and a CI job for it.
2. **automerge.yml is referenced but missing.** labels.json and merge-and-publish point to the `automerge` label fallback, but no workflow acts on it.
3. **Labels need a hand step.** Add Cat Cafe's repo-labels.yml so labels.json applies itself.
4. **Uploads and permissions.** CLAUDE.md rule 18 warns about group-owned uploads, but there is no upload-image, upload-audio or asset-permissions workflow. These were the most-used tools after publish.
5. **Starter server pieces.** Rule 3 says rate-limit every remote, but nothing ships a Guard, RateLimiter, Remotes module, session-locked save service or Telemetry wrapper with the 3-field cap. Each new game will rewrite these and repeat old bugs.
6. **Restart warning.** restart-servers.yml has no warning-minutes input. Cat Cafe's restarts used a 60 s to 10 min in-game warning.
7. Nice to have: bug-reports.yml (read in-game reports), run-luau.yml (read-only live checks), branch-cleanup.yml (keep the friend/ branch exception generic as a prefix setting).

## Outdated against today's lessons
- **Dark analytics names.** Growth Agent.md and 3-working-rules.md say a missing event is usually a logging bug. As of Nov 22, 49 of 254 names log nothing for no known reason. Add: check each new name shows in Creator Hub within a day, and prefer folding new detail into a name that already records (old name in field 1).
- **Logging on leave.** funnels.md suggests a "Left at" event on leave. Ours fired on PlayerRemoving and logged zero. Say: put leave detail on the session end event, and confirm it records.
- **Local vs CI type check.** CLAUDE.md has "CI's luau-lsp is the judge"; add the how: run the pinned luau-lsp 1.70.1 locally before hand-over.
- **New saved fields.** Add: without a save version bump, keep the feature's switch off until every server runs the new code.
- **Standing owner preference.** owner-preferences.md has no "go with the recommended pick without asking, bring only what needs the owner's hands" option (Derek's Nov 22 rule). Add it as an optional preference.

## Cat Cafe specific, make generic
Nothing found. The game is fully placeholdered (GAME_SLUG, <Game Name>, the owner).
