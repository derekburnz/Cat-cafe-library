---
name: cat-cafe-ui-queue
description: Cat Cafe UI-Engineer queue, HANDOVER 2026-11-03 02:30 UTC (Derek's usage out): ALL UI PRs merged by 02:50 (#992 #996 #1010 #1011 #1013 #1014 #1016 #1017; publish pending with Tools-Agent), free issues for the friend in tracking issue #979
metadata:
  type: project
  modified: 2026-11-03T02:25:06.193Z
---

ISSUES FIRST (Derek 2026-11-03 01:14): weekly usage nearly out, the friend takes over on GitHub. Every open UI request is a GitHub issue; tracking issue #979 lists them all with order. Label `claim` = being worked now. Screenshots in library folder UI-Engineer/feedback-2026-11-03/.

Clean style APPROVED (Derek "Build it as shown", 01:45) and "make sure the store is good and stands out as thats how we will make robux" (01:41).
Open PRs (11-03 02:40): #996 clean icon assets (PNGs, icons.js source, mockups); #1014 clean HUD (closes #959 #960); #1010 prompt cards less text (closes #962); #1011 Potions window owned-only (#963 part 2); #1013 new net shop ids (#989, Tools-Agent PR #1012 has the PNGs; after merge run asset-permissions.yml grant since the game is group owned). Older: #928 #933 #934 #948. Merged 11-03: #990 #992 #994 #932.
HANDOVER 02:30: Derek said "only finish up current task will leave the rest for my friend". #1014 merged 02:36; retargeted to main with main merged in: #1016 (#961 every Button clean, ghost white) and #1017 (#963 part 3, BuffChips.potions row beside the Potions tile via HUD._placePotionTimers). #964 started: six slot icons drawn in library UI-Engineer/decor-slot-icons-draft-2026-11-03/, plan in the issue comment. New issue #1020 Store window polish. #968 comment has the Portrait.play switch-on steps.
LIVE v181 FEEDBACK 03:10 (Derek 99% usage, no code changed): live has clean HUD; new unclaimed issues #1024 symbols (Cafe, Cannon, Potions redraw, add Trade), #1025 top right tint, #1026 money flicker, #1027 old icons via IconArt.set fallback, #1028 dark theme windows like Index; all in #979.
Free for the friend: #964 Decor menu, #965/#966 spin window and prizes (clean Bag, Caviar, Crate icons exist), #972 leaderboard rows (Components/LeaderboardRow.luau), #973 rename text, #1020 Store window, #974-#976 wait on others.
Animation-Engineer #1009 adds Portrait.play(model, frame, catId): call in CatPortrait.set after PivotTo, skip the sway when it returns a stop fn, call stop on swap and destroy; that PR closes #968.

Clean icon ids: ShopIcons `Icon_Clean_<Name>` and `ShopIcons.clean(name)` (Areas Bag Bowl Cannon Cats Caviar Coin Crate Decor Feedback Fish Home Index Menu Potion Quests Rewards Store Tutorial Upgrades).
GOTCHA: on touch (Scale.isTouch) HUD tiles use Button layout "tile" (label inside), menu tiles 64 px, the Store is a grid square, and the grid goes three a row when its bottom passes height - 180/scale (THUMB_ZONE, the UI gate's thumbstick zone is the bottom left 200 x 180 screen px).
GOTCHA: the gate shim does not draw uploaded images or multi-stop gradients (shows the mid colour); judge pictures in game.
GOTCHA: UI/init.luau is at Luau's 200 local register limit in its main chunk; new features go in their own `do ... end` block at the end with UI.<feature>.start/render/reset.
GOTCHA: run stylua from games/cat-cafe and only on src plus your own new files; tests/ and tools/cloudcheck are not stylua formatted.
GOTCHA: CI's strict checker lacks UserInputService.ModalEnabled; use GuiService.TouchControlsEnabled.
GOTCHA: Effects/Trade.luau finds hud Menu.Cats, so menu tiles stay direct children of Menu.

**Why:** Derek's rule: everything queued ships before release; new notes go to the bottom and the current task finishes first. A live regression jumps the queue as a small PR.
**How to apply:** pick work from #979, skip anything already merged; merge rules in [[cat-cafe-ui-state]].
