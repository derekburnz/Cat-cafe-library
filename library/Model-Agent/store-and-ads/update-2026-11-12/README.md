# Update art, 2026-11-12 (Model-Agent; issues #3416 event picture, #3417 thumbnails, #3418 ads)

All 1920 x 1080, under 2 MB, made from the game's own models and Mouse Dash art. Nothing is uploaded from here.

| File | For | Words |
|---|---|---|
| `../../for-derek-2026-11-11/update-event-picture-3416.png` (in the repo: `docs/growth/store-art/2026-11-12-update/CatCafe_Event_Update_MysticPool.png`, PR #3429) | Roblox event and group post. Derek: "ok picture", 01:05 UTC | NEW UPDATE! CAT TRAITS AT THE MYSTIC POOL, NEW: MOUSE DASH |
| `out/CatCafe_Thumb_6_CatTraits.png` | game page thumbnail | NEW! CAT TRAITS!, a Mythic trait card (Cosmic Fortune) |
| `out/CatCafe_Thumb_7_MouseDash.png` | game page thumbnail | MOUSE DASH! NEW ARCADE GAME |
| `out/Ad_08_MythicTrait_v2.png` | ad draft | ROLL FOR A MYTHIC TRAIT! 1 IN 100 (the odds are on it because rolls can be paid for; the version without them was removed) |
| `out/Ad_09_MouseDash.png` | ad draft | BOP THE MICE! DON'T WAKE THE KITTEN |
| `out/Ad_10_PowerUpCats.png` | ad draft | POWER UP YOUR CATS!, a Legendary trait card (Golden Whiskers) |

Claims checked against `docs/design/cat-cafe/trait-station.md` (Mythic and Legendary traits and their names) and
`mouse-dash.md` (golden mice, napping kittens, three hearts). Cats shown are Mythicals (Balloon, Comet, King Croissant).

How: `render.py <out.png> 1920 64` (bpy venv; EV_* values pick the cat and camera, listed at the top of each shot in
this README's history below) draws the pool from the repo's rbx model files with `rbx_preview`, plus `<out>_mask.png`
for the hero's glow. `big.py` renders the arcade icons at 1024 into `big/`. `compose.py raw.png out.png` makes the
event picture; `compose2.py` makes the thumbnails and ads (expects the raws beside it and `../md2/big`, or EV_BIG).
Fonts in `fonts/`: Luckiest Guy (Apache 2.0) and Lilita One (OFL), from Google Fonts.

Shots: event `EV_CAT=CatCafe_Cat_Balloon` (defaults); thumbnail `EV_CAT=CatCafe_Cat_Comet EV_CAM=1.2,-10.0,4.6
EV_LOOK=0.5,0.5,3.3 EV_SHIFT=-0.13 EV_CATK=2.0`; ad `EV_CAT=CatCafe_Cat_KingCroissant EV_CAM=-4.8,-12.5,4.8
EV_LOOK=1.6,0.5,3.9 EV_SHIFT=0.0 EV_CATK=2.0 EV_CATYAW=-14`.

## Game icon options (Derek 01:17 UTC: "generate a new icon also"; tracked on #3424)
`out/CatCafe_Icon_G_WizardCat.png` (A), `CatCafe_Icon_H_MysticPool.png` (B), `CatCafe_Icon_I_MysticPoolUpdate.png` (C, B with
an UPDATE! tag); each 512 px with a `_1024` copy. Sheet with the current icon beside them:
`../../for-derek-2026-11-11/update-icon-options-3424.png`. Made by `compose_icon.py`; A's raw is `render.py i_sage.png 1080 64`
with `EV_SQUARE=1 EV_CAM=2.0,-3.6,3.7 EV_LOOK=3.25,2.9,3.2 EV_SHIFT=0 EV_CATX=-30 EV_KEY=1300 EV_SUN=2.4`. Waiting on Derek's pick.

## Icon redraw (Derek 2026-11-12 12:22 UTC: the icon "doesn't show much right now about the trait rolling")
`out/CatCafe_Icon_J_TraitRoll.png` (1, recommended: a Mythical cat popping out of the pool under the five colour steps
with a Mythic trait card), `CatCafe_Icon_K_RollATrait.png` (2, with Sage Sorrel), `CatCafe_Icon_L_TraitCards.png` (3,
three trait cards); each 512 px with a `_1024` copy. Countdown versions of J in `countdown-trait-roll/`. Sheet:
`../../for-derek-2026-11-12/update-icon-options-v2.png`. Made by `src-icon2/icon2.py` (needs the ad kit, `ads.py`).
Nothing is uploaded without Derek's pick.
