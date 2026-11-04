# Model-Agent library

Render sheets and tools from the Model-Agent thread (3D models for Catch a Cat Cafe). The thread itself no longer attaches files; replies link here.

## Handover (2026-11-03 02:30 UTC, Derek's usage out; the friend takes over)
- Done and merged: bigger cafes 44 x 34 (#917, #921, #924; live v170 and v171), signpost removal (#927 with Gameplay #929 and UI #933; next publish), redesigned nets L1 to L4 (#989, merged 01:55; next publish). Tools-Agent is redoing the net shop icons `CatCafe_Icon_Net_L1` to `L4`.
- Open, both labelled `claim` and in milestone "playtest 2026-11-03": #949 Studio playtest of the bigger cafes (checklist in the issue), #950 F90 dishes OK'd by Derek 02:53; issue now the UI order bubble pictures (label `ui`).
- Sheets: `net-designs/` (nets today vs new), `bigger-cafes/` (before and after, size options, Gameplay handoff).
- Generated files conflict on merge (`exports/manifest.json`, `gates.md`, `toolkit_qa.md`): take main's, put back your own rows or rebuild your assets with `build_all.py --only <prefix>` so gates.md regenerates; usually only the header timestamp and asset count clash.
- New tools in `tools/`: `rbx_shot2.py` (renders rbx models with cats, args `<blender dir> <out> <prefix> model.json@x,z,roty ... -- name:ax,ay,az:lx,ly,lz:lens`), `merge_qa.py` (merge a partial toolkit QA run into `exports/toolkit_qa.md`), `rot_model.py` (stand a model upright for renders; nets use `90 180`), `net_sheet.py`, `cafe_scene_final.py` (furnished cafe at final points), `cafe_seam.py` (backdrop parts crossing the plate edge).

## Latest sheets
- `playtest-fixes-1030/`: Derek's 10-30 playtest fixes and the QA world scan rows (PR #630). `cafe-before-after.png`: the For Rent counter and painters' corner, curtain brackets and light hooks inside, the base into the ground, Tier 3 lights on rods and Tier 5's star rod. `back-doors-before-after.png`: CLOSED UNTIL SUNRISE on the lock rail of all six back door styles. `gold-leaf-trim-layer.png`: what the new `_Trim` layer holds (painted gold as a preview) for the Gold Leaf redo. `woods-before-after.png`: the new fern and leaf pile with a cat for scale.
- `cannon-before-after.png`: F84 hometown cannon in the Town Square where the fountain stood: the plinth, steps, ladder, fuse and golden cat statue, turned to fire at the Woods and the Alleyway, the moon cover at night, the landing pad, and the five camp cannons in their area colours, cats for scale.
- `camps-checkpoint.png`: F84 camps outside the Park, Neighbourhood, Woods and Sewer gates (the old gate is the name arch): landing pad, camp cannon at the back wall, carrier basket, SAFE ZONE stripe and theme props, from above and from a back corner, cats for scale.
- `drain-pipe-before-after.png`: the Sewer drain pipe trap before and after it got bigger (hole 1.3 to 2.7 across), a Tabby head first in its mouth at the stuck spot, front and side (PR #572).
- `dealer-cat-before-after.png`: the night dealer's own cat, a dark starry cat in a little violet hood like his, on a cushion at the back of his counter; the cart with the dealer and a Tabby for scale, the counter close up and from the side (PR #563).
- `f78-themed-cats-1.png`, `f78-themed-cats-2.png`: the ten F78 area-themed cats (Garbage Bag, Taxi, Jazz, Birdwatcher, Duckling, Balloon, Construction, Gardener, Gnome, Plumber), each close up walking and sitting from the front and behind, then at work in all four jobs and gold, a plain Tabby for scale (PR #557).
- `dealer-detail-before-after.png`: the night dealer and cart before and after the detail pass (face, trims, pouch, hood stars; jars, dried fish, little lights and a sack on the cart), by day, close up and at night, a Tabby for scale (PR #552).
- `forrent-customers-before-after.png`: the old blocky customers against the new townsfolk (six everyday looks and Rich, a Tabby for scale), seated at the cafe tables, and the For Rent cafe inside with its tables put away, chairs turned up (PR #546).
- `town-buildings-before-after.png`: the eight town buildings for the back alleys (Bakery, Townhouses, Warehouse with the fire escape, Grocer, Apartments, ClockHouse, MusicShop, NarrowHouses) against the old brick backs, the lane at night, each building with a Tabby for scale and the three picture signs (PR #535).
- `dealer-before-after.png`: the night dealer before and after the cleaner-look pass, beside the cart by day and at night, a Tabby for scale (PR #534).
- `collector-checkpoint.png`: the Cat Collector (grey tabby in a tweed coat and bowler, magnifying glass up to his eye), front, three-quarter, right side, back and the glass up close, a Tabby for scale (PR #532).
- `f80-doors-checkpoint.png`: F80 door sets (front and back) with their cat flaps on the cafe, cats for scale, the front leaves open, any flap on the cafe's own door, and night (PR #519).
- `mystery-visitor-checkpoint.png`: the Mystery Visitor (hooded cat in a starry capelet) at a cafe table with a plain Tabby opposite for scale, front, back, side and its gift (PR #530).
- `potions-checkpoint.png`: the seven potion bottles with a cat for scale and their icons at 512 and 48 px (PR #526).
- `crates-icons-checkpoint.png`: the six Cafe Crates closed, with lids open and as golden twins, cats for scale, and the 19 shop icons (crates, Star Treat, perks, nets) (PR #524).
- `night-sign-before-after.png`: the night gate sign, before and after the close-read pass (PR #520).
- `f79-bedtime-checkpoint.png`: F79 cat beds and sleep spots on the cat trees and the Cat Tree Tower, cats on every spot (PR #511).
- `back-door-checkpoint.png`: the cafe back door with its cat flap, shut, open, flap swinging and night sign (PR #509).
- `neighbourhood-v32-before-after.png`: Neighbourhood at 280 x 280 (PR #505).
- `sewer-v32-before-after.png`, `woods-v32-before-after.png`, `park-v32-before-after.png`: the other v3.2 side areas.

## Earlier sheets
- Before/after: area solid sets, cafe styles, codes pad, gate clipping, lying paws, spin wheel, town square, v3 gates widened.
- Checkpoints: crate decor (1 and 2), Golden Fish Market, index boards, night and codes, sky preview.
- Cats: `cat_mouths.png`, `cat_poses_1.png`, `cat_poses_2.png`, `stray_cat_drafts.png`, `themed_cats.png`, `worker_drafts.png`.

## Folders
- `area-drafts/`, `area-kits/`: first area drafts and the v3.1 kits.
- `themed-cats/`: F78 themed cat drafts by area.
- `plain-commons/`: the plain Common coats.
- `toolkit-qa/`: toolkit QA sheets.
- `tools/`: scratch tools for set work (`rbx_zfight` checks live in the repo; `cross_float.py` joins several Part models into touching groups to find loose pieces, `qa_rot.py` runs the toolkit on one builder at every turn angle; renders with cats, clip, walk, door, door set swing and bed fit checks, sheet composer, `strip.py` to hide sub-models for day renders; `f78_roles.py` renders a cat in every job and clip-tests its props against each outfit, `f78_close.py` close views, `f78_sheet.py` the F78 sheets).
- `wip/`: draft render scripts.
