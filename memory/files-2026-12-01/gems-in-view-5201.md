---
name: gems-in-view-5201
description: Rarity gems over strays (#5201, Derek Nov 18): #5203 merged 10:29 UTC, gems show for strays on screen within 300 studs
metadata:
  type: project
  modified: 2026-11-18T10:29:57.836Z
---

Derek Nov 18 10:00 UTC: gems above cats did not show until close. Old rule was the 12 nearest strays within 80 studs.

#5203 (merged Nov 18 10:29 UTC, no switch): a stray gets its gem when it is on screen (WorldToViewportPoint, 0.08 edge margin) and within 300 studs. Cap 24, or 16 when Context.tier is low (device tier or Low performance, so a strong phone gets 24). Settings in Presets.rarityMark.inView.

GE confirmed the 300 reach stays under StreamingTargetRadius 384 (#5204 areaWhole does not change stray streaming).

Open nit from Review-QA: the Presets comment says phones get 16; reword to "low tier" in the next Effects PR.

**How to apply:** if gems are reported missing far away again, check streaming first (strays past 384 studs are not on the client), not the gem cap.
