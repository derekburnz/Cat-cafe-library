---
name: cafe-grows-model-side
description: "#4543 cafe grows with rank ups, model side: sized _WxD assets, placing rule, wall_fit --sizes, which Layout points move, what is left"
metadata:
  type: project
  modified: 2026-11-17T09:54:14.637Z
---

#4543 (switch `cafeGrows`, off; Gameplay-Engineer's PR #5063 with `shared/CafeRoom.luau`). Rooms: 44x34 (Tier 1, 2), 48x37, 52x40, 56x43, 60x46 (Tier 9, 10).

- Sized models are the base name plus `_<W>x<D>`, built by `assets/cat-cafe/blender/plotsizes.py` (a second copy of plot.py, yardfence.py and themes.py per size): shells, Interior, ForRent, Tier1 to 5, YardFence, and since PR #5064 (Nov 17) ThemeGarden, ThemeGrand, ThemeGrandChandelier.
- Placing rule: each is centred on its own room; place at plot pivot * (0, 0, (D - 34) / 2); fall back to the base name. Keep the Asset attribute as the base name (Effects/Themes matches the chandelier by it).
- No sized art needed: door sets (front door never moves, back door keeps x -11 to -5), sign styles and theme signs (board at x -8 to 8 on the front wall).
- Layout point rules given to GE (now in CafeRoom.point): side-wall points move out by (W - 44) / 2 and scale z as (z + 17) * D / 34 - 17 (the model's side windows and pictures scale from the room's middle); back-wall points move back D - 34 keeping x; front points under a window (|x| >= 10.5) follow the window (centres at W/2 - 7).
- `wall_fit.py --sizes` (needs bpy) mirrors those constants in `room_point`; PASS at all five rooms on Nov 17. Rerun if GE changes SIDE_BAND, BACK_BAND, FRONT_BAND or FRONT_WINDOW_X. It does not cover perch slots, beds or baristas.
- Motion-FX audit Nov 17: no client effect uses fixed plot points; they find parts by suffix (`_Bulb`, `_Glow`, `_Chimney`), so sized pieces must keep those suffixes.
- Left: Sync's Studio look at Garden and Grand at 48x37 and 60x46 before switch-on. Renders: project files `Model-Agent/cafe-grows-themes-2026-11-17/`.
