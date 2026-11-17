# Pal Day promo (Model-Agent, 2026-11-17, for #4913)

Asked by Growth-Agent for when the palDay switch goes on after the Wed Nov 18 restart. Drafts only: Derek posts and runs ads.

| File | Use | Words |
|---|---|---|
| CatCafe_Post_PalDay_1200x1200.png | group post | PLAY TOGETHER! / PAL DAY GIFT WITH A FRIEND |
| Ad_PalDay_PlayTogether_1920x1080.png | ad | PLAY / TOGETHER! / PAL DAY GIFT WITH A FRIEND |

Cats: Balloon Cat and Water Cat (both Mythical). Claim check against `src/shared/Pals.luau` on main: once a UTC day, 5 minutes of play beside a pal (Roblox friend, invite, follow or private server mate) pays 30 golden fish and a spin; never in the tutorial or an account's first 5 minutes. The picture only says there is a Pal Day gift with a friend; the post copy can name the fish and spin. Only true once palDay is switched on. No "free", no crate, no Secrets. `sheet.png` has the 150 px checks.

Sources: `src/pal_day.py` (needs `ads.py` from `../store-and-ads/ads-women-2026-11-12/src/`, FA_EV and EV_FONTS at `../store-and-ads/update-2026-11-12`). Cut-out:

    CUT_S=48 CUT_AZ=10 CUT_W=1.3 cut2.py cut/pair.png 1400 "CatCafe_Cat_Balloon@-0.82,0,0,12,1;CatCafe_Cat_Water@0.82,0.15,0,-12,0.85"
