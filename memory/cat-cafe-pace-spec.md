---
name: cat-cafe-pace-spec
description: QA Pace.spec, the cloud pace model of a player from join to Tier 5, and its F95 money ladder results (2026-11-02)
metadata:
  type: project
  modified: 2026-11-02T17:08:00.000Z
---

games/cat-cafe/tests/specs/Pace.spec.luau (QA owns it) simulates a new player on the real shared code. As of 2026-11-02 (QA PR #664) it covers:
- Tier 2 in 10 to 20 min at 1 s ticks (40 seeds);
- runs on to Tier 5 (economy-ladder.md section 8 checks 3 and 7, section 6 floor). The long runs use 5 s ticks, settle and shop every 30 s, skip Equip best when a new cat cannot win a slot, and use 10 seeds. They add about 70 s to npm run check.

What the player does: catches in the newest area, claims every Index milestone, feeds the bowl the best shop food costing at most a minute of income, buys from the decor shop, plays in one go or an hour a day with Economy.offlineGain paid at each join, and can hold a Money pass (Economy.setPasses).

Results on main after F97 (#714) and the F95 v2 costs (#719/#723: Tier 2 10,000, Tier 3 500,000, Tier 4 40M, Tier 5 1.2B), 20-run medians measured 2026-11-02:

| player | Tier 5 |
|---|---|
| one go | 9 h 09 (7 h 49 to 10 h 51) |
| an hour a day | day 5, after 4 h 00 of play |
| 4x Money | 4 h 13 |
| 24x | 1 h 41 |

All targets hold. Tier 2 is 12.7 min (saver 12.5, shakier 15.3). The model now pays tip piles at once, prices food with Economy.foodPrice and picks each trip from a wave holding an Epic+ (Catching.waveRare). With the old costs F97 failed (Tier 5 7 h 00, saver Tier 2 10.0 min) because of waveRare. Table in test plan section 6 (QA PR #728). To re-measure: set LONG_RUNS 20 and add error("MEASURE " .. text) after each toTier5/check call in a temporary copy, run `node run-tests.mjs --filter Pace`, then restore.

F88 (#743, QA model folded in by GE): Pace now buys the Lucky Cat, fixes the food's Luck at placement and joins servers at a random point of their 4-day run (Lucky Day waves x2, food +0.5). 20-run: one go 8 h 53, daily day 5 (4 h 00), 4x 4 h 03, 24x 1 h 41; saver Tier 2 10.9 min is now nearest its 10 min floor.

F99 (#795, QA patch offered 11-02 in pending/f99-rainbow-qa.patch): Pace rolls coats with Catching.rollCoat (rainbow then gold, one rng draw) and claims the Rainbow page. 20-run before/after: one go 8 h 53 / 9 h 05, daily day 5 / day 5, 4x 4 h 03 / 4 h 11, 24x 1 h 41 both, saver Tier 2 10.9 both: noise, targets hold.

F84 cannon trips (2026-11-02 17:00, branch qa/pace-cannon-trips): Pace's 45 s back-door trip and 75 s tutorial became hometown-cannon 6a's cannon trip (walk 5, hop 0.5, flight 3, pad to a spawnPool point in Layout's set at 1.25x path, carry with the catch rush, hop home 1.6; tutorial 51 s). 200-run Tier 2: saver at 5 catches 10.3 to 9.8 min, under the floor. Design-Agent raised Tier 2 to 12,000 (rule v0.8, economy-ladder v2.1); at 12,000 all pass (saver 5 catches 10.2, one go Tier 5 10 h 01). Saver Tier 2 barely moves with cost (9.8 / 10.0 / 10.2 at 10k / 11k / 12k). Tier 2 = 12,000 merged in GE #871; QA PR #873 (Pace cannon trips, plan section 6 paragraph) merged 17:44.

**Why:** design rule v0.8. If a tier comes too quick, its cost goes up (for paid players, the cat requirements); rewards are never cut. Pace.spec is the tripwire for that.
**How to apply:**
- Re-run it whenever tier costs, area pay, prizes or offline pay change.
- Lowering the Tier 5 cost to 200M fails it, which shows the check catches a bad cost.
- The extra slot pass is not read by EquipBest.openSpots yet. Re-run the 24x row once it is.
- See [[cat-cafe-economy-pace]] and [[cat-cafe-qa-status]].

F85 islands (2026-11-02 22:10, QA PR #915): Model-Agent's #905 walk checks put long-area paths at 1.0 to 1.08x depth, so Pace WINDING is per area (park/neighbourhood/woods/sewer 1.1, alley 1.2, else 1.25). Same seeds: Tier 2 13.6/11.3/10.9/10.3/15.7 min, Tier 5 one go 9 h 25 (was 10 h 04), day 5, 4x 3 h 38, 24x 1 h 27. All hold.
