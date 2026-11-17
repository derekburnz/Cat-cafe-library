---
name: cat-cafe-themed-props
description: Asset side of the 30 themed cats (12 Alleyway/Park plus 18 Neighbourhood, Woods, Sewer): props.py, slots, Follows/PropSlot attributes, review sheets and the held PR
metadata:
  type: project
  modified: 2026-11-01T22:30:00.000Z
---

Built 2026-10-27 by Model-Agent; merged as PR #288 (2026-10-27 ~19:20 UTC, after bodies PR #259).

- `assets/cat-cafe/blender/props.py` holds `PROPS` (cat name to slot and builder) for all 30 themed cats; `cats.build_cat` adds `CatCafe_Cat_<Name>[_Gold][_Sit]_Prop` and, for clear parts, `_Prop_Glass` (Glass 0.45) on both bodies and the gold twins.
- Head and Face props pivot at the neck and nest inside the Head Model in rbx; Back props sit in the root Model. Every prop Part has attribute `Follows` = Head or Body; the root Model has `PropSlot`. `CatPose.dress` drops the role piece in that slot (Catalog.outfitPieceSlots: BaristaCap, Boater, PartyHat Head; Cape Back); Face props keep the whole outfit.
- The 18 new cats got coats in palette rows 10 and 11 (idx 80 to 95: fur_slate ... brass) and roster flags: Munchkin short_legs (cats.SHORT_LEGS 0.12, `pose_lift` compensates), Fold fold_ears and coloured toes, Chonk scale 1.25, Comet sprinkles, Wisp pastel mane, OldOak leafy spots.
- Toolkit QA rule applied to props: details sink 0.005 to 0.01 and stand at least 0.01 proud; no coplanar faces between swatches.
- Review sheets (walking front, from behind, sitting at work in favourite role): /mnt/project-files/Model-Agent/themed-cats/themed_cats_{neighbourhood,woods,sewer,alley_park}.png.
- Derek approved the four sheets 2026-10-27 18:39 UTC ("these models are amazing! keep it up") with a standing rule: every cat must still be able to do every job without the outfit or prop getting in the way. So each prop keeps at least one piece of every role outfit visible and must not clip the pieces it keeps on body B in any of the four roles (scratch check job_clash.py: prop vs kept piece triangle overlaps). Toolkit QA PR #258 merged 18:25 after Derek's yes; Derek also said keep using the toolkit for everything.

- F78 area cats (PR #393, data-model 3d): build after the area kits, each with a _Gold twin. VFX contract (PR #397): Jazz (`neon`) fedora parts end `_Prop`, the glowing sax is the second prop with parts ending `_Prop2` and its biggest part is the sax body (notes rise off its top); Balloon keeps three separate balloon parts ending `_Prop` (the three biggest `_Prop` parts get glints, strings and knot stay small); Gnome needs nothing special.
- F78 built 2026-10-28 (PR #557, 40 models; palette row 14 idx 112 to 119). Second prop contract: object `_Prop2` (`props.PROPS2`), root attribute `PropSlot2`, Follows on its parts; Neon sax, Gardener can, Plumber wrench = Back, Gnome beard = Face (nested in Head). F71 dress: drop role pieces in both slots; an Entertainer with Head and Back props hides `_Prop`, wears PartyHat, drops Cape (Gameplay-Engineer told 13:45). B back props keep 0.07 off the chest (`props.B_CLEAR`); straps via `_sling`. Sheets f78-themed-cats-1/-2.png; tools/f78_roles.py does the job clip test.

- Set 4 (answered in the Google Doc, read 2026-11-01): Q2 ALL 17 second props approved (the Set 4 Q2 list: Skater cap ... Dragon horns; Unicorn keeps its horn); Alleyway and Park cats get second props later the same way. Q3 keep the 18 cats; Taco/Pizza, Shark/Duck and Owl swaps saved for later. Build them as `_Prop2` per the contract above.

**Why:** a later asset or engineer thread needs the slot and attribute contract without re-reading props.py.
**How to apply:** new themed cat = ROSTER coat row plus one `PROPS` entry in one slot; keep the Follows/PropSlot names, the engineer's CatPose reads them. Related: [[cat-cafe-cat-looks]], [[cat-cafe-themed-cats]], [[cat-cafe-cat-bodies]], [[cat-cafe-cat-outfits]].
