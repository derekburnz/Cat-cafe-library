---
name: cat-cafe-native-automerge
description: Since 2026-10-27 22:02 threads turn on GitHub's own auto-merge (merge commit) for reviewed PRs on derekburnz/Cat-Cafe; the automerge label is the fallback; main ruleset in since 22:14
metadata:
  type: project
  modified: 2026-10-27T22:10:16.614Z
---

Derek turned on "Allow auto-merge" in the repo settings at 22:02 UTC on 2026-10-27 and said to use it on all future PRs. Tools-Agent wrote it into CLAUDE.md, merge-and-publish skill section 1, setup guide step 18 and decisions.md (PR #344, merged 22:09, cf4828e) and told Gameplay, UI, QA, VFX, Design, Model, Review and Sound threads.

- Step: after review, `enable_pr_auto_merge` (owner derekburnz, repo Cat-Cafe, mergeMethod MERGE). Never squash or rebase.
- GitHub refuses when the PR is "clean" (already green); then add the `automerge` label as before. A merge conflict ("dirty") blocks it until main is merged in. Never use both: the label dispatches a second CI run.
- Never add `paths` filters to check.yml: required checks that never report leave PRs waiting forever.
- check.yml also runs on `auto_merge_enabled`, so enabling re-checks against the main of that moment.
- Native auto-merge only waits for REQUIRED checks. Main had none at 22:09. Derek must add a branch ruleset (github.com/derekburnz/Cat-Cafe/settings/rules): include default branch, require "Rojo sourcemap, luau-lsp, Selene, StyLua" and "Luau unit tests and strict type check (WebAssembly Luau)", no "up to date" box, keep block force pushes and restrict deletions. Done by Derek 22:14 (ruleset id 25996536, checked via the public rules API). Tested on PR #350: auto-merge accepted while checks ran, stayed on through a conflict-fix push, GitHub merged it 22:21.
- Workflow-touching PRs can take native auto-merge; when refused, merge by hand with merge_pull_request (merge).

**Why:** the label flow costs two CI runs per PR and helped burn the private Actions minutes; GitHub's queue is simpler.
**How to apply:** turn auto-merge on right after review, while checks still run, so it is accepted. Related: [[cat-cafe-merge-publish]], [[cat-cafe-repo-public]], [[threads-merge-own-prs]].
