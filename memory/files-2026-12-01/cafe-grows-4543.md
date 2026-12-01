---
name: cafe-grows-4543
description: "Cafe grows with rank ups (#4543): server PR #5063 behind cafeGrows (off), client line #5062, what waits before switch-on"
metadata:
  type: project
  modified: 2026-11-17T09:26:54.221Z
---

#4543 (Derek 2026-11-15, cafe grows with rank ups). As of 2026-11-17 09:30 UTC:
- Server half: PR #5063 merged 10:30 UTC Nov 17, live in place v857 (10:39 UTC), switch off. Switch `cafeGrows`, off by default; LiveFlags count 43 with it.
- Ladder Config.World.CafeRoomByTier: 44x34 T1-2, 48x37 T3-4, 52x40 T5-6, 56x43 T7-8, 60x46 T9-10.
- shared/CafeRoom.luau holds Model-Agent's wall rules (side band 2.5, back band 7, front window |x|>=10.5 within 4 of front, street side z<-17 never moves).
- WorldBuilder.setRoom swaps Shell/Interior/YardFence for `_WxD` art at plot pivot shifted (D-34)/2 back; plot attributes RoomWidth/RoomDepth.
- Client "Your cafe grew!" line: Motion-FX PR #5062, reads RoomWidth/RoomDepth. Trap told to them: join claims at 44x34 then grows on first refresh, so only show with a tier rise.
- Before switch-on: Model wall_fit at all four sizes, Review-QA, Sync Studio look (rank across a step by day and night, release and re-claim). ThemeInside and F80 door sets are still placed for 44x34 (asked Model).
- Model wall_fit PASS at all five rooms (09:28 UTC). Sized theme art #5064 (ThemeGarden, ThemeGrand, ThemeGrandChandelier _WxD) wired via WorldBuilder.roomAsset in commit 039643f94; ThemeInside pieces carry Asset = base name for Effects/Themes. Players in the new wall/yard strip are moved to the back door landing.
- Switch-on slot: Wed Nov 18 12:05 UTC (Design OK), once Sync's bigger-rooms look passes (queued on the PC 09:48 UTC Nov 17). Sync passed the Tier 3 grow, the "Your cafe grew!" line and the chandelier at 09:48 UTC.
- Sync PC data look 10:04 UTC Nov 17 PASS at 52x40, 56x43, 60x46 (interior centred, fence, nap beds, cats on spots, customers), yard player moved, switch-off rejoin clean. Themes Garden and Grand PASS 10:23 UTC at 48x37 and 60x46. Till button anchor follows the counter PASS 10:34 UTC (button is unbound on main by design, F97 pays piles at once). All checks done; ready for Wed 12:05 UTC.
- #4543 closes when the switch goes on.

**Why:** a later thread picking this up needs the state without re-reading the PR.
**How to apply:** do not turn cafeGrows on before those three checks; switch-ons stay a UTC day apart from other funnel switches (see [[area-only-and-funnel-switches-2026-11-17]]).

**Back door grow bug #5317 (Derek priority, 17:37 UTC Nov 18):** WorldBuilder.setRoom PivotTo's the same BackDoorArt back, but DoorController had cached Leaf.shut, so checkDrift pulled the leaf back into the room. Fix PR #5318 (client): leaves keep a frame part (a direct BasePart child of the carrier) plus frameAt, and followFrame shifts shut when the frame moves. Asked Sync for a Studio walk at Tier 3, 5, 7 and 9; GE was told.
