---
name: cat-cafe-model-per-thread
description: Which Cat Cafe threads should run on Fable vs Opus vs Sonnet so Derek's Fable usage lasts (decided 2026-10-26, table in docs/studio-plan.md section 9)
metadata:
  type: project
---

Derek asked (2026-10-26) for a chart of which threads need Fable and which are fine on Opus so he does not run out of Fable. The table lives in docs/studio-plan.md section 9 of derekburnz/purr-pot.

Fable: game design thread (loop, economy, balance) and the first security review of each feature in the code review thread.
Opus: lead/setup, rough draft build, cat stats and equip best, UI, 3D models, growth research, re-reviews, the coordinator.
Sonnet or Haiku: playtest plans and reports, tools and skills searches, remote-control terminal chores on Derek's PC, file syncing.

**Why:** Fable burns the shared Max pool fastest; a wrong design or security call costs the most downstream work, everything else is building from a doc.
**How to apply:** start build and chore threads on Opus or Sonnet; switch a running thread when Derek asks. One Fable pass writes the decision to a doc (GDD, review, decisions.md), then Opus builds from it. On Derek's PC `.claude/agents/*.md` already pin these; game-designer uses `inherit`, so design sessions start with `/model fable`. See [[cat-cafe-scaffold]].
