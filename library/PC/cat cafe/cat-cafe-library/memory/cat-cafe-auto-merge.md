---
name: cat-cafe-auto-merge
description: From 2026-10-27 22:02 every Cat-Cafe PR uses GitHub auto-merge (enable_pr_auto_merge, MERGE); the automerge label is only the fallback
metadata:
  type: feedback
  modified: 2026-10-27T22:14:55.616Z
---

Derek turned on GitHub auto-merge at 22:02 UTC on 2026-10-27 and wants it on every PR. Tools-Agent's PR #344 put the rule in CLAUDE.md and in section 1 of the merge-and-publish skill.

Once review is done and the findings are addressed, call `enable_pr_auto_merge` with owner derekburnz, repo Cat-Cafe, the PR number and mergeMethod MERGE. Never squash or rebase. GitHub then merges when the two required checks pass.

If the tool refuses, add the `automerge` label as before. It refuses with "clean" when the PR is already green, or "unstable" when main has no required checks yet, which lasts until Derek adds the ruleset in setup guide step 18. Do not add the label when auto-merge was accepted: the label only starts a second CI run.

PRs that touch .github/workflows can take auto-merge too. If it is refused, merge them by hand (merge_pull_request, merge) once green.

The first QA PR to get auto-merge accepted was #347 (22:14).

**Why:** the label path doubled CI runs, and the free Actions minutes already ran out once today.
**How to apply:** use this in place of the label step in [[cat-cafe-merge-publish]].
