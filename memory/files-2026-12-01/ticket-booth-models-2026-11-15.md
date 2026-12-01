---
name: ticket-booth-models-2026-11-15
description: Ticket Booth (#4061) prize models and card pictures made by Model-Agent on Nov 15: PR numbers, model names, picture ids, what Gameplay and Design still wire
metadata:
  type: project
  modified: 2026-11-15T09:34:22.239Z
---

Ticket Booth (#4061) prize models, Model-Agent 2026-11-15 (all passed by Review-QA and armed 09:11 to 09:18 UTC):

- #4404 models: `CatCafe_Cat_BoothPlush` (+ `_Sit`, `_Work`; cats.py key BoothPlush, Legendary shop cat, no gold twin, child Model `_Tag_Glow`), `CatCafe_Item_WaterSquirter` (Attachments Grip, Muzzle), `CatCafe_Item_PoolNoodle` (Attachment Grip). Toys are one object each, held like a net, pointing -Z.
- #4407 pictures: Booth Plush Cat rbxassetid://126308376800797, Water Squirter rbxassetid://127849436597884, Pool Noodle rbxassetid://137047405302523 (icons.py; the noodle picture is an S wave built by `items.build_pool_noodle_icon`).
- #4409 pictures `CatCafe_Icon_Shelf_<Name>` for the ten weekly shelf items that were already on main (waterparkshelf.py: FlamingoFloat, SplashFountain, TicketArch, WavePoolTiles, LifeguardChair, SnackHut, SnorkelMask, SwimCap, SunVisor, StarfishShades), plus a Ticket Arch stripe fix. Ids: see the upload run after 09:18 UTC, sent to Design-Agent.

Dragon Keep (#4062) pictures, same day: #4412 `CatCafe_Icon_Dragon_<Stage>` portraits (five stages, icons.py, `pad == "height"` framing), #4415 `CatCafe_Icon_DragonFamily_<Flame|Claw|Wing|Hoard|Heart|Crown>` (dragon_icons.py; Flame is one teardrop), #4417 clean station icons `Icon_Clean_TicketBooth|Observatory|DragonKeep` in assets/cat-cafe/ui/icons-clean-2026-11-15/ (SVG source in icons-clean-2026-11-03/source/icons.js) to replace the station emoji. Pictures at /mnt/project-files/Model-Agent/dragon-keep-2026-11-15/ and late-station-icons-2026-11-15/. #4419 adds `CatCafe_Camp_Castle_HoardChest` (`_Lid` hinge pivot, `_Gold`, `_Gold_Glow`) and Attachment `ChestSpot` on the keep, for the Dragon's Hoard card. Uploads run one at a time through upload-image.yml; ids go to Design-Agent.

Ids (rbxassetid://). Shelf: FlamingoFloat 104577381956407, SplashFountain 73775856027824, TicketArch 123078102631830, WavePoolTiles 94896793871597, LifeguardChair 85047858255430, SnackHut 128018175497731, SnorkelMask 89416076906488, SwimCap 118865614034085, SunVisor 140281430991767, StarfishShades 83848413674386. Dragon stages: Hatchling 99135344316065, Whelp 102034058992887, Drake 134663605479359, Elder 72176959650077, Crowned 71739636873722. Families: Flame 77240575634492, Claw 90005938117764, Wing 94092411571418, Hoard 131216459580695, Heart 100631268032899, Crown 91850271285128. Clean station icons: TicketBooth 96195139920509, Observatory 72696437397422, DragonKeep 122710978883444, Ticket (one ticket, #4424, for the booth balance) 129842731005234.

Still to wire (Gameplay-Engineer and Design-Agent): Catalog row for BoothPlush, the 8,000 ticket prize row, the weekly shelf pool, the toys' behaviour, ShopIcons keys. Files and check sheets: /mnt/project-files/Model-Agent/ticket-booth-2026-11-15/.

**How to apply:** when a model PR rebuilds the manifest, run Model-Agent/tools/manifest_order.py and gates_order.py (they compare with HEAD; swap in origin/main for a branch's first commit) and append new rows at the end, so the diff is add-only. Review-QA checks this. Icon pictures: joint spheres and coplanar overlapping faces show as black marks in icons.py renders; see [[harvest-hollow-models-2026-11-15]] for the merge tool.
