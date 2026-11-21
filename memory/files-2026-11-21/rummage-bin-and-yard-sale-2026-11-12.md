---
name: rummage-bin-and-yard-sale-2026-11-12
description: Derek's 2026-11-12 15:01 to 15:05 UTC asks: Rummage Bin roll with hovering odds list (#3608) and the Yard Sale lucky pick draft (#3609)
metadata:
  type: project
---

**Rummage Bin (#3608, parts #3610 server and pad, #3611 list, #3612 roll and effects, #3613 pictures and test).** Derek 15:01 UTC asked for a hovering list with odds and pictures, a roll that ticks through and lands, then the minigame, better prizes, bigger effects for better prizes. Switch `binRoll`. Prize is rolled on the server before the minigame and kept on a miss (never lost or rerolled). Table OK'd by Derek 15:05 UTC with one buff: 2 Tuna + 3 fish 28%, 10 fish 22%, 2 Salmon + 8 fish 15%, Alley Crate 15%, Lucky Potion 12%, Golden Alley Crate 5%, Big Money Potion 3%. First 3 fixed wins unchanged, shown with no roll. Honesty rules: roll shows the server's pick, no near miss staging.

**Yard Sale rework (#3609, parts #3614, #3615).** Derek 15:03 UTC: rework the Tier 3 station (Yard Sale, Neighbourhood) into a chance mechanic landing a crate, golden crates possible, every 2 hours. Draft: free lucky pick every 2 hours, holds 1, always wins a crate, never costs anything: Classic 38%, open area crate 50%, Golden Classic 8%, golden open area crate 4%. Switch `yardSaleRoll`. OK'd by Derek 15:09 UTC ("ok to all 3"): table, 2 hours, name stays Yard Sale; open to build. Pictures: Design-Agent/for-derek-2026-11-12/rummage-bin-3608.png and yard-sale-roll-draft.png.

**Auto rejoin (#3602, PRs #3603, #3607, switch `autoRejoin`):** Derek reversed his earlier no at 14:36 UTC ("add auto rejoin", land back at the cafe in the 2x zone). Tip Jar session gifts restart on a rejoin (accepted). See [[store-and-afk-2026-11-12]].

**Pet a cat (Derek 17:48 to 17:49 UTC, from a player idea; Gameplay-Engineer files the issue, switch `petCats`):** a Pet prompt on a cat in your own cafe gives that cat 2x pay for 1 hour with a heart by its money. Derek's own picks: ONE cat at a time, petting another moves the heart, online pay only. Design picks: each pet starts a fresh full hour; multiplies with money passes and potions but never above 2x together with the party or AFK slot. The crediting player's name must not be written in the public repo.

To fix in the next docs PR after #3623 merges (Review-QA 18:23 UTC): camp-stations.md 3a must name `Config.YardSaleRollHours = 2` (YardSaleClaimHours stays 4 for the old crate), and the "not built yet" notes on binRoll and yardSaleRoll are out of date (server parts and the bin's board merged, switches off; Yard Sale table in #3645). Golden crate odds are 70 / 24 / 6 since #3668 (lucky 20th open keeps 80 / 17.5 / 2.5).
Next docs pass (after #3675): camp-stations.md 3a must say the Yard Sale pick is pressed on its card only, the ring never spends a pick (#3669); binRoll goes on after the 19:10 UTC restart (Derek 17:51 UTC). #3660 picks: new saves start with a table, $850 stays, roadmap row "Your first table is open", no table funnel steps logged for new saves.

**Achievements (#3694, Derek 20:39 UTC, after launch, Gameplay-Engineer):** lower ten big targets (same ids), 15 in-between steps, 11 new ones for today's features (70 total), item reward by line with money and pass XP by size unchanged, titles for XL as a second step; nothing claimed is lost; play time must read hours. Spec to be written into the design docs when built.

Cafe rest banner (#3701, Derek 22:07 UTC): banner shows on every cafe entry, short line, never cut off. Three states: "Stand still for 2x money", "2x money in 1:20" / "Almost resting", green "2x money ON". Party wording has no number. Rides afkCafe. Handed to Gameplay-Engineer behind Mouse Dash fixes. Picture Design-Agent/for-derek-2026-11-12/cafe-rest-banner.png. afk-cafe.md section 6 to write when built.
