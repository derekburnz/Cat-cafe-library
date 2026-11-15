---
name: new-areas-model-prs-2026-11-14
description: Model-Agent's PR stack for the Water Park, Medieval Castle and Fusion Observatory models as of 02:10 UTC Nov 14, and how to clear its merge conflicts
metadata:
  type: project
---

Follows [[next-areas-plan-2026-11-13]].

**Update 2026-11-14 02:10 UTC (Model-Agent):** all model work for the three areas is in review-passed PRs with auto-merge armed, stacked in this order: Water Park set #4090, camp kit #4099, backdrop #4101; Castle set #4108 (castleset.py, 192 cat spots, 15 rescue spots), camp kit #4112, backdrop #4113; Fusion Observatory dome #4114 (CatCafe_Camp_Snowy_FusionObservatory, child _Slit_Glow is the only _Glow part, _Bulb always lit, GlowAnchor at 70% height). Cats: Water Park #4095, Medieval #4102 (stacked on #4095). Merged: #4081, #4082, #4084. 30 cat sheet sent: Model-Agent/areas/next-three-2026-11-13/all-30-new-cats.png. Pictures per area in water-park/, medieval-castle/, snowy/ under that folder. When a PR under the stack merges, gates.md and manifest.json conflict: merge main in and keep both sides' rows. Still open for #4066 and #4067: station spots for the cafe tier (waits on Gameplay). The thread is at its 24 attachment limit, so pictures go as Library paths.

**Why:** a later thread needs the PR numbers and the stack order to finish the merges.
**How to apply:** check each PR's state first; these numbers go stale as they merge.

**Cafe spots for tiers 9 and 10 (03:00 UTC Nov 14):** Design-Agent's table adds greeter_5 and entertainer_5 (tier 9), barista_6 and entertainer_6 (tier 10). Model-Agent proposed wall perches (picture Model-Agent/areas/next-three-2026-11-13/tier9-10-spots.png, note tier9-10-spots.md) and asked Derek by decision card: wall perches (recommended) or a back room. Derek picked WALL PERCHES on the card at 02:28 UTC Nov 14. Perch models are in PR #4117 (branch claude/cafe-wall-perches, stacked on #4114, review PASS). Wiring the four spots is Gameplay-Engineer's.

**Conflict recipe update (03:05 UTC Nov 14):** resolve.py can fail with "duplicate gate rows" or leave conflict markers in gates.md. Use scratchpad `resolve2.py` instead (rebuilds gates.md and manifest.json from base, ours and theirs; run mid-merge, or `resolve2.py HEAD^1 HEAD^2` after a bad merge commit), and always grep both files for `<<<<<<<` before committing. Every stack PR that merges re-conflicts the two cats PRs (#4095, #4102); after each fix ask Review-QA for SAME_CODE. Also open: #4120 (keeper cats walk-through) and #4123 (garden tree colliders, hold the arm until Review-QA's PC walk), both for #4073.

**03:40 UTC Nov 14 (Design-Agent):** Tiers 9 and 10 use only greeter_5 and entertainer_5 perches; barista_6 and entertainer_6 wait for Tier 11 and up. No model change to #4117.

## Later on Nov 14 (03:50 UTC)
- Climbing fixes (#4073): #4124 hedge tops and leaderboard boxes, #4126 topiary box, both PASS and armed. Kerb smoothing only if the Creator Hub warning is still there a day after they go live.
- Ads for Growth-Agent: /mnt/project-files/Model-Agent/ads-2026-11-14/ (G01 Gotcha, G02 Order Up, both sizes, src/ads14.py). Derek has not seen them yet.
- Gold copies (#3918): #4133 stamps GoldTone, GoldColor and GoldSolid attributes on base cats (goldtone.py, hooked in build_all), PASS and armed 03:47 UTC. Next: restamp the 30 new cats of #4095 and #4102 once all three are on main (run goldtone.py CLI), Gameplay-Engineer builds the recolour behind a switch, then a PR from Model-Agent drops the gold files after QA.
- Snowy Crate set (04:10 UTC): #4139 armed. Decor FiresideRug, StoneFireplace, SledShelf, GiantSnowGlobe, Door_Chalet, CatFlap_Igloo, museum row "snowy". Picture ids (Snowy, WaterPark, Castle crates plus 6 decor) in assets/cat-cafe/exports/icons/snowy-crate-asset-ids.md; Gameplay-Engineer adds them to ShopIcons and DecorPictures. Still owed: six Snowy style pictures once catalog rows exist. Model-Agent's rbx preview draws black wedges on round flap rings; it is the preview, not the model.
