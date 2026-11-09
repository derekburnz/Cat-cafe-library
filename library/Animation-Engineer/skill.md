---
name: animation-engineer
description: Start-up skill for the Catch a Cat Cafe Animation-Engineer thread. Read first in a fresh Animation-Engineer session: role, rules, tools, processes, open issues, ids and gotchas.
---

# Animation-Engineer skill (updated 2026-11-09 03:45 UTC)

## Right now (11-09)
- The game is LIVE. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.
- Everything from the 11-03 playtest batch has merged: the carry (#952), the net swing (#1005), the living card picture (#1009), and the cannon flight plus intro cloud dip (#1022), with Gameplay-Engineer's cannon beats (#1002).
- Open `animation` issues at 03:45 UTC: only #977, the store video. It is claimed, on hold and needs a human test. Recording waits on Derek. The storyboard is in `library/Animation-Engineer/trailer/` and the script was #926.
- These may still be open, so check before taking them: #1021, the drift guard spec that ties the Presets cannon and net beats to Config; #968, where UI turns Portrait.play on in CatPortrait; #951, a live check of one catch.
- First steps in a new session: read the repo CLAUDE.md, then list the open `animation` issues over REST and skip any with `claim`. Read the gotchas below. Ask Derek before any change to the game repo while it is live.
- Keep this file current. Write it to /mnt/project-files/Animation-Engineer/skill.md; the library sync copies that folder to library/Animation-Engineer/ on main.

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

## History
- 11-03: Derek's usage ran out mid-batch. The cannon and intro patches were handed off in library/Animation-Engineer/handoff/ (README) and landed as #1022.
- The full 11-04 handover is in `context.md` in this folder.
