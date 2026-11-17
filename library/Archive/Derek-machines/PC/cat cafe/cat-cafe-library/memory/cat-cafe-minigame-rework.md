---
name: cat-cafe-minigame-rework
description: Derek 2026-10-28 14:19 to 14:22 asks (net swing, more and faster circles, harder rescues, slower tier pace, offline returns), modelled by Design-Agent, parked on Set 5 questions
metadata:
  type: project
  modified: 2026-10-28T14:28:09.102Z
---

Derek 2026-10-28 14:19 to 14:22 (via coordinator to Design-Agent):
- Net: the character carries a net; click smacks it down; a hit starts the catch; a miss near a cat makes it run a little. Net is put away while holding a cat and comes back after. Send the swing ideas to Animation-Engineer when done.
- Circles: start higher, Common 3, Rare 4, Epic 5 and so on, each rarity faster.
- Rescues: more polished and harder.
- Tiers: first one fast is fine, then slow down exponentially, aim for at least 5 to 10 h of play; going offline and coming back to rewards to progress is fine.

Stopped at 14:24 by Derek's usage directive ("push everything working to live and fill whatever questions might be needed into the doc"). Nothing specced, no PR. Open questions are Set 5 Q1 to Q13 in the Google Doc (tab t.7l71qlm7tbdw).

Modelled numbers (Design-Agent scratch, 50 ms reaction model):
- Net swing: click, gamepad R2, touch Net button; server-judged arc about 7 studs, plus or minus 60 degrees, 1.5 slack, judged at arrival plus 0.15 s; cooldown about 0.8 s; a miss hops nearby free strays fleeStuds x 0.25; a player's cats never hop before their first catch; no swing while carrying; strays locked by another player skipped.
- Circles 3/4/5/6/7, shrinkSeconds 1.20/1.00/0.82/0.68/0.56. Today's catchWindow gives Basic Net 91/72/41/14/2.5%. catchWindow 1.0/0.95/0.9/0.85/0.8 gives Basic 95/86/69/46/23%, Master 100/100/98/93/80% (the recommended set, Set 5 Q3).
- Rescue: marker speeds up 0.08 per hit and hits plus 1 per rarity gives 100/99.7/85.5/43/12% (now 100/100/96.5/73/37%).
- Tier pace target: T2 about 15 min, T3 about 50 min, T4 about 2.5 h, T5 about 7 h. Cost sets not yet solved. Offline cap 1 h to 8 h proposed (Set 5 Q6).

**Why:** a later Design-Agent should start from these numbers and Derek's Set 5 answers, not redo the modelling.

**How to apply:** when Derek answers Set 5, spec net swing, circles and rescues in one design doc, send the swing ideas to Animation-Engineer, then solve tier costs with the econ model (current pace in [[cat-cafe-economy-pace]]). Related: [[cat-cafe-catch-controls]], [[cat-cafe-bowl-levels-difficulty]], [[cat-cafe-tackle]].
