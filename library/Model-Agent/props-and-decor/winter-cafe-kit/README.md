# Winter Cafe kit (#1949), parked 2026-11-07

Built for release.md section 4a (Winter Cafe event, 12-05 to 01-02). Derek's Set 11 answers dropped the event to focus on launch (PR #1958), so this never became a PR. Everything is here to pick up later.

## What it is
| Asset | What | Tris / budget |
|---|---|---|
| `CatCafe_Accessory_WinterScarf` | red knit scarf, cream stripes, knot and two fringed tails; new neck slot `Outfit_WinterScarf` (accessories.NECK_LOOKS) | 540 / 600 |
| `CatCafe_Decor_SnowyCatTree` | two-level cat tree with den, snow caps, icicles, fir sprig | 1412 / 2500 |
| `CatCafe_Decor_CocoaStand` | cocoa counter under a striped awning, mugs, COCOA board, `_Bulbs` | 1932 / 3000 |
| `CatCafe_Decor_SnowCatStatue` | snow cat with scarf | 548 / 2000 |
| `CatCafe_Decor_WinterGarland` | freestanding garland arch, ornaments, `_Bulbs` | 1632 / 3000 |
| `CatCafe_Plot_SignSnowyBoard` | sign style: pine green board, wooden frame, snow and icicles, holly, snowflakes (returns root, `_SignBoard`, `_Frame` like signstyles) | 1776 / 3000 |
| `CatCafe_Plot_WinterSnow` | snow overlay at the Plot pivot: roof, ridge, chimney, icicles, awnings, sills; `_Frost` on the front windows. Nothing collides. Built for 44 x 34 | 2564 / 4000 |
| `CatCafe_Town_SnowflakeStall` | chalet stall, SNOWFLAKES board, garland and `_Bulbs`, shopkeeper Snow (scale 1.5) in the scarf (`_Cat_Prop` rides Head), PromptAnchor at (0, 3, -2.5) | 6634 / 7000 |

Toolkit QA: 0 visible overlaps and 0 floating parts on all eight.

## Restore
1. `git checkout -b <branch> origin/main` in Cat-Cafe, then `git apply winter-cafe-kit.patch` (made against the commit in `base-commit.txt`; it touches `accessories.py`, `build_all.py` and adds `winter.py`).
2. `cd assets/cat-cafe && /home/user/.venv-bpy/bin/python blender/build_all.py --only WinterScarf,SnowyCatTree,CocoaStand,SnowCatStatue,WinterGarland,SignSnowyBoard,WinterSnow,SnowflakeStall --render --samples 16`
3. Still to do: rebuild the cats (`--only CatCafe_Cat_`) so every cat gains the `Outfit_WinterScarf` attachment, check only that attachment changed; add PIVOT_NOTES and STUDIO_NOTES for the eight assets; re-check the scarf and stall if Set 11 changed them.
4. Hand-offs then: Gameplay (scarf look `{piece="WinterScarf"}` at 3%, decor rows, sign row, stall placement and prompt, event flag showing WinterSnow), UI (sign text colour, white reads on the green), VFX (snowfall).

## Pictures
`winter-cafe-kit-sheet.jpg` has everything on one page; the single renders sit next to it.
