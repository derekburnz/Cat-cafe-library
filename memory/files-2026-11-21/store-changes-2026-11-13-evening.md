---
name: store-changes-2026-11-13-evening
description: Nov 13 evening store/experiment changes - intro ABC test running, pass descriptions, potion and Steady Paw products off sale
metadata:
  type: project
  modified: 2026-11-13T22:26:11.161Z
---

- Experiment intro_abc_nov13 Running since ~22:25 UTC Nov 13, decision date Nov 27. Config key introMode (default "full"); arms full 34%, short 33%, none 33%; new players only; goals Playtime and ARPU. Game reads it in server/Services/IntroModeService.luau. First read Nov 15.
- 2x/3x/4x Money pass descriptions now "multiplies ALL your other bonuses, forever" (3x/4x add "Takes the place of 2x/3x Money"). Derek said yes 2026-11-13.
- Developer products Potion Pack XS/S/M/L and Steady Paw Pack set off sale in Creator Hub (Derek asked); code removal was #4010. Trait Tokens, Thank You Badge, Cafe Pass, Starter Bundle still on sale.
- Starter Bundle rework (#4020): info button, +10 Big Money and +5 Lucky Potions for players who own 2x, price stays R$99. Not built yet.

- Funnel rarity_v1 (#3876) already has found_secret as step 6; live with the 22:00 Nov 13 update (gated on secretCats). Derek asked 22:33 UTC to include it; report it in every stats update from Nov 14.

**Why:** later threads should not re-ask Derek or re-enable these.
**How to apply:** check the products API before any store change; see [[friday-update-2026-11-13]].
