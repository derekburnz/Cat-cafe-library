---
name: surfacegui-top-axes
description: Roblox Top-face SurfaceGui canvas axes (probed in Studio Nov 19) and the pawsInFloor switch being on
metadata:
  type: project
  modified: 2026-11-19T17:49:20.380Z
---

A Top-face SurfaceGui on a default-oriented part: canvas top left is the part's (-X, +Z) corner, canvas +X = part -Z, canvas +Y = part +X. So canvasX = (Size.Z/2 - z) * PPS, canvasY = (x + Size.X/2) * PPS. Coded as shared/TownGround.CANVAS.

**Why:** #5479 assumed X along X and the Town Square paws landed off canvas; Sync's probe fixed it in #5483.

**How to apply:** use TownGround.pixel/facing for any floor drawing. pawsInFloor switched on Nov 19 17:48 UTC after Sync passed it on PC and phone (124 prints).
