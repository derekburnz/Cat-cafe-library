---
name: cat-cafe-cat-outfits
description: Derek's 2026-10-27 rule that no cat wears a collar, the two-piece role outfits that replace it, and how the game attaches them
metadata:
  type: project
  modified: 2026-10-27T11:34:24.937Z
---

Derek, 2026-10-27 11:15 and 11:20 UTC: strays wearing collars made no sense, then "no collars even needed for owned cats", and cats should have "fits based on their roles". So no CatCafe_Cat_<Name> or _Shiny model has a collar, and a working cat's role outfit is what marks it as staff.

Outfits (accessories.ROLE_OUTFITS, manifest `role_outfits`): barista Apron + BaristaCap, waiter BowTie + Vest, greeter Sash + Boater, entertainer PartyHat + Cape. All `CatCafe_Accessory_<Piece>`, worn on the upright pose only. Hats ride the Head, the rest the Body.

The game can't read manifest.json at runtime, so each cat Part model carries a `Scale` attribute (Float64) and one Attachment `Outfit_<Piece>` per piece, in the Body PrimaryPart or the Head model's biggest part, at the upright slot times scale. The engineer clones the accessory, scales it by Scale, pivots it to the attachment and sets Follows = Body or Head for the client idles (Pose.luau reads Follows).

Same PR: the net's bag was an upside-down cone (wide end at the bottom). It now hangs from the hoop. Derek reported it at 11:24 UTC.

**Why:** Derek's direct asks; collars read as "owned" and made no sense on strays.
**How to apply:** never add a collar back. A new role gets a two-piece outfit, an ATTACH_UPRIGHT slot per piece and a ROLE_OUTFITS entry. Rebuild cats so the attachments follow. Pipeline: [[cat-cafe-asset-pipeline]]. Merged in PR #163 (89dcbad, 2026-10-27 12:43 UTC); the engineer dresses working cats in #159.
