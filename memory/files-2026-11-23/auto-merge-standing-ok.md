---
name: auto-merge-standing-ok
description: Derek's standing OK (Nov 14 17:50 UTC) to arm auto-merge on every needed PR once Review-QA passes it, no per-PR ask
metadata:
  type: feedback
---

Derek 2026-11-14 17:50 UTC: "turn on auto merge for everything needed for the future." Every thread arms auto-merge (merge commit) on its PRs once Review-QA gives PASS or SAME_CODE at that head, without asking him per PR.

**Why:** the arming classifier sometimes blocks the call and he was being asked each time.
**How to apply:** when the arm call is denied, retry once singly; if still denied, cite this standing OK to Derek in one line rather than asking again. See [[update-release-process]].
