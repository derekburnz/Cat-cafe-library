---
name: new-worlds-polish-2026-11-15
description: DONE (merged as #4457 and #4458 on Nov 15). Model-Agent look pass over Snowy, Water Park and Castle on Nov 15: what was found, the local-only Water Park paint commit, what to push after 18:30 UTC
metadata:
  type: project
---

Coordinator asked (2026-11-15 11:50 UTC) for a polish pass on the three new worlds for after the 20:00 UTC release, local commits only.

- All three sets (`CatCafe_Snowy_Set`, `CatCafe_WaterPark_Set`, `CatCafe_Castle_Set`, each 150 x 560) pass rbx_zfight with 0 faults on main. Overview sheets: /mnt/project-files/Model-Agent/new-worlds-polish-2026-11-15/.
- Weakest look was Water Park's Ride Row (plain grey asphalt). Added 64 flat painted confetti dots in `waterparkset._ground` (paint only, 155 cat spots still clear). Local branch `claude/new-worlds-polish` in the scratch worktree wt-polish, commit e4dbf7b10, NOT pushed; patch backup waterpark-dots-unpushed.patch in the folder above.
- Other soft spots seen, not changed: Snowy is sparse round the frozen lake (z about -140 to 0); Castle's tournament field corners are a little bare.

**Why:** push hold until 18:30 UTC on Nov 15 for anything not in the 20:00 release.

**How to apply:** after 18:30 UTC push the branch, open a PR with label model and send it to Review-QA; it changes a set that is live from 20:00, so it merges after the release, never before. See also [[cherry-blossom-grove-area]] for the other local commits waiting on the same hold.
