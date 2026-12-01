---
name: luau-local-limit
description: Cat Cafe files at Luau's 200 top-level local limit (UI/init, Audio/init) and how to add code to them
metadata:
  type: reference
---

- UI/init.luau is at Luau's 200 top-level local limit (#3854): a new top-level local breaks its compile in the UI gate ("Out of local registers") while luau-lsp passes. Require inside the function, or add to an existing table.
- Audio/init.luau is at exactly 200 top-level locals since #5069 (Nov 17): a new `local X = require(...)` there fails analyze with "Out of local registers". Require inside the follow function instead (#5072 did).

**How to apply:** before adding a top-level local to a big client file, run `node analyze.mjs` (it compiles at -O1 and reports "Out of local registers"); require inside the function that uses it. See [[ci-and-actions-traps]].
