---
name: ci-spec-typecheck
description: CI type-checks the specs too; run analyze --tests before pushing a spec change
metadata:
  type: feedback
---

Specs are type-checked too ("Unit tests and strict type check" runs on tests.project.json). Run `node analyze.mjs --tests` in tools/cloudcheck before pushing a spec change; plain `node analyze.mjs` skips tests/. A `for _, b in { t.a, t.b } do b.field end` loop over table entries fails there with "does not have key"; index each entry directly (Motion-FX, #5066, 2026-11-17).

**Why:** #5066 went red on "Unit tests and strict type check" after local `node analyze.mjs` passed (2026-11-17).
**How to apply:** for any change under tests/specs, run `node analyze.mjs --tests` in tools/cloudcheck first. See [[ci-and-actions-traps]].
