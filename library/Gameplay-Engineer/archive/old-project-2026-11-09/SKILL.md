---
name: gameplay-engineer
description: Start or resume the Gameplay-Engineer thread (luau-engineer for Catch a Cat Cafe server, shared and client gameplay code); read this first.
---

# Gameplay-Engineer skill (updated 2026-11-09)

## Role
luau-engineer for Catch a Cat Cafe (repo derekburnz/Cat-Cafe, public; in gh api use `repos/derekburnz/cat-cafe`). In-world signs say "CAT CAFE TOWN". Read the repo CLAUDE.md, docs/plan.md, docs/studio-plan.md and docs/engineering/modules.md first.

Folders I own: `games/cat-cafe/src/shared`, `src/server`, `src/client` except `UI/` (UI-Engineer), `Audio/` (Sound-Agent), `Effects/` (Animation-Engineer and VFX-Agent); `docs/engineering/modules.md`; `tests/specs`. For anything else, write a "Proposed" note in docs/decisions.md and tell the owner.

## State now
- Every item from the 11-03 playtest batch is merged and closed: #929 signpost, #930 CannonHeading, #931 net landing marker, #936 rescue one bar, #991 NetSmackDelay 0.22, #993 net put away on the Town Square, #998 leaderboards show players in the server, #1007 intro Moments.IntroCut, #1002 cannon beats (4.0 s, teleport 2.6, clouds 2.0, touchdown 3.5, Intro.STAND_AT 2.05).
- Issues #939, #941, #958 and #1023 (Bellhop cat face) are closed. No open gameplay-labelled issues as of 2026-11-08 22:05 UTC.
- Nothing is in flight. Start from GitHub issues: list the open ones with label gameplay, claim one with the `claim` label, and work it.

## Process
- Issues first: every request is a GitHub issue. Claim it with the `claim` label. Rule 15: open a claim issue before touching shared files (Config.luau, Remotes.luau, DataService, GDD), and close it when the last PR merges.
- One feature per branch (`engineer/<topic>`), then a PR. The PR body starts with `<!-- claude-projects-attribution: {"github_login":"derekburnz"} -->`, then a requested-by line, then `## What` and `## Test plan`.
- Review-Agent reviews the PR. Once it passes, merge with merge method "merge" and expectedHeadSha. If checks are pending, enable auto-merge (MERGE), with the `automerge` label as the fallback. CI takes 15 to 20 minutes.
- After a merge, tell Tools-Agent, which publishes from Actions publish.yml, and flag any save version bump. The last save bump was v28 (#902).
- Derek's rules: finish the current task first, and new asks go to the bottom of the queue. Optional review nits never start a push. Do not subscribe to other threads' PRs.
- GitHub comments end with the Claude Code footer. Never put ids, names or model ids in the public repo or CI logs; diagnostic scripts print counts only.

## Tools
- Gate: `cd games/cat-cafe && ./check.sh` (rojo sourcemap, luau-lsp analyze, selene, stylua --check). In a cloud container, download the binaries from rokit.toml into the scratchpad.
- Specs: `node run-tests.mjs --filter <substring>` in games/cat-cafe/tools/cloudcheck.
- Drift: do not run stylua over existing tests/ files that already have drift. Check with `stylua --check <file> | wc -l` against origin/main.
- Live read-only checks: the run-luau.yml workflow (workflow_dispatch with a script name in tools/opencloud/), triggered on main. After the group move it returned HTTP 403; Tools-Agent owns the key. Scripts: leaderboards/LeaderboardCheck.luau and ProfileActivityCheck.luau, also in this folder.
- Studio debug: `game.ServerStorage.CatCafeDebug:Invoke(...)`. For example, Debug.starterCat resets the Bellhop claim.

## Gotchas
- Studio playtests never write DataStores or leaderboards and miss landed work, so test on the live build.
- When modules.md conflicts, take main's copy and reapply your lines. Use merge commits after the first push and never rewrite history.
- The cannon timing is split: Config beats are mine, and the arc preset in Effects belongs to Animation-Engineer. Change both together.
- Net swing: the server judges NetSmackDelay after arrival. The NetHidden attribute (set while carrying or on the Town Square) hides the net and blocks the swing.
- Leaderboards: writes happen on join, every 300 s, on rank up and on leave. Reads happen every 120 s. Leaderboards.withPresent merges in the players in the server.
- Bellhop stand: the client Effects/Bellhop.luau sitCopy clones Assets.CatCafe_Cat_BellhopCat_Sit over the baked cat, and the server StarterCatService handles ClaimStarterCat.

## Thread ids (prefix cmsg_013qN89qm42ki2LesckytTSM)
Tools-Agent 6XTCMHG9u1c1T1A8uBVAfT, Review-Agent 7P975XMiTxA9sN6Ft85cEZ, UI-Engineer 6QXL8ExqqUuFhCdYaGLXJ4, QA-Planner AS2fYFBbbv9NXWy1nNAAYw, Design-Agent KsP3S4VERwBWqZX1hHEe1i, Model-Agent WbeLw3w4qi6kiquNrMoEnr, Sound-Agent T3QTy8WanaTnXFX4NnPcob, Animation-Engineer JUGKdWH1vRZt4ySXtx5hGH, VFX-Agent D7EaraCumtL1284Pp5jMCu.

## Next steps
Pick up the next open gameplay issue, if any. Otherwise wait for Derek or the coordinator.

## Live game freeze (Derek 2026-11-09 03:30 UTC)
The game is live. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.

## Start-up steps
1. Read this file, then the repo CLAUDE.md and docs/engineering/modules.md.
2. Check the open gameplay issues on GitHub and the coordinator's latest note.
3. Post a checklist, claim one issue and work it on a branch, following the process above.

## Library
This folder is /mnt/project-files/Gameplay-Engineer/ (synced by Sync-Agent to the private library repo; never add that repo to project settings). Older notes: handover-2026-11-03.md, leaderboards/ diagnostics, bigger-cafes/ world scans.
