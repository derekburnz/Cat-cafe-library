---
name: cat-cafe-spin-wheel-model
description: Spin Wheel station model (PR #419): why the placeholder flipped, the Wheel/Pointer/RimLight contract, host cat Dazzle, footprint
metadata:
  type: project
  modified: 2026-10-28T01:30:53.885Z
---

PR #419 (Model-Agent, 2026-10-28 01:30 UTC, auto-merge on) replaces the placeholder `CatCafe_Street_SpinWheel` (builder `assets/cat-cafe/blender/spinwheel.py`). Derek asked at 01:03 as top priority: the old wheel "flips it over and over" and parts floated.

- Flip cause: the placeholder set Wheel.PrimaryPart to a disc rotated (0,90,0), so the Model pivot's Z lay in the wheel face (a Model with a PrimaryPart ignores WorldPivot). VFX-Agent's #410 made Effects/Wheel.luau derive the axle from the disc's thinnest axis instead.
- Contract: `..._Wheel` Model holds every turning part, pivot at hub (0, 6.5, 0), identity, Z = axle to the back; biggest part = Cylinder disc (0.3, 8.44, 8.44). Slice k sits (k-1)*60 deg round; rest angle -(k-1)*60. `..._Pointer` one part outside; 16 `..._RimLight` Neon. Wheel, Pointer, RimLight CanCollide false. PromptAnchor (0, 3, -2.9).
- Footprint 13.6 x 5.2, 13.8 tall (placeholder 7 x 4). Host cat Dazzle (tuxedo, top hat, bow tie, mic) is decor only; Design-Agent told.
- Sheet: /mnt/project-files/Model-Agent/spin-wheel-before-after.png. Scratch helper wheel_spin.py turns the Wheel for renders (box corners overstate radius; true max 4.23).

**Why:** a later thread touching the wheel or its effects needs the axle contract and why the placeholder failed.
**How to apply:** keep the disc the biggest part with its thin axis on the axle when editing; rerun toolkit QA (0 visible, 0 floating). Related: [[cat-cafe-rewards]], [[cat-cafe-town-layout-v3]].
