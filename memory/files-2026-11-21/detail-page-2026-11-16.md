---
name: detail-page-2026-11-16
description: 5 Experience Detail Page drafts (Derek ask 21:30 UTC Nov 16), themes, folder, rebuild, rules; waits on his OK
metadata:
  type: project
---

Derek 2026-11-16 21:30 UTC asked for 5 Experience Detail Page pictures that show what the game is about, fun and good looking, no clickbait (bounce rate). 21:31: not in the 3 NEW WORLDS style and no worlds picture; do not repeat his current ones (3 New Worlds, Catch Rare Cats, Your Cafe, Mythic Traits, Cat Spa Day).

Drafts by Model-Agent, 1920x1080, in /mnt/project-files/Model-Agent/detail-page-2026-11-16/drafts/ (sheet DRAFT_SHEET_detail_page_5.jpg): D1 How to play (add food, a cat comes, catch it, real bacon with net), D2 Collect 110+ cats (Cat Index), D3 Cannon Blast Off (cannon to new areas, real bacon flying; replaced Fuse Your Cats, which Derek removed 21:52 UTC), D4 Cat Arcade (Mouse Dash art, bop the mice, daily prizes), D5 Secret cats (three shown, two dark shapes, "can you find them all?").

Rebuild: src/detail17.py with the home-thumbs kit (ads.py, kit17.py, cut.py, cut-outs in src/dp and the kit's cut17), same env as [[home-thumbs-2026-11-17]]. Every claim on a picture was checked against the code (Fusion.luau, Arcade.luau, LiveFlags fusion and secretAreas on). Nothing uploaded until Derek OKs; Growth uploads.

Update 21:58 UTC Nov 16: Derek said the cannon one does not show gameplay and named the 5 themes himself: putting decor in the cafe, the new areas, collecting cats, catching cats, cats as waiters bringing food to customers. Current drafts (same folder, first set in drafts/old-first-set): 1_DecorateYourCafe, 2_ExploreNewAreas (three gates in one view, not the panel style), 3_Collect110Cats, 4_CatchCats (fill the bowl, catch the cat), 5_CatsServeFood (Work cat models with trays, customer NPC models). Fusion, arcade, secrets and cannon pictures are dropped. Lesson: Detail Page pictures must show core gameplay, not side features.

Update 22:06 UTC Nov 16 (Derek): decorate must show real decor inside the actual cafe; serve food must use the rich customer tipping a coin, one cat making food on the counter and one carrying a dish on its head (tray on the head is how CafeOrders shows a waiter), never the standing greeter (_Work) cat models. Done as two cut.py 3D scenes: s_decor (CatCafe_Plot_Cafe_Lilac + CatCafe_Plot_Interior cut away with CUT_BOX=-45,45,-4,35,-5,13 and CUT_HIDE=Roof,Awning,Garden,Path,SignBoard,Chimney,Fireflies,Flowers, decor at scale 1.5 to 1.7) and s_serve (Counter, EspressoMachine_L3 on top at z 4.2, a cat on the counter, Excalipurr at scale 2 with Menu_Tray and RainbowCake on its head, NPC_Customer_Rich_Sit at a TableRound). Cafe interior is x +-22, y +-17 studs; cats are about 1 stud wide, so scale them up for pictures.

Update 22:14 UTC Nov 16 (Derek): the cut-away room read as "3 floating walls with random stuff"; he wants a real cafe wall with cat bed, cat tree, jukebox, and for serve food ONE customer, a warm close-up interior like his old ad, no text, cooler cats. Fix that worked: src/inroom.py puts the camera INSIDE the real cafe (Cafe_Lilac + Plot_Interior, roof hidden, an orange floor plane, warm lights; keep the camera inside y > -15, the front wall is at y -17). Decorate: IN_CAM=1.5,-7.5,4.4 IN_TGT=1.5,14,3.9 IN_LENS=22; serve: IN_CAM=0,-14.5,6.4 IN_TGT=0,3,3.6 IN_LENS=23 (specs in the thread log; renders dp/in_decor.png, dp/in_serve.png). Serve food has no text, only drawn coins. Lesson: store pictures of the cafe are shot from inside the room, never as a cut-away or cut-outs on a flat background.

Update 22:47 UTC Nov 16: Derek approved the other four Detail Page pictures ("the rest are good"). Serve Food asks: coin flip much better looking, and a cat whose shape shows the plate on its head. Done: inroom.py IN_COINS builds real 3D gold cat coins (disc, rim, cat face) in an arc from the rich customer; waiter is now the flat-headed green Eclipse cat at scale 2.3 with Menu_Tray at z 3.66 scale 2.5 and RainbowCake on it (spec saved in src/dp/serve_spec.txt). Flat-headed cool cats good for carrying: Eclipse, Aurora, DragonKnight; crowns, hats and antlers (Excalipurr, Comet, Moonstag) hide the plate.

## Update 23:10 UTC Nov 16
- Derek approved the final 5 at 23:01 UTC ("upload all 5 ... and remove old ones after"). Files in game repo main under docs/growth/store-art/2026-11-16-detail-page/ (PR #4983 merged).
- store-media.yml `thumbnails` FAILS for the English gallery: Roblox HTTP 400 "You can't update translations for source language". The en Detail Page gallery only changes in Creator Hub (Store presence, Thumbnails), and the Chrome session cannot pick local files, so Derek uploads by hand. `list` still works for reading back.
- Gallery before the change: preview video plus images 83253369965768 and 104695914032901 (old ones to delete; keep the video).
- Waiting on Derek's hand upload; then run store-media `list` to confirm.
