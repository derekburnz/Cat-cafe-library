---
name: cat-cafe-f99-rainbow-hooks
description: Names UI-Engineer builds the F99 rainbow coat UI against before the server half exists (relayed 2026-11-02 09:54 UTC)
metadata:
  type: project
  modified: 2026-11-02T09:55:07.737Z
---

UI-Engineer started F99 rainbow coat UI at 09:54 UTC 2026-11-02 against these names, unless Gameplay-Engineer corrects them:

- CatInstance.variant "rainbow" and the cat model's Variant attribute "rainbow".
- state.rainbowCollection { [catId]: firstFoundTime }, beside goldCollection.
- state.rainbowLuck: a fraction, already capped, for the food card's "Rainbow 0.5%" line.
- Config.RainbowChanceBait, Config.RainbowChanceNet, Config.RainbowMultiplier.
- Rainbow Index track: IndexRewards track "rainbow", milestones rainbow1 to rainbow25, claimed with claimIndexReward("rainbow", milestoneId); prize field rainbowLuck.

Review-Agent 10:22 (UI #780 passed) adds: a Variant = "rainbow" attribute on a rainbow stray's ProximityPrompt and on a placed cat's model (the hover card watches Variant); rainbowCollection and rainbowLuck on PlayerState AND PartialState; Config.RainbowLuckMax too (UI shows "Rainbow 0.5%" only once RainbowChanceBait exists); rainbow = true in the CatFound extra (else UI reads the instance caught in the last 30 s).

**Why:** F99 server half is later in the Gameplay-Engineer queue ([[cat-cafe-gameplay-engineer-queue]]); using these names avoids UI rework.
**How to apply:** build F99 with these names, or send UI-Engineer the corrections when the F99 PR lands. Related: [[cat-cafe-engineer-contracts]].
