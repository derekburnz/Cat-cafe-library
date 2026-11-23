---
name: stylua-vendor-trap
description: Run StyLua from games/cat-cafe, never the repo root, or it reformats the vendored ProfileStore
metadata:
  type: feedback
---

Run `stylua --respect-ignores src` from games/cat-cafe, never from the repo root. From the root, .styluaignore isn't read, so it reformats src/server/Vendor/ProfileStore.luau, the vendored save library that we never touch.

**Why:** On Nov 16 this slipped into #4953 and #4904 (an 879-line diff in the save path). Review-QA blocked it.

**How to apply:** If it happens, restore the file with `git checkout origin/main -- games/cat-cafe/src/server/Vendor/ProfileStore.luau` and push. Related: [[ci-and-actions-traps]].
