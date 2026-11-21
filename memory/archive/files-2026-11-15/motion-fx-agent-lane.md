---
name: motion-fx-agent-lane
description: Motion-FX-Agent open work, PRs, asset ids, upload and moderation-check process as of 2026-11-13 01:00 UTC
metadata:
  type: project
  modified: 2026-11-11T23:59:18.852Z
---

Motion-FX-Agent (merged VFX, Animation, Sound lanes) state on 2026-11-13 01:00 UTC. The full restart handoff is the "Current state" part at the top of library/Motion-FX-Agent/Motion FX Agent.md (Cat-cafe-library, merged PR #10).

- Merged 2026-11-12 (most unseen in game, need a Studio look): Mouse Dash fx, launch banner, Mystic Pool cutscene, loot card, spa toggle, Secret cat effects (inert until `secretCats`), Tier 6 glows, rainbow on dark cats, pet a cat, paw trail, CoatWords, TagHeight, Trampoline, EdgeShade hint. Pictures: /mnt/project-files/Motion-FX-Agent/for-derek-2026-11-12/.
- 2026-11-13 03:30 UTC: all merged: #3528, #3540, #3552, #3547, #3543, #3559 (merged by mistake unparked; Studio far-zoom PASS, kept), #3761, #3762, #3763, #3764, #3775 (rescue Give up in corner on touch, #3556). No open PRs of mine. Derek asleep with blanket OK.
- 2026-11-13 05:20 UTC: #3798 fxLite (passed, armed), #3816 bag colour tabs on short screens (passed, armed), #3818 burst emitter pool cap for #3743 (with Review-QA). Particles.burst pools one emitter per preset+tint; any new caller with a continuously changing tint is now safe (LRU of 48).
- StyLua must not be run on tools/cloudcheck/uigate-scenes.luau (it is not StyLua formatted; it rewrites 20k lines).
- UI gate sweeps: one process takes 30+ minutes; run `uigate.mjs --profile X --shard k/8 --save dir` four at a time in the background, then `--profile X --merge dir --out out`.
- Moderation check: dispatch `run-luau.yml` on main with script=AssetCheck.luau and ids="<id> <id>"; it loads each asset on a real Roblox server (containers cannot reach Roblox hosts) and prints fetch, length and ours=.
- Uploads: `upload-image.yml` (path, branch, owner=group, type=Image) and `upload-audio.yml` (ref main, branch, only=<file stem>, owner=group, dry_run=false, record=uploaded.json). The run only prints the id; add it to Cues.luau, uploaded.json and the audio README by hand. Derek's 21:06 OK covers these.
- Never `gh run watch` long; full `run-tests.mjs` takes 14 min, use `--filter <Spec>`.
- `effects-list.md` conflicts often (everyone appends); keep both sides.
- The CI gate's luau-lsp is stricter than the cloud analyzer (type a table lookup of RBXScriptConnection as optional before a nil test). The library repo has no auto-merge; merge its PRs directly (Derek: library PRs always merge, do not ask).
- Before any issue: claim label, comment, search open PRs for its number (duplicates happened). uigate runs locally: node uigate.mjs --scene X.

Related: [[cat-cafe-current-state]], [[derek-preferences]]
