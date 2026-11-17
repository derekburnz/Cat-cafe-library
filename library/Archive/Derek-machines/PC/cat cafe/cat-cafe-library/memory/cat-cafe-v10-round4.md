---
name: cat-cafe-v10-round4
description: Design v0.10 from the round 4 answers (Derek relayed 20:09 2026-10-27) and the Codes Cat stand (20:10), PR #314, with the Set 4 questions now open
metadata:
  type: project
  modified: 2026-10-28T01:17:49.982Z
---

Round 4 answers 1 to 16 are word for word in docs/design/cat-cafe/feedback/answers-2026-10-27-round4.md (the doc does not say who wrote each, so it is not attributed). Design v0.10 merged in docs PR #314 at 21:01 (with the intro cutscene F72 docs from Tutorial-Agent: intro-cutscene.md, features 2h; and two engineer rulings: F48 Index pieces count against the decor spot cap, and shared stray and rescue gold rolls use the highest goldLuck among players in the server with that area unlocked):
- Kept: hold E 0.5 s, one miss ends a catch, 1 to 5 circles, safe zone at the stripes, no cats from spins, the 18 later area cats.
- Drop walks home (F67, data-model 10c): Returning stray at 8 studs/s to homePos, anyone picks it up on the way, at home a normal stray (no charm on re-catch), 60 s fallback, refused at night. Shove drops still stay put (Set 4 Q1 asks).
- One or two props per themed cat (PropSlot2, _Prop2); every working cat shows a role piece; Entertainer with Head and Back props wears the party hat over its head prop at work (F71, waits on Set 4 picks). Gold Legendary and Mythical effects turn gold.
- Tip Jar step 9 (60 min) 600 s coins min 1,000 + 10 fish + spin; step 12 (120 min) Caviar, Classic Crate, 25 fish, 2 spins, Tip Potion (F68). Daily Treat in data-model 11e (F70): day 7 Golden Classic Crate, Star Treat, 50 fish, 3 spins.
- Food rarity badges (Kibble Common, Tuna/Sardines Rare, Salmon/Caviar Epic, Moon Milk Legendary, Star Treat Mythical) and a Spin Odds button (F69).
- Index bonus kinds (golden-fish.md 5, 5b): normal track tips, gold track goldLuck (2,3,5,5,5,10%, cap 1.5), All Cats baitSpeed (cap 0.5), bigger finishing prizes. Index tips drop from +148% to +35% (Set 4 Q7 asks).
- Codes: Codes Cat on a stand with a walk-in CodesCircle (radius 4, closes past 5, no key press); `launch` (inactive until public), `group` with requiresGroup (IsInGroup, GroupId 0 until the game moves to Derek's group), milestone codes later.
- Monetization: a future monetization agent decides; Robux items may help a player as long as everything is earnable in game (supersedes "decor packs looks only"). Proposed skill wording note for the lead in decisions.
- Research for the later areas: docs/design/cat-cafe/area-ideas.md (second props, swaps, one thing to do per area).

Set 4 (10 questions for Derek or Gavin) is in questions-for-gavin.md and the Game Ideas doc. Briefed 20:30: Gameplay-Engineer, UI-Engineer, Model-Agent, VFX-Agent.

Feedback audit (Derek 2026-10-28 01:06, Design-Agent done 01:17): all saved doc feedback (rounds 1 to 4, 62 agreed items) checked against main and thread queues; gap list at /mnt/project-files/Design-Agent/feedback-gap-list.md. 40 built, 3 replaced by later calls, 3 in flight, 3 backlog or waiting on outside events, 13 not built. Those 13: six already queued at Gameplay-Engineer (F57, F58, F60, F61, F62, F67); six got their UI half (F57, F59, F60, F61, F63 to UI-Engineer) and model half (Collector, Mystery Visitor, gift box, four potion bottles with icons to Model-Agent) queued 01:17; F70 Daily Treat was queued nowhere and is now last on Gameplay-Engineer, UI-Engineer and Sound-Agent. Set 4 still unanswered. Do not re-run the audit; update the gap list instead.

**Why:** later threads build these and must not re-ask.
**How to apply:** numbers live in data-model.md and golden-fish.md; check Set 4 answers in the doc before asking again. Related: [[cat-cafe-v08-night]], [[game-ideas-doc]], [[cat-cafe-golden-fish]].
