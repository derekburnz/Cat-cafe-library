---
name: bug-reports-deleted
description: In-game bug reports in BugReports_v1 get deleted hours after saving by something outside the repo; reader reads deleted revisions (#5711)
metadata:
  type: project
---

Found Nov 24 (#5711, PR #5712): every BugReports_v1 report since Oct 28 is DELETED, in bursts a minute or so apart (Nov 12 03:12, Nov 13 01:20, Nov 14 16:56, Nov 17 23:52, Nov 20 15:16, Nov 23 01:07, Nov 24 01:21 UTC). No game code or Actions run deletes them, so the remover is outside the repo: Creator Hub Data Stores Manager, Studio or a PC key. ANSWER (Derek Nov 24 13:05 UTC): Derek reads and clears the reports himself; expected, #5711 closed.

**Why:** reports looked like "0 entries" and player feedback was invisible.
**How to apply:** bug-reports.sh (after #5712) lists with showDeleted and reads a deleted report from its newest ACTIVE revision (kept 30 days), marked "[deleted from the store ...]". Never print a full report key in an Actions log: it ends in the user id (public repo, #3103). If Derek finds the deletions are Roblox right-to-erasure or another player-driven removal, stop reading deleted revisions (Review-QA, Nov 24).
