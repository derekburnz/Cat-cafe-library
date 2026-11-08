# Store picture render scripts (Tools-Agent, 2026-11-03)

How the set 3 pictures and their 2026-11-03 reworks (the _v2 files in ../store-pictures-2026-11-02-set3/) are made.

- Blender 4.x as a Python module (`bpy`) in a venv next to these folders: `../.venv-bpy/bin/python`. The scripts import
  the repo's generator from `assets/cat-cafe/blender` (build_all.all_assets()), so a checkout of derekburnz/Cat-Cafe
  must sit where render_store.py looks for it (see the path at its top).
- `robloxav/r6.py` and `rbxm.py` build the real R6 default avatar (Pal Hair, Blue and Black Motorcycle Shirt, Dark
  Green Jeans, catalog faces). They download Roblox's own meshes and textures from assetdelivery.roblox.com into
  `robloxav/`. Those downloads are Roblox's files: keep them out of the public repo.
- Renders: `render_store5.py <shot> [--preview]` with shots cannon5 (O), earn5 (L), catch5 (N), rainbow5 (K),
  home5 (P). Each writes raw/<shot>_16x9.png, a mask and a json of screen points. The file chain is
  render_store.py > 2 > 3 > 4 > 5, each exec'ing the one before.
- Titles and glow: `compose5.py [thumb_cannon5 thumb_earn5 thumb_catch5 thumb_rainbow5 thumb_home5]` (chain compose.py
  > 2 > 3 > 4 > 5), fonts LuckiestGuy, LilitaOne and Fredoka in ../fonts. STORE_OUT overrides the output folder.
- `before_after.py OL | NKP` makes the before and after sheets.
