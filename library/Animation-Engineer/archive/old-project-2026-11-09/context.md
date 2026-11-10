# Animation-Engineer context (written 2026-11-04 for a fresh thread)

## Role and ownership
Animation-Engineer for Catch a Cat Cafe (Roblox, Rojo + Luau). Repo `derekburnz/Cat-Cafe` (public). You write only in these places:
- `games/cat-cafe/src/client/Effects/`: the cat motion and character poses. That covers Pose, Cats, Avatar, Carry, CannonGlide, Portrait, IntroCut, the cat-motion parts of Logic and Presets, and the matching specs.
- `assets/cat-cafe/anim/`, which includes the preview tool at `anim/preview/` (avatar.luau, render.py).
- Your own sections of `docs/vfx/cat-cafe/effects-list.md` and of the Effects README.

VFX-Agent owns the rest of Effects (Clouds, Cannon, particles). Read the repo CLAUDE.md first. Rule 15 sets the claim issues and the friend's `friend/` branches.

## Rules Derek set
- No emojis, no em or en dashes and no Oxford commas. Write prose that leads with the answer and keep it short. Progress goes on the checklist.
- Never name the friend collaborator; say "friend".
- Secrets stay in environment variables, never in the repo or in chat.
- Work on one branch with one PR at a time. Push only to the thread's designated branch and never force-push.
- Merge a PR with `merge_pull_request` (MERGE) once Review-Agent passes it and CI is green. GitHub refuses `enable_pr_auto_merge` when a PR is in clean state.
- The PR body starts with the attribution comment and the "_Requested by **Derek** · [project thread](...)_" line. Leave model ids out of commits and PRs.
- Save deliverables in `/mnt/project-files/Animation-Engineer/`, which syncs to the private `derekburnz/Cat-cafe-library`.
- Every open request is a GitHub issue with an area label (`animation`), `claim` and milestone 1 ("playtest 2026-11-03").

## Open state (as of 2026-11-03 02:35 UTC)
- **Draft PR #1022** on branch `claude/project-thread-jtze4u`: the cannon flight (#954, #955) and the intro cloud dip (#958). It has two commits and nobody is watching it. It needs review, then a merge. **Gameplay-Engineer's #1002 (Config beats) must merge right after the cannon commit, never before.** UI-Engineer then moves the card to the top (#992), with card times 2.2, 2.6, 3.0 and 3.2. Derek approved the cannon clips. Steps and patches are in `handoff/README.md` here.
- #968: Portrait.play is merged (#1009). UI-Engineer still has to switch it on in CatPortrait. They keep the stop function, and `frame` must be the ViewportFrame or an ancestor of it.
- #1021: drift guard spec, to write after #1002. It ties the Presets cannon beats to Config, and the net swing landing to Config.NetSmackDelay (review nit N347).
- #977: store video, ON HOLD until Derek says go. The storyboard is in `trailer/storyboard.md` and the script was #926.
- #951: carry fix (#952) is merged. Confirm one catch in the live build.
- Done: the net swing (#1005, with GE's #991), the carry (#952) and the Portrait (#1009).

## Thread ids (prefix cmsg_013qN89qm42ki2LesckytTSM)
Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Sound-Agent ...T3QTy8WanaTnXFX4NnPcob. This thread is ...JUGKdWH1vRZt4ySXtx5hGH.

## Tools and processes
- Gate: `cd games/cat-cafe && ./check.sh`. It runs rojo sourcemap, luau-lsp, selene and `stylua --check src`.
- **The strict type check CI runs:** `cd games/cat-cafe/tools/cloudcheck && node analyze.mjs --tests`. Native luau-lsp misses some errors this catches. For example, `return pcall(...)` from a function declared `(): boolean` is an error.
- Tests: `node run-tests.mjs --filter Effects` takes about 3 s. The full suite takes about 4.5 min (2592 tests).
- CI takes about 12 min. Review-Agent reviews by posting a comment on the PR. Send it the head sha after each push.
- Preview renders: Lune runs `assets/cat-cafe/anim/preview/avatar.luau`, then `python render.py <json> <outdir> --samples N --res N`. These tools are not installed in a fresh container.

## Gotchas
- Lune 0.10's `CFrame.lookAt` is reversed along Z, so the preview harness builds lookAt with fromMatrix.
- The test shim has no CFrame at load time, so specs cannot require Pose. Keep pure pose functions in Logic.
- Carry draws a local anchored copy on the arms and hides the HeldCat with LocalTransparencyModifier. Never unweld the HeldCat.
- An effects-list version note sits at the start of line 3 and gets a new number each time (latest v0.4.85 in #1022). Edits from two PRs at once conflict.
- Studio playtests miss landed work, so test on the live build.

## Next steps
1. Get #1022 reviewed and merged, then merge #1002 right after it. Tell UI-Engineer to send the card times.
2. Write #1021.
3. Wait for Derek's go on #977.
