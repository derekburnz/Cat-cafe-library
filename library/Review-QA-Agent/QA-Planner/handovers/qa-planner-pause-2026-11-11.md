# QA-Planner state at pause (2026-11-11 12:25 UTC, Derek paused all work for the GitHub suspension)

No GitHub calls retried. Nothing pushed after the pause.

Done today: Desert/Ruins review, tablet checklist, QA plan; closed issues #3078 #3077 #3072 #3063 #1957 #3105 and PR #3005;
PR #3261 (RankUpTier2 scene) merged; morning list at QA-Planner/notes/morning-tests-2026-11-11.md (41 items, status line says
publish 499 live at 11:50 UTC, not live: #3253, #3266, #3268, #3021).

Open work when resumed:
- #3024 tablets: ipadpro and tab1610 UI gate runs were killed at the pause (scratchpad ug-ipadpro, ug-tab1610). Rerun:
  cd tools/cloudcheck; node --max-old-space-size=3500 uigate.mjs --profile ipadpro (and tab1610), about 1 h each.
- #3018: PR #3021 conflict-free; cloud rows passed (Catalog 84, EffectsCarry 20); comment posted on #3018.
- Conflicted PRs reported to coordinator: #3101, #3036, #3243, #3075 (recheck after resume). #3253 needs main merged after #3261.
- #3144, #2585, #2871: Derek or PC-only rows parked on the morning list. #3098 and #2391: read results once #3101 merges.
- Keep adding other threads' test items to the notes/ morning file, never a new top-level file.
