---
name: ci-stuck-required-checks
description: Fix for a green PR stuck blocked with "required status checks are expected", plus StyLua's ignore flag
metadata:
  type: reference
---
- Symptom: a PR is all green and auto-merge is armed, but GitHub shows it "blocked", and a direct merge fails with "2 of 2 required status checks are expected".
  - Cause: a cancelled check suite created after the green one counts as the latest.
  - Fix: DELETE then PUT `repos/derekburnz/Cat-Cafe/pulls/N/ccr/auto_merge` (merge_method=MERGE, expected_head_sha). That starts a fresh check run, the tree cache passes it, and auto-merge lands (#4414, 2026-11-15).
- StyLua run with explicit paths (`stylua src tests`) ignores .styluaignore unless you pass `--respect-ignores`. Without it, StyLua reformats the vendored Vendor/ProfileStore.luau, which must stay exactly as shipped (Review-QA catch, 2026-11-15).
- See [[ci-and-actions-traps]].

- Stacked PRs (Design-Agent, 2026-11-16): GitHub does NOT retarget a PR whose base branch merged unless that branch is deleted. #4907 (base claude/wheel-spins) merged into the old branch after #4892 hit main, so nothing reached main; redone as #4912. When the lower PR merges, retarget the upper PR to main by hand (PATCH pulls/N base=main) before it auto-merges.
