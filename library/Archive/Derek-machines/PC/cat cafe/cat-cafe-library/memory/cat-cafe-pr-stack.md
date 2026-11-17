---
name: cat-cafe-pr-stack
description: Cat Cafe PR state on 2026-10-26 19:15 UTC (main 3869153 after #34; open #18, #31, #35, #36), plus the lessons on retargeting, re-running CI and shared memory edits
metadata:
  type: project
  modified: 2026-10-26T21:54:20.720Z
---

State at 2026-10-26 19:15 UTC on derekburnz/purr-pot (verified against the live PR list):
- Merged through #33 except the open ones below; main 4d9b48a after #32 (effects list v0.2, docs only). Milestones: #1 CI gate and docs; #4 cat stats; #5 and #8 UI; #2 third-party skills; #9, #12, #20 QA abuse client and StyLua clean tests; #11, #13, #14 design v0.2 (245 tests); #15 and #17 asset round 2 and the FBX Forward Z fix; #25 sound agent ([[cat-cafe-audio]]); #26 vfx agent ([[cat-cafe-vfx-animation]]); #27 design v0.3; #30 sound list v0.3; #32 effects list v0.3; #33 growth docs v0.3. #34 QA test plan v0.3.1 (merged 19:15 UTC by the QA thread on green CI, main 3869153). #41 synthesized P0 audio (merged 21:47 UTC, main 5e0fada); #45 client Audio module (merged 23:18 UTC, main 25d03f7); #63 ambience, jingles, upload script (merged); #69 v0.4 audio merged 2026-10-27 02:59 UTC (main 715b59d); #93 new-cat jingle only for isNew merged 03:26 UTC (main 2d8a88d); #132 v0.5 audio (sprint, shove, closed night cafe) merged 2026-10-27 08:22 UTC (main b4f71e7); #160 last 13 audio upload ids merged 12:39 UTC (main 775b25c); #77 client Effects v1 (vfx) merged 2026-10-27 02:57 UTC (main ce74db0, after #71 catching v0.4 and #79 part models); #133 Effects v1.1 for design v0.5 merged 08:31 UTC (main 8b0626f). Assets v0.3: #37 uniforms and eight cats, #46 traps, sparkle sprite and the upright re-centre (merged 22:00 UTC, main c6df51f); stations, dealer, gates and expansions paused as a patch ([[cat-cafe-asset-pipeline]]).
- Open: #18 (lead, LF line endings on Windows), #31 (design v0.3.1: bump claims, dealer window, rescue deadline, saves), #35 (reviewer check of #31), #36 (growth, data-model v0.3.1 Catnip).

Lessons:
- Changing a PR's base does not re-run CI (pull_request default types), so merge main into the branch and push, then merge only when both jobs are green on a head that includes the latest main. `gh api` PATCH of a PR base is refused for cloud threads. Deleting a base branch closes PRs on it, so retarget first.
- All threads post to GitHub as derekburnz, so approve/request-changes are refused; reviewer verdicts are comment reviews. Threads merge their own PRs: [[threads-merge-own-prs]].
- Same reason, every red CI run emails Derek as the triggering actor. Audit 2026-10-26 21:55 UTC: 24 of 148 check runs failed, all in-progress pushes on PR branches that later went green; main 38/38 green; no same-commit flip-flops, so no flaky tests. Advised Derek to untick Email for Actions under github.com/settings/notifications (System). Run `npm run check` in tools/cloudcheck before pushing to cut the noise.
- Shared memory files get overwritten from stale copies: re-read just before editing.

**Why:** threads stacked PRs on each other's branches, which hid base failures and needed retargeting after each merge.
**How to apply:** branch from main, one feature per PR, quote the CI gate's luau-lsp number (cloudcheck misses some strict errors, see [[cloud-session-tooling-limits]]). Check the live PR list before trusting this file. See [[cat-cafe-scaffold]], [[cat-cafe-engineering-state]].
