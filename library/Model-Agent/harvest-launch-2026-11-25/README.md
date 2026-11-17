# Harvest Hollow launch art (Model-Agent, 2026-11-17, issue #5084)

For the Harvest Hollow launch on Wed Nov 25, in the style of the Rescue Me ad (one big subject, blue sunburst, huge words). Sizes confirmed by Growth-Agent. Derek uploads; no dates and no "free" in the pictures (the post and description copy carry the dates).

| File | Use | Words |
|---|---|---|
| CatCafe_Thumb_HarvestHollow_1920x1080.png | game thumbnail | HARVEST HOLLOW! / CATCH HARVEST CATS |
| CatCafe_Icon_HarvestHollow_512.png | game icon variant | HARVEST! |
| CatCafe_Post_HarvestHollow_1200x1200.png | group post picture | HARVEST HOLLOW! / CATCH HARVEST CATS |

The cat is Maple Leaf (Legendary), one of the eight Harvest cats, peeking over the area's giant pumpkin. Autumn only, no costumes, no Secret cats, no dragon, no crate. `sheet.png` shows all three plus the 150 px and 48 px checks. The older orange poster (`harvest-week-2026-11-25/final-2026-11-15/`) is still there if Derek prefers it for the post.

Sources: `src/hh_launch.py` (layout, needs `ads.py` from `../store-and-ads/ads-women-2026-11-12/src/` and FA_EV / EV_FONTS at `../store-and-ads/update-2026-11-12`). Cut-out by `src/cut2.py` with CUT_RBX pointing at the Harvest models from the game repo branches `claude/harvest-cats` and `claude/harvest-world` (not on main until the Nov 18 fold):

    CUT_S=48 CUT_EL=6 CUT_AZ=15 cut2.py cut/hero2.png 1600 "CatCafe_Harvest_Pumpkin@0,-0.4,0,0,1.25;CatCafe_Cat_MapleLeaf@0,0.6,0.4,0,1.6"
