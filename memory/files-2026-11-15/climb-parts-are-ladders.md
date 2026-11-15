---
name: climb-parts-are-ladders
description: `_Climb` parts in the models are invisible TrussPart ladders players really climb, so the Climbing state cannot be switched off globally (#4073, PR #4168)
metadata:
  type: project
  modified: 2026-11-14T09:23:05.886Z
---

Every art part named `*_Climb` is exported by `assets/cat-cafe/blender/rbx_export.py` as an invisible TrussPart behind a ladder's rungs. On main 2026-11-14: all 11 cannons (town plus ten camps) and the Park, Neighbourhood and Woods SetF85 sets (the Park slide's ladder, the Great Oak's). They are not ramps, whatever the comment in `Layout.luau` suggests.

**Why:** Motion-FX's first #4168 switched `HumanoidStateType.Climbing` off for the local character to stop the 64 AnimationTrack warning (#4073); Review-QA caught on 2026-11-14 09:19 UTC that it would break those ladders. Gameplay-Engineer's "nothing needs a climb" had been based on the name.

**How to apply:** #4168 is a draft with the safe shape (Climbing on only within 7 studs of a TrussPart). Gameplay-Engineer asked that it not ship before the Sunday 2026-11-15 update; it needs Review-QA's Studio look (climb a cannon and the slide, lean on the Playtime board) before arming. Before any change to Humanoid states or character physics, grep `assets/cat-cafe/rbx/*.model.json` for the class it would affect.
