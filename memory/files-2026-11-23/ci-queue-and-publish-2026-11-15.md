---
name: ci-queue-and-publish-2026-11-15
description: CI queue etiquette (no needless merge-main pushes, no cancels), stacked PR arming, and publish runs that skip for hours
metadata:
  type: feedback
---

Sync-Agent 2026-11-15 17:29 UTC: do not push "merge main" into PR branches unless there is a real conflict. Each push restarts the checks at the back of a queue of about 180 jobs. Do not cancel runs. See /mnt/project-files/Sync-Agent/ci-speed-2026-11-15.md.

**Why:** each extra push restarted checks at the back of the queue on Nov 15, and a "goes live in 20 minutes" message to Derek turned out wrong because publishes were skipping.
**How to apply:** check mergeable_state before merging main; check the publish workflow's latest successful run time against the merge time before saying a fix is live. See [[ci-and-actions-traps]].

Restart night 2026-11-15 (Gameplay-Engineer): at 19:37 UTC 34 jobs were queued and an auto publish build had waited 52 min for a runner. Check the queue 30 min before any restart publish and get unneeded CI cancelled (Sync-Agent, on Derek's word) early. A stale auto publish whose gate already ran has a FIXED old sha and no second newer-than-live check: cancel it before a hand publish or it can roll the live build back. With free runners a hand publish goes live 1 to 2 min after dispatch, and the countdown adds 10 min. A newer hand dispatch replaces an older pending one in publish-hand (handy to add a late merge).
