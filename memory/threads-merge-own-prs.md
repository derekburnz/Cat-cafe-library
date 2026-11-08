---
name: threads-merge-own-prs
description: Derek lets every project thread merge its own pull requests on derekburnz/purr-pot without asking him (2026-10-26 16:53 UTC)
metadata:
  type: feedback
---

Derek wrote on 2026-10-26 16:53 UTC: "change to allow any thread to merge themselves no need for my permission". The coordinator's reading: a thread merges its own PR once CI is green on a head that includes the latest main and the reviewer's findings are addressed, then reports the merge.

**Why:** Derek was the bottleneck for nine PRs that sat green waiting on him; he wants threads to finish their own work end to end.

**How to apply:** before merging, merge main into the branch if it moved, wait for both CI jobs green on that head, and check the reviewer thread's verdict has no open blockers. The studio pipeline still holds (designer spec, engineer build, reviewer check, QA playtest; no agent signs off its own work), so the merge needs the reviewer's pass, not just green CI. Tell Derek in one line after merging. See [[cat-cafe-pr-stack]].
