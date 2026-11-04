---
name: cat-cafe-ui-hooks-f88
description: Server hooks for the F88 Luck UI (server #743 merged 2026-11-02 08:10) and F89 rare moments UI (server #753), as Gameplay-Engineer gave them
metadata:
  type: project
  modified: 2026-11-02T08:24:54.387Z
---

F88 Luck (server PR #743, merged 2026-11-02 08:10 UTC):
- PlayerState luck (1 to 3) and luckSources ({ id "statue" | "potion" | "lucky_day", value, endsAt? }); UIController passes both to UI.update.
- shared/Luck: text(luck) "Luck x1.3", apply(odds, luck) for food cards, applyMap for crate maps, DAY_WARNING, DAY_BANNER, UPGRADE "lucky_cat".
- Crates.oddsFor(crate, crateLuck, state.luck) for plain crates; golden crates and the lucky twentieth unchanged.
- Clock folder attributes Day, NextLuckyDay, LuckyDay (true sunrise to dusk on a Lucky Day).
- UIController calls UI.luckyDay(kind "warning" | "start", line) when the UI has it, else a Legendary announce.
- lucky_cat is a normal Catalog.upgrades row (BuyUpgrade), tier caps.
- Spec 1b: rename the bowl card's own luck line to "Comfy bowl: rarer visitors". F87 `luck` context tip on the first source.
- Review-Agent: shown odds must match the roll (food: Luck.apply(Bait.oddsFor(odds, bowlLevel), state.luck)); a Lucky Day countdown off NextLuckyDay and Day; RankUp caps line lists the Lucky Cat.

F89 rare moments (server PR #753, in review 08:15):
- SecuredRare(userId, catId, rarity, gold, variant) to every client for a big pull (Legendary, Mythical, gold Epic or better); only to the owner for a first Epic (rarity "Epic", gold false: the small card). UIController calls UI.securedRare(userId, catId, rarity, gold, variant); play the card only when userId is the local player's. Do not toast from it: the server's Announce stays the shout-out.
- FoundRareDecor(userId, decorId) to everyone for a Mythical crate piece; UIController calls UI.foundRareDecor(userId, decorId), else shows RareMoments.decorText as an announce for everyone but the finder (the finder's card comes from CrateResult and the reel).
- Big pull card DisplayOrder 44 (spec luck-and-rare-moments.md section 2a).

F95 longNap: PlayerState.longNap boolean in #754 (UIController passes it).

**Why:** agreed by message; names would otherwise drift.
**How to apply:** use these names for the F88 and F89 UI; order in [[cat-cafe-ui-queue]].
