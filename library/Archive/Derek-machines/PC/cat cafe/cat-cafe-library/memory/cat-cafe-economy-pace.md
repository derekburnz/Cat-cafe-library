---
name: cat-cafe-economy-pace
description: Economy pass 2026-10-28 (Derek 01:38, 01:50, 12:14, 12:15): pricier unlocks, same stray odds, per-area income, bowl levels, harder catching and rescues, the pace model and its targets
metadata:
  type: project
  modified: 2026-10-28T06:23:00.000Z
---

Derek 2026-10-28 01:38: income too high, "you can max out almost instantly every unlock". At 01:50: every area gets the same stray odds, rare cats come "mainly from food and time", and farther areas earn more.

Decided (design PRs #437 v0.13.6 and #443 v0.13.7; Gameplay-Engineer builds the Catalog side):
- Tiers 2 to 5 cost 8k / 80k / 700k / 5M (were 1.5k / 8k / 30k / 120k).
- Upgrades:
  - tables 150, 600, 3k, 10k, 50k, 150k
  - espresso 0, 2k, 15k, 100k, 800k
  - net 2.5k, 25k, 200k
  - bowl 600
- Coin decor: plants 4k, rug 8k, neon sign 60k, fish tank 500k.
- Unchanged: income per cat, first catch rewards and sell values.
- Every area rolls 72 / 22 / 5 / 0.9 / 0.1.
- Area incomeMultiplier: Alleyway 1, Park 1.5, Neighbourhood 2.25, Woods 3.5, Sewer 5. Spare cats use their old area (incomeArea).
- "Food and time" means bait food plus the bowl's wait (Derek accepted the reading 2026-10-28 12:02). Nothing keys off the time of day.

Pace model, for re-tuning later: a Python sim, a solo player catching 4 a day, 200 seeds. It was in the Design-Agent scratchpad (econ.py, econ2.py), which is gone after the session; rebuild it from data-model section 11 if needed. With bait, the result was T2 about 15 min, T3 38, T4 1 h 13, T5 2 h 24. QA's Tier 2 target is 10 to 20 min.

Re-timed 2026-10-28 06:20 with F60 and F61 on main (QA PR #494): games/cat-cafe/tests/specs/Pace.spec.luau now holds a lasting Luau pace model on the real shared code. With 200 seeded runs, the Tier 2 median is 15.4 min at 4 catches a day and 14.8 at 5; a player who buys only the tables and the bowl gets 12.8 and 11.6. The 5 cats are ready at 9 to 10 min, so they set a floor near 10 min. The spec fails CI if the median leaves 10 to 20 or the cats stop coming before the coins. To re-tune, raise RUNS and add a print.

**Why:** at the old prices every tier waited only on cats and each shop was bought the moment it opened. Raising costs beat cutting income, because rich tips, tip piles, the Tip Jar, Index prizes and potions all scale from the income rate.

**How to apply:**
- If F60 and F61 (night at 100%, tip piles) make the pace too quick, raise tier costs, not lower rewards (the v0.8 rule).
- Catnip needs a new effect, since areas no longer differ.

Bowl levels and harder minigames (Derek 2026-10-28 12:14 and 12:15, design PR #544, data-model v0.13.15, F82 and F83):
- Bait bowl levels 1 to 5 (Bait, Comfy, Fancy, Deluxe, Royal), 600 / 6k / 60k / 500k / 3M, level n needs Tier n. Wait 600 to 480 by level, Big Bowl is x0.8 on any level. BowlLuck 0 to 0.16 moves that share of each rarity's chance up one rarity (Bait.oddsFor, roll and cards share it). Pace held: T2 16, T3 38, T4 1 h 17, T5 2 h 21 (econ3.py, scratchpad, gone after the session).
- Catch windows times rarity catchWindow 0.9 / 0.8 / 0.7 / 0.6 / 0.5. Rescue bar speed 1.0 to 1.8, zone 0.26 to 0.10. Modelled Basic Net catch at 50 ms spread: 95 / 85 / 67 / 44 / 21%. QA re-times Tier 2 with misses.

Related: [[cat-cafe-v08-night]], [[cat-cafe-town-layout-v3]] (F81, side areas 4x bigger, #440).

## Keep up (F86, v0.13.16, #565), Derek 2026-10-28 13:55
Derek: older-area Legendaries and Mythicals should hold decent value. Rule: a Legendary or Mythical from an older area earns with the incomeMultiplier of the area one step behind the owner's newest (KeepUpStepsBehind 1), never less than its own; Epics and below, Collector and sell values unchanged. Tier 5: older Legendary 87.5 (was 25), older Mythical 262.5, Sewer Legendary 125. Pace: T5 2 h 14 (was 2 h 21); 89% of older rare cats still working 3 h into Tier 5 (was 61%). Model scratch econ4.py. If Tier 5 is too quick, raise the Tier 5 cost, not this.
