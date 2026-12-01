---
name: model-agent-2026-11-14-midday
description: Model-Agent state at 12:10 UTC Nov 14: ad pack files G01 to G08, gold tone muzzle fix, #4179 Store "New today" slot, how the ads are made
metadata:
  type: project
  modified: 2026-11-14T12:03:46.561Z
---

Model-Agent, 2026-11-14 about 12:10 UTC. Follows [[new-areas-model-prs-2026-11-14]].

**Ads for Derek's 10 per campaign packs** (Derek 11:47 UTC: "draft me 10 ads pack for both campaigns send in a labeled zip"; Growth-Agent builds the zip). Folder `/mnt/project-files/Model-Agent/ads-2026-11-14/`, each ad as `_1920x1080.png` and `_1200x1200.png`: Ad_G01_Gotcha, Ad_G02_OrderUp, Ad_G03_PetMe, Ad_G04_SecretCatPastel (dark shape with glowing eyes only), Ad_G05_TameMe, Ad_G06_RescueMeBlue, Ad_G07_Wheee, Ad_G08_Dash. Sheet: `six-new-ads-check.png`. Scripts in its `src/` (ads14.py, ads14b.py, cut2.py; README.md says how). Run needs env FA_EV and EV_FONTS pointing at `Model-Agent/store-and-ads/update-2026-11-12` and EV_BIG at a folder of the big Mouse Dash art (CatCafe_Icon_Arcade_*.png, from the repo's exports/icons). Never the word "free" in ads.

**Gold tone** (#4133 and #4163): Review-QA found a dark block over the mouth on toned Tabby and Brownie. Cause: goldtone.py gave a muzzle patch (no twin part on the gold model) the colour of the mouth line drawn across it. Fixed on #4163 (head 71bd1f696): a part never takes a thinner face line's colour, it takes the part it sits in. Code PASS; the PC look of Tabby and Brownie comes from Review-QA before anyone turns goldTone on. Gold model files are dropped only after the switch is on and QA has looked.

**Other lanes** (Derek 11:42 UTC: never stop, take any lane): Gameplay-Engineer handed me #4175. PR #4179 (branch claude/update-feature): Store Featured "New today" slot, switch `updateFeature` off by default, `Config.UpdateFeature` = keys, starts, ends (first entry: four outfit packs, 2026-11-14 22:00 UTC for 24 h). Buy is tagged `featured_new` for #4177's purchase_source. Left for a follow-up after #4177 merges: the funnel "view" event with source featured_new. LiveFlags off count: each PR that adds a switch must fix the count against main.

**Traps**: another thread turned auto-merge off on my PRs by mistake once; after any such note re-arm them. StyLua 2.1.0 binary is at scratchpad `bin/stylua` (run only on the files changed, from games/cat-cafe). Closed claims #3997, #4066, #4067 (all area model PRs merged).
