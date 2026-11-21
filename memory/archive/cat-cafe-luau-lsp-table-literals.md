---
name: cat-cafe-luau-lsp-table-literals
description: CI's luau-lsp rejects table literals that mix a singleton-union value (Rarity, SourceId) with plain strings; cloudcheck's analyzer misses it
metadata:
  type: feedback
  modified: 2026-11-02T08:22:39.895Z
---

Twice on 2026-11-02 (#743 CafeService luckView, #753 RareMomentService rare_secured fields) CI's luau-lsp failed on a table literal whose first element or field was a singleton union (Types.Rarity, Luck.SourceId) where the target was `{ string }` or a type with `id: string`: table properties are invariant, so `{ def.rarity, "yes", how }` is inferred as `{ Rarity }` and fails. tools/cloudcheck's `analyze.mjs` passed both; the real luau-lsp binary flags it with "TypeError:" (capital E, so grep for TypeError, not "error").

**Why:** each one cost a red CI round and a re-review.
**How to apply:** type such tables first (`local fields: { string } = {...}`, `local row: Types.X = {...}` with `:: string` on the singleton), and when running luau-lsp locally count `TypeError` lines rather than grepping for lowercase "error". See [[cloud-session-tooling-limits]].
