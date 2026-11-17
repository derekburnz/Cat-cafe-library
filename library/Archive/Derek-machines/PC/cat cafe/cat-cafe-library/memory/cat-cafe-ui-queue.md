---
name: cat-cafe-ui-queue
description: Cat Cafe UI-Engineer queue as of 2026-11-02 23:12 UTC: #906 live v166; F91 Front lawn tab live v168; Store window #914 live v169 (tile hidden until a pass is on sale); next F90 dish pictures, decor icons, context tutorials (all waiting on other threads)
metadata:
  type: project
  modified: 2026-11-02T23:12:00.000Z
---

Done and live through v163 (11-02): Derek's 10-28 batch, F87 to F103 UI, final name #880, money corner #887 and bowl off jump #891 (v161), sound hooks #892. Older merge details are in git history.
Derek 11-02 19:30: in-world signs keep "Cat Cafe Town"; "Catch a Cat Cafe" only where the game names itself. Crew squares and Cats search box still 33 px on phones.
LIVE v166 (21:37): #906 fewer HUD buttons (Derek 20:01/20:03). Left menu = 2-column grid of 76 px symbol tiles (Store hidden until hud:setStore(open) gets a Store window), Potions and bowl as round symbols bottom right, top right = Tutorial, Rewards (gifts + Daily list), Trade, Feedback (kept: ads list needs it), Menu (Settings + Invite list); Equip Best off the bottom row. N341 done in #914.
LIVE v168 (22:24): #909 F91 Front lawn tab and Edit lawn view (Screens/LawnTab, LawnEdit, Components/LawnLogic) with Gameplay #910 wiring. Edit lawn hides touch controls via GuiService.TouchControlsEnabled (UserInputService.ModalEnabled is missing from the strict checker's API types); the gate skips thumbs when a scene turns them off.
LIVE v169 (23:06): #914 (ui/store-window) Store window: Components/StoreLogic (+spec), Components/PassShop (GetProductInfoAsync, UserOwnsGamePassAsync, PromptGamePassPurchase called from the UI directly, Invite precedent), Screens/Store; tile shows when a pass is on sale or Workspace StoreOpen=true; UI.store.preview(prices, owned) for gate scenes HUDStore/Store/StoreOwned/StoreSoon. Main merged in 6d005479. Follow-up commits: Long Nap two short lines; HUD left grid takes 3 tiles a row on a short screen that would need 3 rows (N343); gate pictures now draw wrapped text line by line. Later cards (VIP, potions, bundle, launch strike-through) once Config ids exist.
GOTCHA: UI/init.luau is at Luau's 200 local register limit in its main chunk; a new top-level local breaks it ("Out of local registers"). New features go in their own `do ... end` block at the end with UI.<feature>.start/render/reset (like trade, lawn), and early calls cast `(UI.x :: any)`.
GOTCHA: run stylua from games/cat-cafe (its stylua.toml) and only on src plus your own new files; tests/ and tools/cloudcheck are not stylua formatted and a run reformats dozens of files.
Open ask to Derek 21:20: the phone Net button (F93) shows only in catching areas or with a stray in reach; he may want it always on.
Then, in order (all waiting on other threads):
- F90 order bubble pictures from Model-Agent's dish renders (CatCafe_Menu_<Id>) once uploaded.
- Decor icons and the Decor HUD pill picture (Model-Agent renders); context tutorials after Design-Agent's spec.

**Why:** Derek's rule: everything queued ships before release; new notes go to the bottom and the current task finishes first. A live regression jumps the queue as a small PR.
**How to apply:** skip anything already live (check main and the live version); merge rules in [[cat-cafe-ui-state]].
