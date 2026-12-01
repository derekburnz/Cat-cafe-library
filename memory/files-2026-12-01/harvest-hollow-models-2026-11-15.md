---
name: harvest-hollow-models-2026-11-15
description: Harvest Hollow (#4251) model half built by Model-Agent on Nov 15: PR numbers, model names, points and Screen sizes
metadata:
  type: project
  modified: 2026-11-15T02:10:53.681Z
---

Harvest Hollow limited area (#4251, Wed Nov 25 to Sun Dec 6). Model half MERGED to main 2026-11-15 07:21 UTC (all four parts landed together through #4381):

- #4373 cats: keys HayBale, AcornCap (display "Acorn Cap", because Woods already has Acorn), ApplePie, Cornstalk, PumpkinSpice, Cranberry, MapleLeaf, HarvestMoon.
- #4375 hats (Outfit_Hat, all Hat slot): AcornHat, PumpkinHat, FeatherCap, SunflowerHat, WheatWreath.
- #4378 decor (stacked on #4375): CatCafe_Decor_HayBaleSofa, PawPumpkin, AppleBushel, CornSheaf, PieCounter, HarvestWreath, FeastPie. Renamed from the spec because Season 1 already has HayBaleSeat, PumpkinLantern and AppleCrateShelf.
- #4381 area (stacked on #4378): CatCafe_Harvest_Set (150 x 120 studs; points player_spawn, spawn x14, nook, pumpkin x12, stall, board; Fence_Barrier, Windmill_Sails_Spin), CatCafe_Harvest_Arch (Screen 8.0 x 2.6), CatCafe_Harvest_Stall, CatCafe_Harvest_Board (Screen 10.0 x 5.6), CatCafe_Harvest_Pumpkin (pickup). Source `assets/cat-cafe/blender/harvestset.py`.

Placing in Layout and WorldBuilder, the event logic and the Stall UI are Gameplay-Engineer's and Design-Agent's. Pictures: /mnt/project-files/Model-Agent/harvest-week-2026-11-25/build/.

**How to apply:** when several model PRs touch gates.md and manifest.json, combine them into one PR or merge main with Model-Agent scratch tool merge_gen.py (takes main's files and re-adds the branch's new rows); never `git add -A` mid-merge without checking other files for conflict markers. The Harvest Stall shows models, so it needs no card pictures.
