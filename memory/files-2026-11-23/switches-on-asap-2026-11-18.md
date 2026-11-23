---
name: switches-on-asap-2026-11-18
description: Derek Nov 18 23:03 UTC standing rule, every merged switch goes on right away with no 2 h spacing; what was flipped and what stays off
metadata:
  type: feedback
---
At 23:03 UTC on Nov 18 Derek wrote "why do we keep scheduling switches of updates days later??? push them out asap". There is no more 2 h spacing between flips and no D1-hook buffer. A switch goes on as soon as its PR merges and is published, and a saved-data switch goes on right after a restart onto that build.
**Why:** staggered slots pushed live features into the next day, and Derek was angry about it.
**How to apply:** after a merge, flip the switch at once. flags.yml has a concurrency group, so a pending run gets cancelled when another one queues behind it. Dispatch one at a time and wait for each to finish (Motion-FX lost a firstCatchWow run this way). Every switch must still be able to go off.
Turned on Nov 18 between 23:07 and 23:26: nextGoalBeat, bigNet, goalNeedLine, nightLine, easyKeep, perfectCatch, companionMenu, bigTreats, companionTraits, afkStay (after the 23:11 to 23:22 restart), parkFirstEasy and parkRankPoint. Motion-FX turned on quickFirstRings, gemsShrink and firstCatchWow.
Still off on purpose:
- autoRankUp: it would auto-open a menu, which breaks Derek's rule.
- areaWhole: waiting on Sync's phone check.
- harvestHollow: vaulted.
- noIntro, catchFirst, firstFlightDirect, nightCatch, rally: earlier decisions.
Related: [[gameplay-engineer-2026-11-18-evening]].
