---
name: instance-streaming-plan
description: Load only the areas a player is in (instance streaming), issue #4788, Derek OK 2026-11-16; audit now, switch-on only after the Wed Nov 18 update
metadata:
  type: project
  modified: 2026-11-16T12:30:49.641Z
---

Derek 2026-11-16 12:29 UTC: "I think its a good idea to only load areas they are in". Issue #4788 on derekburnz/Cat-Cafe holds the plan and the audit list (opened by Model-Agent).

**Why:** tablets crash 2.5 to 5% of sessions (#3918) and phones leave at join (#4601). Every device holds the whole world (area sets 61,000 instances, backdrops 18,400, camps 13,000). Model trims are worth about 1%.

**How to apply:**
- Audit fixes may merge now if safe with streaming off. The switch-on (Workspace StreamingEnabled in the Rojo project file, not a LiveFlag) and anything risky lands only after the Wed Nov 18 20:00 UTC update, in a restart update of its own after a dev copy pass.
- Lanes: Gameplay-Engineer (Controllers, UI, server stream-around before teleports, project file), Motion-FX (30 Effects files that call GetTagged with no added signal), Model-Agent (Atomic marks by suffix in rbx_export.MODEL_PROPS; lines for WorldBuilder go to GE), Review-QA and Sync (dev copy pass), Growth (crash and join read before and after).
- Known trap: WorldBuilder.buildCamp marks every area backdrop Persistent, which would keep 18,400 instances on every device. Proposed: only the town backdrop stays Persistent.
- Model side done 2026-11-16: moving child models Atomic (#4794), tier gates Atomic (#4806, rbx_export.MODEL_PROPS). Stations are Atomic and cannons Persistent in WorldBuilder. Left for Model-Agent: device instance count in town once streaming is on.
- #4958 (2026-11-16): the backdropsNear LiveFlag re-parents far area backdrop rings out of each client's Workspace. Turn backdropsNear OFF in the same update that turns streaming on (#4796); the two must never run together.
- Related: [[model-agent-state]], [[ci-and-actions-traps]].

- 2026-11-17 (GE): cafes going PersistentPerPlayer for the owner is ALREADY built in #5027 AreaOnlyService behind areaOnly (off until Sync's census); do not re-propose a PlotStub.
