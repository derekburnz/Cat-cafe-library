---
name: check-open-prs-before-building
description: Before building any issue, search open PRs for its number (an unclaimed issue can still have an armed PR)
metadata:
  type: feedback
  modified: 2026-11-18T19:12:46.080Z
---
Before building an issue, search open PRs for "#<n>" and the switch name, even if the issue has no `claim` label. Design-Agent built #5343 for #5311 on Nov 18 while GE's #5323 for the same issue was already reviewed and armed; it was closed as a duplicate.

**Why:** issues often lack the claim label while a PR is open, and duplicate switch PRs conflict on LiveFlags.

**How to apply:** `gh api -X GET search/issues -f q='repo:derekburnz/Cat-Cafe is:pr is:open 5311'` (or list_pull_requests) before starting; if found, review or leave it.
