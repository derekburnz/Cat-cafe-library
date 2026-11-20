---
name: beam-texture-trap
description: The built-in particle smoke texture draws as nothing on a Beam in this game; soften beams with stacked bands instead
metadata:
  type: reference
  modified: 2026-11-14T02:04:27.372Z
---

Found in Studio by Review-QA on 2026-11-14 (PR #4085, the Snowy northern lights): a Beam with `Texture = rbxasset://textures/particles/smoke_main.dds` (Presets.textures.smoke) was invisible at Transparency 0, LightEmission 1 and Brightness 2.5. Clearing the Texture made it show at once.

**How to apply:** do not put the particle textures on a Beam or a Trail. The Shove trail's texture was removed in PR #4140 (2026-11-14) without a Studio look, since that needs a 2 player local server which Review-QA's PC session cannot start; a ShopCats floor decal (Effects/ShopCats.luau) still uses the smoke texture and is unchecked. For a soft edge across a beam, lay two or three thinner Beams over a wider one on the same attachments, each faint, so their light adds up toward the middle; fade the ends with Transparency keypoints. A bare beam at transparency 0.4 reads as a solid sheet; start near 0.7 to 0.8 per band.

Also: effects that sit high above the follow camera cannot be judged from Review-QA's PC, because they may not script the camera or character during Play. Give such effects a Studio test height (AreaAuroraTest = "snowy,12"). See [[motion-fx-new-areas-2026-11-14]].
