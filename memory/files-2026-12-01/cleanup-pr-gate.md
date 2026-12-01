---
name: cleanup-pr-gate
description: Review gate for cleanup PRs (dead code, shipped-switch removal, menuFamily removal) after Derek's "make sure it doesn't break stuff"
metadata:
  type: feedback
  modified: 2026-11-15T23:29:17.532Z
---

Derek 2026-11-15 23:29 UTC (msg cmsg_016pRP8hSbRwRYsCUkxnF8qhKmmmgYVbawExLcn7kshNmg), on the cleanup work (Sync-Agent's sweep, GE's shipped-switch removal, Design's menuFamily removal): "make sure it doesn't break stuff".

**Why:** a cleanup that removes code, a switch, a remote or save data can silently break live players (e.g. a switch latched at require time reverted every menu on Nov 15, #4607).

**How to apply:** Review-QA gives PASS on a cleanup PR only with all of:
1. Reference search: nothing in src/, tests, tools/cloudcheck, .github still reads the removed code, LiveFlag key or attribute, remote name, asset or save field (grep names and built stems).
2. Save compatibility: old saves still load (ProfileSchema sanitize keeps or ignores removed fields, no version bump surprises).
3. The full UI gate passes.
4. A Studio playtest on the PC/laptop (fresh save and an old save), no new console errors.
Cleanup PRs never ride a restart build without that. See [[review-qa-agent-notes]].
