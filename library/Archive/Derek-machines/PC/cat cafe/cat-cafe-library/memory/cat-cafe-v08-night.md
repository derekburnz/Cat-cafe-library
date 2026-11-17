---
name: cat-cafe-v08-night
description: Design v0.8 (Gavin round 3 Q1 to Q6, PR #293), the Codes Cat (F65) and v0.9 short night (F66, PR #297), 2026-10-27 evening, with build order
metadata:
  type: project
  modified: 2026-10-27T19:44:35.983Z
---

Gavin's round 3 answers 1 to 6 (relayed by Derek 19:20) are word for word in docs/design/cat-cafe/feedback/gavin-2026-10-27-round3.md; design v0.8 merged in PR #293 (data-model notes, features section 2f F55 to F64):
- Q1 getaway: on catch or rescue, others within 10 studs pushed 8, catcher speed 24 for 5 s (we did both of his "or").
- Q2 a shove always drops the cat (BumpChance 1.0); anyone picks it up with hold E via PickUpCat, no owner window; old carrier can shove back.
- Q3 fleeStuds doubled 24 to 64; only the misser pays (self wait 3/6/10 s by misses in a row, slowed to 12 for 2 s); Mythical wave Announce.
- Q5 dealer amounts per food every 300 s (DealerAmountWeights), same on all servers, per player; BuyDealerFood(lureId, window).
- Q6 night pays 100%, night bait 300 s; day tip piles (+~20%), rich visitor 120 s; Cat Collector visitor trades a resting unlocked cat for fish/food/spins/crates by rarity x gold x roll; Mystery Visitor gifts, four potions; cats get `locked` (gold, Legendary, Mythical default).
- The all-areas Index track is "All Cats" (Cat Collector is the visitor now).

Codes (Derek 19:33, F65, data-model 11d): Codes Cat station in the street plaza, case-insensitive, code `playtest` (5,000 coins, 300 fish, 10 spins, crates, food, potions or `playtest2` later), once per player, 1 try per 2 s, 60 s lock after 5 wrong; retire before going public.

Short night (Derek 19:40, 19:41, v0.9, F66, PR #297): night 90 s, new server opens at sunrise, 15 s dusk warning, areas close at night (fences, Travel refused), players swept home every 2 s with carried or dropped cats checked in, one fresh wave of 10 per area plus traps at sunrise with the Mythical banner. "In waves on every night reset" means one big wave per reset (Derek confirmed 19:46).

Build order sent to Gameplay-Engineer 19:45: F66 first, F52 (PR #295 up), F53, F54, F65, then F56, F55, F57, F58, F60, F61, F59, F62, F63, F64. UI-Engineer, Model-Agent, VFX-Agent and Sound-Agent got their lists. A gold first catch pays both fish rows (Epic 8 + 16).

Round 4 for Gavin = old round 3 Q7 to Q22 renumbered Q1 to Q16 (doc and questions-for-gavin.md); Q4, Q9, Q11, Q12, Q13, Q15 plans updated.

**Why:** later threads build these and must not re-ask Gavin or Derek.
**How to apply:** check the PR numbers' state first; numbers live in data-model.md. Related: [[cat-cafe-design]], [[cat-cafe-golden-fish]], [[game-ideas-doc]].
