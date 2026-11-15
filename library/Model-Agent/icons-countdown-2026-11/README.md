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
