---
name: area-scenery-2026-11-14
description: Moving scenery for Snowy, Water Park and Castle (Derek 13:45 UTC Nov 14: all three ship Sunday): what code exists, part names, what waits on Model-Agent
metadata:
  type: project
  modified: 2026-11-14T14:10:00.000Z
---

Derek 2026-11-14 13:45 UTC: all three new areas release together Sunday 2026-11-15 20:00 UTC with their own event poster. Gameplay-Engineer wants to hear by 20:00 UTC Nov 14 which area's effects will not make it. Model-Agent took the Tier 8 to 10 cost retune (one PR on Castle #4201), not Motion-FX. See [[motion-fx-new-areas-2026-11-14]].

Model part names are `<Set>_<nnn>_<Piece>[_<Suffix>]`: match the piece and suffix, never the number. All three sets are on main.

Already moving by name with no new code: `_Torch_Glow` and `_Campfire_Glow` (Effects/Campfire), `_Bulb`, `_Bulbs`, `_Pane`, `_Tube` night glow (WorldController), `_Chimney` smoke and `Steam` attachments (Effects/Ambient), child Models named `_Swing`, `_Spin`, `_Bob` (Effects/Motion, attributes Angle, Seconds, Rise), `CarouselTurn`, `TeacupsTurn`, `FerrisTurn` (Effects/Rides), `AreaGate` tag dissolve, trap poses in Layout.

PR #4206 (claude/area-scenery, off main, code PASS, Studio look pending with tier9 on): `Effects/AreaWater` (`_Water` pieces LazyRiver, SplashPad, SlideTower, WavePool, KidsPool, Moat, Well) and `Effects/BulbChase` (night chase on Booth_Bulbs, WallBoards_Bulbs, WallHedge_Bulbs, TicketFront_Bulbs).

Asked of Model-Agent 13:57 UTC: split cloth as `_Swing` child Models on Castle BannerPole, Snowy SummitFlag, Water Park PennantTower and BalloonBunch (then Motion moves them with no code); name a lodge or timber house chimney piece `_Chimney` (or a `Smoke` attachment, which would need a line in Ambient).

Cloud test stubs: Vector3 has no Cross, Min or Max; write the maths by hand. Particles inside or behind Glass parts may not draw, so put emitters on an unseen sheet above the water.

CI luau-lsp trap (failed #4202 and #4205 on 2026-11-14): `for _, v in list or {} do` is refused ("Cannot call a value of type {string} in union"); wrap the loop in `if list ~= nil then`. Run CI's luau-lsp before pushing as [[ci-and-actions-traps]] says (selene cannot run here: it needs the Roblox API dump from the network).

Admin banner overlap settled 14:20 UTC Nov 14: Design-Agent's #4210 AdminEventBar is the one admin banner and HUD timer (it has the Spin button) and plays the cues; when `UI.admin` exists my hook in UI.cafeEvent.tick skips EventBanner.show and the chip merge and keeps the chat line (Design-Agent makes that edit on its branch). #4202 alone is the fallback. Cat Storm's bar words are Design-Agent's part 2 PR. There is no world wheel model: the spin is in Design-Agent's window.
