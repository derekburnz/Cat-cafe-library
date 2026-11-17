# Countdown game icons with the hourglass badge (Derek's standing process, 2026-11-14)

Asked by Growth-Agent (run sheet: Growth-Agent/copy-2026-11-14/update-run-sheet.md). Each file is 512 x 512 with a _1024 twin; sheet.png and check_150.png in each folder show the set. Swapped by hand on the game page, each swap is moderated.

| Folder | Files |
|---|---|
| outfit-packs-2026-11-14 | CatCafe_GameIcon_OutfitPacks_1H, _Now (same look as the 24H icon now on, for-derek-2026-11-13/thumbs-v2/CatCafe_Icon5_FourOutfits_24H) |
| 3-new-worlds-2026-11-15 | CatCafe_GameIcon_3NewWorlds_Tomorrow, _12H, _6H, _3H, _1H, _30Min, _Now, and _Plain for after |
| devices-2026-11-18 | CatCafe_GameIcon_Devices_24H, _12H, _6H, _3H, _1H, _30Min, _Now |
| secrets-2026-11-21 | CatCafe_GameIcon_10SecretCats_24H, _12H, _6H, _3H, _1H, _30Min, _Now (on the teaser icon) |
| rift-run (Tue Nov 17) | CatCafe_GameIcon_RiftRun_24H, _12H, _6H, _3H, _1H, _30Min, _Now, _Plain |

Rebuild: src/cd.py (needs the ad toolkit modules ads.py, icon24.py, icon24four.py and their cut-outs beside it; `python3 cd.py [outfits] [worlds] [devices] [secrets]`). A new update needs one base picture and one line in `__main__`.

## Dim style sets added 2026-11-15 (Derek's style since Nov 14 21:33 UTC: use these, not the badge ones)
| Folder | Files |
|---|---|
| devices-2026-11-18 | CatCafe_GameIcon_Devices_24H_Dim, _12H_Dim, _6H_Dim, _3H_Dim, _1H_Dim, _30Min_Dim, _Now_Dim (sheet_dim.png) |
| secrets-2026-11-21 | CatCafe_GameIcon_10SecretCats_24H_Dim, _12H_Dim, _6H_Dim, _3H_Dim, _1H_Dim, _30Min_Dim, _Now_Dim (sheet_dim.png; teaser icon, only the three allowed cats in colour) |

Rebuild: `python3 cd.py devices_dim secrets_dim`.

## Harvest Hollow (Wed Nov 25), made 2026-11-15
`harvest-hollow-2026-11-25/`: dim style set, seven steps (24H, 12H, 6H, 3H, 1H, 30 MIN, NOW), each as 512 and `_1024`; `sheet_dim.png` shows all seven. Base picture `Model-Agent/harvest-week-2026-11-25/CatCafe_Event_HarvestHollow_1200x1200.png`. Remake with `python3 src/cd.py harvest_dim`.

Note 2026-11-15: the secrets-2026-11-21 folder keeps its old name, but the 10 Secret Cats update goes out Mon Nov 16 03:30 UTC (Sun 10:30 PM ET). Its hourglass steps run from Nov 15 03:30 UTC and stay on for 1 hour after.

## 3 New Worlds, small corner hourglass (2026-11-15 15:20 UTC)
Derek 15:15 UTC Nov 15: the icon shows the 3 New Worlds picture at full brightness, with only a little hourglass and
the hours in the top right corner (no dim, no shadow background). Files in `3-new-worlds-2026-11-15/small/`:
`CatCafe_GameIcon_3NewWorlds_<6H|3H|1H|30Min|Now>_Small.png` (512) and `_Small_1024.png`, `sheet_small.png`.
Made by `src/small.py <out dir> TR` (self-contained: the plain icon plus the chip). The `_Dim` set is superseded for
this update. After the update goes live the icon is `CatCafe_GameIcon_3NewWorlds_Plain`.
