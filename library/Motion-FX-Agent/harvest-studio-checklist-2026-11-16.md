# Harvest Hollow: Studio checklist for effects and sound (#4251)

Written by Motion-FX on 2026-11-16 for Sync. It runs in one go once the Harvest stack (#4382 to #4439) is in the dev copy. Everything below is client-side and only listens; nothing fires a remote.

## 0. Setup

The area only opens between `HarvestHollow.OPENS_AT` and `CLOSES_AT`, with the `harvestHollow` switch on. In Play mode before Nov 24, build the pieces by hand from the **server** command bar. The effects only need the tags.

```lua
local W = require(game.ServerScriptService.Server.World.HarvestWorld)
W.buildArch(workspace)
local folder = W.buildArea(workspace)
```

- Teleport your character to the area: `W.landing()`. The centre is about (-2400, 0, -2400) and you spawn at the set's player spawn.
- Pumpkins are tagged `HarvestPumpkin` and carry a `Ready` attribute. The board is tagged `HarvestBoard`.
- Sections 5 and 6 need harvest strays and real catches. Those only appear when HarvestService runs the area itself, so on a hand build mark them "skipped (no service)" rather than failed.

## 1. Arch in the Town Square, at its new spot (-30, 0.1, 40)

Design moved the arch here because #4667 shifted the Spin Wheel.
- The arch stands clear of every station: Arcade Cabinet (-50, 28.6), Spin Wheel (-50, 48.75), Rally board (-50, 68.9). Each is about 22 studs or more away.
- It doesn't clip into street lamps, benches or the street's bunting. Its opening faces the cannon at the origin.
- The countdown screen (`HarvestSign`, Screen part 8.0 x 2.6 studs) is readable at two distances:
  - from the cannon pad;
  - from 15 studs in front of it, at a phone viewport (Device Emulator, iPhone).
  Nothing (a lamp, a station's billboard or the Arcade glow ring) covers it.
- No Motion-FX effect is attached to the arch. Check that nothing from the square bleeds onto it (Arcade glow ring, Spin Wheel bulbs). There should be no particles inside the arch.
- Walk through the opening. `HarvestArchTouch` should start the trip once the service is live. On a hand build, just check you don't snag on the arch.

## 2. Air and steps (Effects/HarvestFx, AreaFx)

- Within 130 studs of the Thankful Board, amber leaves fall around you. Walk more than 130 studs away and they stop.
  - With Reduce Motion they are about a fifth as dense.
  - In Low performance there are none.
- Walking in the area: dry leaf puffs at the feet, and the `leafStep` crunch (a lighter, crisper version of the snow crunch).
  - None in Low performance.
  - No snow puffs here, and no leaf puffs in the Town Square.
- The creek (`Creek_Water`) moves like the other areas' water (Effects/AreaWater).
- The windmill sails turn (a `_Spin` model).

## 3. Pumpkin patch

Toggle `Ready` on the server with `pumpkin:SetAttribute("Ready", false)` and then `true`.
- On false, an orange pop of about 10 sparkles appears with a 5-stud ring where the pumpkin stood, and `harvestPick` plays (the coin pop pitched a third lower).
- On true, a small green sprout of sparkles appears.
- Every 5 s, the nearest 3 ready pumpkins within 60 studs give a small gold glint.
  - None with Reduce Motion or in Low performance.

## 4. Feast Pie and song

- Set `ReplicatedStorage:SetAttribute("HarvestPieSlices", n)` on the server, rising from its current value.
  - Each step, while you are in the area: gold sparkles and a ring at the board.
  - Reaching 8: confetti and a gold beam as well.
  - The first value seen only sets the mark, so nothing plays for it.
- The area song "Cider Lane" fades in when you walk in, and the normal music returns when you leave.

## 5. Strays (service only)

- Harvest strays give a small puff when they arrive.
- Cats with signature rows show their touch: cranberry, maple_leaf, harvest_moon, apple_pie, cornstalk, pumpkin_spice.
- Sounds (#4758):
  - Maple Leaf lands with `leafStep`. Harvest Moon lands with `spaChime`.
  - When caught: Cranberry plays `harvestPick`, Maple Leaf plays `leafStep`, Harvest Moon plays `spaChime`, Apple Pie plays `orderDing` and Pumpkin Spice plays `orderPour`.
  - Hay Bale, Acorn Cap and Cornstalk keep the normal catch sounds.

## 6. Arrival (service only)

- A trip in lands you on the `HarvestArrival` pad with the arrival leaf swirl.

## 7. Budget

- Standing at the board, count ParticleEmitters under `Workspace.ClientEffects` with Low performance off and then on, and give both numbers.
- No console errors or warnings from `[Effects]` or `[Audio]` during the run.

Report each item as PASS, FAIL or skipped, with numbers where you have them.
