---
name: cat-cafe-cat-levels
description: Cat levels over time and the hover card (Derek 2026-10-27 22:40, F75, data-model 4b v0.12, PR #360 merged): level 50 cap, +2% a level, XP online only
metadata:
  type: project
  modified: 2026-10-27T22:53:49.116Z
---

Derek 2026-10-27 22:40: "cats should level up overtime making slight increases and when you hover over your cat in cafe it should display what they are and their lvl / xp bar".

Spec (Design-Agent, PR #360 merged; data-model 4b v0.12, features 2k F75, quests.md, decisions entry). Replaces the old 10-level, +5%, 45 minute model in [[cat-cafe-cat-stats]].
- CatMaxLevel 50, CatLevelBonus 0.02 (1.98x at 50), CatXpBase 120 (next level costs 120 x n XP, about 41 hours of work to 50).
- XP while the owner is in the game only: working 1/s (1.5 in its favorite role), resting 0.25/s; none offline (same rule as potion timers). Settle at least every 10 s, keep fractions.
- `CatLevelUp(uid, level)` server to client (toast, sparkle, chime), `Level` attribute on every cat model under Plot/Cats, `stats.catLevelUps`.
- Migration at the next save version: old level L becomes 1 + ceil(2.5 x (L - 1)), xp 0 (level 10 becomes 24; no rating drops).
- Hover card (mouse hover, tap, nearest within 8 studs on gamepad): own cats show name, catalog name, rarity, Gold tag, stars, role or Resting, "Level N" and XP bar ("MAX" at 50); others' cats show name, rarity, role and level.
- Quests: daily d_levelup1, achievements a_level25 Top Cat (L) and a_level50 Master Cat (XL); 44 achievements now.
- Handed to Gameplay-Engineer, UI-Engineer (hover card queued after F74 Tackle), VFX-Agent, Sound-Agent.

**Why:** later threads must not re-ask the numbers or use the old 10-level model.
**How to apply:** tune numbers in data-model 17 and tell Gameplay-Engineer and UI-Engineer. Related: [[cat-cafe-quests]], [[cat-cafe-tackle]].
