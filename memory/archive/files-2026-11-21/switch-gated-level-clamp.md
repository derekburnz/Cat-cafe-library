---
name: switch-gated-level-clamp
description: Review rule: any upgrade whose maxLevel rises behind a switch must be kept in ProfileSchema.migrateV3Upgrades or saves lose levels on fresh servers
metadata:
  type: project
  modified: 2026-11-19T19:58:43.338Z
---

ProfileSchema.migrateV3Upgrades clamps every upgrade level to def.maxLevel at load, before a fresh server has read its LiveFlags. Any upgrade whose cap is raised by a switch gets erased on each update unless the clamp allows the switch's top too.

Cases fixed so far: tables (tablesEight, #5441/#5448) and net (netTiers, #5492, 2026-11-19, a player lost Net 4/5 on every update).

**Why:** both cost real players bought levels; the first one also forced a restart.
**How to apply:** when reviewing a PR that raises any upgrade's maxLevel behind a switch, fail it unless migrateV3Upgrades keeps the higher top. Related: [[one-branch-reset-trap]].
