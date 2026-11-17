---
name: cat-cafe-animation-engineer
description: Animation-Engineer thread (started 2026-10-27 18:13): owns Cat Cafe cat motion, the no-Studio preview tool, and Derek's animation asks (breath, z's, walking, pose changes, stretching)
metadata:
  type: project
  modified: 2026-10-27T19:47:00.000Z
---

Thread Animation-Engineer (cmsg_013qN89qm42ki2LesckytTSMJUGKdWH1vRZt4ySXtx5hGH), from 2026-10-27 18:13 UTC, for Derek's ask: "breathing cat slightly lifting and lowering cat belly while sleeping and Z's looping up and resetting", then (18:15) "also walking animations and changing between positions and stretching etc".

Ownership: Animation-Engineer owns `Effects/Pose.luau`, `Effects/Cats.luau`, the cat-motion parts of `Logic.luau` (Style/Body/Offsets types, idle, mix, gait, pant, hiss, breath, napZ, stretch...) and `Presets.luau` (motion, catPoses, nap) and the cat-motion docs. VFX-Agent keeps budgets (animatedCats, napLabels...), Context, Particles, Catch, Plots, Ambient, Shove, Wheel, init. New specs go in docs/vfx/cat-cafe/specs for QA to move (QA moved the old ones in #272).

PR #278 MERGED 18:44 (Derek 18:45 "that looks good!"): belly breath (`Offsets.belly` = studs the back rises; Pose swells Body blocks >= 1/4 body height in 1 % steps, review S70), `Logic.breath` shape, z's `Logic.napZ` one per breath out, BillboardGui uses StudsOffset. nap 0.09 studs / 3.2 s, doze 0.06 / 3.6, loaf 0.05 / 4.2.

Preview tool `assets/cat-cafe/anim/preview/`: Lune 0.10.4 runs the unchanged Logic/Presets/Pose on rojo-built Part cats (`dump.luau`, `scenarios.luau`); `render.py` renders in headless Blender (`pip install bpy` in a Python 3.13 venv), ffmpeg makes MP4/GIF, ~1.5 s a frame. Clips go to /mnt/project-files/Animation-Engineer/, not Git.

Derek 18:45 on the first clip (a plain Ginger seen from behind, face hidden): "use a current cat model next time to show". So clips use the Tabby (the orange cat of Model-Agent's pose sheets /mnt/project-files/Model-Agent/cat_poses_1.png, _2.png), the sheets' camera (front left, face to camera; Roblox direction -0.53, 0.37, -0.76), and working cats wear their role outfit (scenario `role`, dressed like CatPose.dress).

PR #284 MERGED 19:03 (clip cat-motion-stretch-walk.mp4): `Logic.stretch` (bow then each back leg), `Logic.settleSeconds` (lying down 1.2 s, getting up 0.9 s), walk one leg at a time below 3.4 studs/s, `gait.lookAhead` 0.7. Its style-change wake was replaced by #291. QA moved EffectsBreath (6) and EffectsStretch (9) to games/cat-cafe/tests/specs in #308 (2026-10-27 20:20); effects-list still says they wait, fix on next touch. Studio checks open for QA.

Derek 19:21 and 19:22 reworked it: stretch only when a cat gets up onto all fours to go somewhere, no wake if it is not moving, napping is an idle too (not only night), and paws show at the sides when lying or loafing. PR #289 MERGED 19:26 (Munchkin/Chonk/Tuxedo lying lift capped at the floor, `motion.lieGap`). PR #291 MERGED 19:35, Derek 19:46 "looks good" (clip /mnt/project-files/Animation-Engineer/cat-motion-nap-stretch-paws.mp4 and paws-before-after.png posted 19:37): the client stretch plays only from a stray's `StretchAt` attribute (server time); `Logic.wakes`, `Logic.asleep`, wakeDelay, wakeSpread and the seated reach are gone (seated cats never stretch); a still stray still stretches every 35-80 s. Sleep and loaf leg turns are `{-90,0,-30}/{-90,0,30}/{90,0,-26}/{90,0,26}`, and the manifest matches since Model-Agent's #296 (notes fixed in #299, merged 19:46). Server side is Gameplay-Engineer's #290: a third of wander pauses become 20-45 s naps with `Napping = true`; waking on its own sets `StretchAt`, clears Napping and walks 3.6 s later; a catch clears Napping with no StretchAt. #290 merges after #291.

**Why:** Derek judges motion from clips; the cloud has no Studio, and he needs to recognise the cat.
**How to apply:** render before/after clips with the preview tool for every motion change, on a sheet cat with its face showing. See [[cat-cafe-vfx-animation]], [[cat-cafe-cat-bodies]], [[cat-cafe-render-feedback]].
