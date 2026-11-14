# Two ad drafts for the next campaign (Model-Agent, 2026-11-14)

Asked by Growth-Agent, in the style of the two best sellers (Ad_F20 SHHH! and Ad_F25 CAT SPA DAY): one subject, one
clear moment that shows what the game is, short words. Drafts only: nothing is uploaded from here, and the campaign is
Derek's to set.

| File | Words | What it shows | Claim check |
|---|---|---|---|
| Ad_G01_Gotcha_1920x1080.png, _1200x1200.png | GOTCHA! / CATCH EVERY CAT | Tabby (an Alley cat) under the starter net | catching cats with the net is the core loop |
| Ad_G02_OrderUp_1920x1080.png, _1200x1200.png | ORDER UP! / RUN YOUR OWN CAT CAFE | Blossom in its work pose bringing a plate to a seated customer | cats serve customers in the player's cafe |

No Secret cats, no odds, no prices, and the word "free" is not used. `both-ads-check.png` shows all four small.

Sources: `src/ads14.py` (layout; imports `ads.py` and `cut.py` from `../store-and-ads/ads-women-2026-11-12/src/`, with
FA_EV and EV_FONTS pointing at `../store-and-ads/update-2026-11-12`). Cut-outs:

    cut.py cut/net_cat.png 1200 "CatCafe_Cat_Tabby@0,0,0,0,1;CatCafe_Item_Net_L1@3.13,-3.73,0.45,220,1.25,0,180"
    CUT_W=1.5 CUT_EL=10 cut.py cut/serve.png 1100 "CatCafe_Furniture_TableRound@0,0,0;CatCafe_NPC_Customer_B_Sit@2.8,0.4,0,-35;CatCafe_Cat_Blossom_Work@-2.7,-0.8,0,15,1.9"

## Six more (2026-11-14, for the 10 ad packs)

Ad_G03_PetMe, Ad_G04_SecretCatPastel (a plain sitting cat as a dark shape with glowing eyes, no real secret cat's
colours or parts), Ad_G05_TameMe, Ad_G06_RescueMeBlue, Ad_G07_Wheee, Ad_G08_Dash, each 1920x1080 and 1200x1200.
All twelve on one sheet: six-new-ads-check.png. Made by src/ads14b.py; cut-outs by src/cut2.py (cut.py that can
hide parts by name, used for the closed eyes on Pet Me).
