# Animation-Engineer handoff (2026-11-03 02:30 UTC)

Derek's weekly usage ran out. These two finished changes are now pushed as **draft PR #1022** (branch `claude/project-thread-jtze4u`, two commits on main after #1009). Review and merge that PR, or apply these same patches on a `friend/` branch. Both are tested and ready.

## Patches (apply in order)
1. `0001-Cannon-flight-...patch`: the longer cannon flight and hero landing. Fixes #954 and #955. Derek approved the preview clips (thumbs up at 02:27). The clips are in `../cannon-flight/`.
2. `0002-Intro-soft-cloud-dip-...patch`: the cloud dip over each far location jump in the intro. Fixes #958.

Each patch carries its own effects-list entry (v0.4.84 and v0.4.85) and README rows.

## How to land them
1. PR #1009 (the living card picture, effects-list v0.4.83) merged at 02:33, so the patches apply on main.
2. Create a `friend/` branch from main, then run `git am 0001-*.patch` and open the cannon PR with "Fixes #954, Fixes #955".
3. Run the gate: `cd games/cat-cafe && ./check.sh`, then `cd tools/cloudcheck && node analyze.mjs --tests && node run-tests.mjs`. Native luau-lsp misses some strict errors that `analyze.mjs` catches.
4. Once Review-Agent passes it, merge with a merge commit.
5. Right after that, merge Gameplay-Engineer's #1002 (Config CannonLaunchSeconds 4.0, CannonTeleportAtSeconds 2.6, CannonCloudsAt 2.0, CannonTouchdownAt 3.5, Intro.STAND_AT 2.05). Its review has passed; if it has gone dirty, merge main into `engineer/cannon-beats` first.
6. UI-Engineer's card times follow (the card moves to the top, #992; card times 2.2, 2.6, 3.0 and 3.2). Sound's #1003 is already merged and reads the Config keys.
7. Repeat steps 2 to 4 with `0002-*.patch` for the intro dip. Gameplay-Engineer's hook (#1007) is already merged.

Checked at 02:30: both patches merge cleanly with main at that time. Strict type check found 0 errors, and all 301 Effects specs pass. The cannon alone also passed the full suite of 2592 tests.

## Smaller follow-ups
- A drift guard spec, to add after #1002 merges. It checks that Presets.cannonPose.ends and Presets.cannon.endAt equal Config.CannonLaunchSeconds, that gone and puffAt equal CannonCloudsAt, and that touch and landAt equal CannonTouchdownAt. The teleport must fall inside full cloud cover. EffectsNetHold's 0.22 landing should read Config.NetSmackDelay (review nit N347).
- #968: UI-Engineer switches `Portrait.play` on in CatPortrait after #1009 merges. Keep the stop function and call it on destroy and when the model is swapped.
- #951: the carry fix (#952) is merged. Check one catch in the live build.
- #977: the store video is on hold until Derek says go. The storyboard is at `trailer/storyboard.md`.
