---
name: cat-cafe-tackle-poses
description: F74 Tackle character poses (Animation-Engineer, PR #367, fix #411): code-driven poses on any avatar, timers, attributes and who owns what
metadata:
  type: project
  modified: 2026-10-28T01:30:00.000Z
---

Derek 2026-10-27 22:31 turned the Shove into a Tackle (design v0.11, F74, docs PR #356, P0 for the friends alpha). Design-Agent asked Animation-Engineer for four player-avatar moves; built in PR #367, merged 23:08 (Review-Agent pass; N209 FuzzyEq fix in), in the publish batch Derek asked for at 22:50 (Tools-Agent told). Captioned preview clip: /mnt/project-files/Animation-Engineer/tackle-poses.mp4.

- Poses are code, not uploaded clips: `Effects/Avatar.luau` (pure key poses, `Avatar.at` timeline, `bind` (any rig since #411), `solve` lowered so the lowest part rests on the floor) and `Effects/Tackle.luau` (reads attributes, writes Motor6D.Transform in PreSimulation, eases in/out, resets joints the Animator leaves alone, lets go if the player moves faster than 8 studs/s after the push or lunge). Numbers in `Presets.tacklePose` (VFX-Agent owns `Presets.tackle`, the dust and stars, PR #359).
- Timers agreed with Gameplay-Engineer (22:42): lunge 0.35 s (LinearVelocity 12/0.35 on the tackler's client, removed on a hit), hit window grace 0.25, miss recover 1.2 s from `TackleMissAt`, hit recover 0.4 s from the target's `ShovedAt`, target held 0.25 s push + 0.8 s (up at ShovedAt + 1.05). Downed players are held by disabling PlayerModule controls, not WalkSpeed or PlatformStand. Config names TackleLungeSeconds, TackleHitGraceSeconds, TackleHitRecoverSeconds, TackleMissRecoverSeconds, TackledDownSeconds (read optionally).
- 2026-10-28 01:00 Derek (version 23): only the dash showed, no pose. GE confirmed the attributes and Moments match. Cause: bind only read R15 Motor6Ds by name and ran once, deferred. Fix PR #411: joints found by the parts they join (Motor6D or AnimationConstraint, R15 or R6; turns conjugated into each joint's axes, R6 has no waist, elbows or knees), rig re-read on any joint added or removed, 1 s retry while no rig. Writes go through a `write()` helper because luau-lsp cannot write Transform through the Joint union.
- Asked Gameplay-Engineer for `Moments.TacklePress` (Vector3, at the press) and `Moments.TackleRefused` so the tackler's own dive starts at the press; Tackle.luau looks them up optionally.
- Preview: `assets/cat-cafe/anim/preview/avatar.luau` (stand-in blocky R15 from plain tables, since Lune hands out a new userdata per instance read and Avatar keys tables by instances), scenarios miss, hit, behind, `render.py` camera "profile" and a fixed `box`. Box widening (-17.5, -23.5, +2.5) is in the carry pose work.

**Why:** a later thread tuning the tackle or adding player poses needs the contract without re-asking.
**How to apply:** tune poses in Presets.tacklePose and re-render with avatar.luau; keep timings tied to Config. Related: [[cat-cafe-animation-engineer]], [[cat-cafe-vfx-animation]].
