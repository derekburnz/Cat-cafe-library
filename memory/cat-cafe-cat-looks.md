---
name: cat-cafe-cat-looks
description: Derek's 2026-10-27 asks on how cats look: gold (not shiny) metal variants, a unique coat per cat kept as data, and themed cats with one signature prop
metadata:
  type: project
  modified: 2026-10-27T13:33:15.509Z
---

Derek, 2026-10-27 13:12 to 13:22 UTC (via the coordinator):

1. **Gold, not shiny.** "change shiny to gold and make it gold modeled", "change shiny to be called gold also". Models are `CatCafe_Cat_<Name>_Gold` (engineer's #181 renames the code: variant "gold", Config Gold*, save v4 migration). Coat = three metal golds (palette swatches gold_light/mid/dark, idx 61 to 63, `palette.METAL_SWATCHES`): Material Metal on Part models, metal mask `CatCafe_Palette_Metal.png` in the Blender material. Sheet `docs/concepts/cat-cafe/sheet_gold.png`. The VFX sprite keeps its file name `CatCafe_VFX_ShinySparkle`.
2. **A different colour scheme per cat, as data.** "we will probably change the actual cat models". Palette grew to 256 x 512 (8 x 16; rows 8 and 9 hold coat, eye and nose colours). `cats.ROSTER` holds fur, second, third, ruff, muzzle, eyes, eyes2, nose, pattern; `manifest.json` repeats it per cat under `coat` and `pattern`, so a replacement mesh can be recoloured from data. No two cats share a main coat colour. Growing the palette moves every UV: re-export everything.
3. **Sinking report.** "a lot of the models were sinking into eachother or the ground". Art check: all 133 assets kept identical sizes, bounds, pivots, joints and attachments through the rebuild; cats stand on z = 0 with the pivot at the base centre. So sinking is placement code (engineer audits).
4. **Themed cats.** "like a little hat or glasses and call it nerd cat". Designer agreed 12 themes (Rare and up), ids unchanged: Calico Pirate (EyePatch, Face), Tortie Rocker (Guitar, Back), Sphynx DJ (Headphones, Head), MaineCoon Bandit (BanditMask, Face), Void Ninja (NinjaBand, Head), Midnight Wizard (WizardHat, Head), Siamese Nerd (NerdGlasses, Face), Bengal Explorer (SafariHat, Head), Ragdoll Sleepy (Nightcap, Head), Persian Fancy (TopHat + monocle, Head), Blossom Fairy (FairyWings, Back), Aurora Astro (AstroHelmet, Head). Prop = own accessory `CatCafe_Accessory_<Prop>`, cat model gets a `Prop` Attachment and `PropSlot` attribute (Head drops the role hat, Back drops the Entertainer cape, Face never clashes). Derek sees a contact sheet before it is wired.

**Why:** Derek's direct asks; models may be replaced, so looks must live in data and accessories, not baked meshes.
**How to apply:** never reintroduce "shiny" in asset names or player text. New cats get their own coat row in ROSTER and, if themed, one prop in one slot. Related: [[cat-cafe-cat-outfits]], [[cat-cafe-asset-pipeline]], [[cat-cafe-v05-build]].

5. **New stray bodies.** Derek 13:35 UTC: "rework and draft some different cat models for strays ... simpler cuter standing sitting on all 4s or more straightened up ... I will pick". Sent sheet `/mnt/project-files/Model-Agent/stray_cat_drafts.png` at 13:52: A Chibi (blocky, all fours, big head), B Sitter (blocky, sitting), C Stand-up (blocky, two legs), D Kitten (round, all fours), E Loaf (round, legs tucked), F Buddy (round, upright plush). Builders: `/mnt/project-files/Model-Agent/wip/drafts.py` (scratch, not in repo). Waiting on his pick; then port into cats.py keeping Body/Head/Tail, pivots, Outfit attachments, Scale, and refit the outfit slots.

Status 14:20 UTC: gold + coats merged (#189). Overlap fixes plus For Rent cat/broom and RescueTree stuck_pose = #200 in PR #199. Themed sheet (current body, concept check) at /mnt/project-files/Model-Agent/themed_cats.png for Gavin's Q12. Agreed with the engineer (#201): props are baked into each cat model (Head/Face props inside the Head sub-model, Back props top level), parts named CatCafe_Cat_<Name>_Prop, PropSlot string attribute on the root Model, gold models keep the prop colours. Designer's next asks: CatCafe_Decor_AlleyMuralPrint (Wall) and CatCafe_Decor_ParkBench (Furniture) plus _Gold versions.
