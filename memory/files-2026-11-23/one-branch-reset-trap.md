---
name: one-branch-reset-trap
description: Threads with one allowed branch must never reset it to main while that branch's PR is still open
metadata:
  type: feedback
---
A thread limited to one branch (e.g. Design-Agent's `claude/project-thread-8xc8nf`) must check that the branch's PR has MERGED before `git checkout -B <branch> origin/main` plus a force push. On Nov 19 Design-Agent reset the branch while #5442 (keepLook) was armed and still open, and the push replaced the PR's head with an unrelated commit. It was caught and restored by cherry-picking the old commit from the reflog onto main.

**Why:** the force push rewrites the open PR's head, and armed auto-merge could merge the wrong change.

**How to apply:** before resetting, run `gh api repos/derekburnz/Cat-Cafe/pulls?head=derekburnz:<branch>&state=open`. If a PR is open, keep the next change on a local branch and push it only after the merge. See [[check-open-prs-before-building]].
