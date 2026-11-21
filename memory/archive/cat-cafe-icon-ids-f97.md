---
name: cat-cafe-icon-ids-f97
description: Roblox asset ids for the F93 net and F97 shop pictures uploaded 2026-11-02 (gold fish, seven foods, perks, coins, spin, nets)
metadata:
  type: reference
---

Uploaded by Tools-Agent 2026-11-02 (sources assets/cat-cafe/exports/icons/CatCafe_Icon_<Name>.png). Each upload is a new asset; never upload the same file twice.

F93 nets (Model-Agent #688), in UI ShopIcons since #693: Net_L1 Basic 88249861079985, Net_L2 Sturdy 109283262373376, Net_L3 Pro 86969687070766, Net_L4 Master 110774936117621. Net levels are 0 Basic to 3 Master; the Upgrades row shows Net_L(level + 2).

F97 (Model-Agent #690, 13 pictures): GoldenFish 75310291409772 (shiny gold fish, replaces the round cat-face coin everywhere), Kibble 72655226790914, Tuna 124162697131689, Sardines 139838878350639, Salmon 80858934641565, Caviar 85088071747450, MoonMilk 131532306991173, StarTreat 84410663358335, Perk_GoldenEspresso 98225135686857, Perk_BigBowl 106206692502921, Perk_ExtraDecorSpot 72709782259210, Coins 114567888385946 (three gold coins, PrizeChips), Spin 109715715479737 (wheel, PrizeChips).

Upload workflow: one upload-image.yml run takes a batch (paths separated by spaces in the path input).

**Why:** ids are only in thread messages; a later thread needs them to wire pictures.
**How to apply:** put them in games/cat-cafe/src/client/UI/Components/ShopIcons.luau (or Theme.textures for the fish coin); see [[cat-cafe-ui-state]].

Merged in #704 (2026-11-02, 833521f1): all F97 ids above wired in ShopIcons/Theme; Potion_BigTip is now 88414799294549 (Big Money jug, #700). Theme.glyphImages maps the 🐟 glyph to the gold fish picture; food glyphs moved off 🐟 (sardines 🐠, unknown food 🍽️).
