---
name: cat-cafe-cat-stats
description: Cat Cafe cat stats (charm, level, XP, rating) and Equip best design, where the code lives and the PR that adds them (2026-10-26)
metadata:
  type: project
  modified: 2026-10-26T06:56:09.019Z
---

Levels changed 2026-10-27 22:40 (cap 50, +2%, online XP): see [[cat-cafe-cat-levels]]; the level numbers below are the old model.

Built 2026-10-26 by the "Build cat stats and equip best" thread while Derek waits on Gavin's gameplay answers. Repo derekburnz/purr-pot, branch `feature/cat-stats-equip-best`, PR #4 https://github.com/derekburnz/purr-pot/pull/4 (stacked on PR #3 engineer/review-fixes, which sits on PR #1; merge order 1, 3, 4). Reviewed sound by the reviewer thread 2026-10-26 11:52 UTC, review fixes pushed (EquipBest rate limit 1 per 2 s in Net.luau, XP only for online time), Merged into main 2026-10-26 16:45 UTC (merge commit d96ad5d).

- Model: per-cat `charm` 0..100 rolled once at catch (average of two uniform rolls, triangular, ~8% five star), `level` 1..10 (+5% rate per level), `xp` = seconds placed (level n to n+1 costs 60 x n s, max level after 45 min). `rating = rarity rate x charm x level x variant`. Charm 50 = exactly 1.0x so the starter Tabby and every existing number are unchanged. Stars = charm in bands of 20.
- Income: `sum(rating x favorite 1.5) x cafeMultiplier x prestigeMultiplier`; prestige = 1 + 0.25 x `renovations`, always 1.0 until Renovate (rebirth) ships. Rebirth seam and any customer-driven model both plug into `Economy.incomePerSecond` only.
- Equip best: exact assignment via Hungarian algorithm (`shared/EquipBest.luau`), tested against brute force. Remote `EquipBest` takes no args. UI thread added the button and stats rows in `src/client/UI`.
- Code: `games/cat-cafe/src/shared/CatStats.luau`, `EquipBest.luau`; profile VERSION 2 (v1 cats migrate to level 1, charm 50). Docs: data-model.md section 4b, 11, 14, 15, 17; decisions.md "Proposed by the cat stats thread".
- Open recommendation for the engineer: roll charm in CatService at spawn and set `Charm`/`Stars` attributes on strays so the prompt shows stars (UI already reads them).
- Cloud formatting: StyLua runs in cloud threads via the WASM npm package `@johnnymorganz/stylua` (see [[cloud-session-tooling-limits]] and [[cloud-luau-testing]]).

**Why:** Derek asked to build only what is certain regardless of Gavin's answers (stats, equip best, inventory).
**How to apply:** Treat section 4b numbers as the balance source; keep alley, income and rebirth logic behind the seams above.
