---
name: cat-cafe-cannon-flight
description: Animation-Engineer's Cat Cannon flight (F84): CannonGlide.luau, cloud flyer, launcher camera, mountStaged for the intro; PRs #573 and #581
metadata:
  type: project
  modified: 2026-10-28T14:46:48.518Z
---

F84 (hometown-cannon.md 3b and 7). PR #573 merged 2026-10-28 14:36: Effects/CannonGlide.luau plus poses in Avatar.luau (Presets.cannonPose: hop 0.4, boom 0.5, gone 1.4, drop 2.4, touch 2.62, ends 3.0). The server anchors the root (seat, then pad from CannonTeleportAtSeconds); the client moves the body through the Root joint Transform, so every client draws every flight. Launching cleared before 2.4 = called off.

Cloud flyer (Derek 13:56 "make the cloud cutscene a little better"): CannonGlide.mount clones the character into a ViewportFrame inside VFX's tunnel (Presets.cannonGlide). init.luau calls Cannon.setGlide(CannonGlide). Launcher camera binds at RenderPriority.Camera (Scriptable, back to Custom at 3.0); VFX's Context.shake at +1 is the only boom shake.

PR #581 (merged 2026-11-01 22:05): CannonGlide.mountStaged(rider, zIndex, model, from, seconds) for VFX's staged intro shot 2 (#580); Avatar.glide(seconds, span?) squeezes rise, open and dive into the span.

Clip /mnt/project-files/Animation-Engineer/cannon-flight.mp4; preview scenarios cannon, cannonLand, cannonGlide in assets/cat-cafe/anim/preview/avatar.luau. Derek 14:05 asked to push the latest to Roblox; Tools-Agent publishes merges.

**Why:** the flight spans VFX's Cannon.luau, Tutorial's intro and GE's server timing.
**How to apply:** timing changes must match VFX's Presets.cannon and GE's CannonTeleportAtSeconds; Studio check still owed. Related: [[cat-cafe-anim-carry-stuck]], [[cat-cafe-vfx-animation]].
