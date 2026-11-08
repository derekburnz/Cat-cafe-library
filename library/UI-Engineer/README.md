# UI-Engineer files

Files the UI thread is not using right now, kept here so the thread stays tidy (Derek, 2026-10-27).

- `ui-plan.md`: the Cat Cafe UI plan (chunky menus and new screens, 2026-10-27), with its HUD drawing `ui-plan-hud-layout.svg`. Rebuilt word for word at 22:15 from the thread's session log after the original Claude Doc was deleted; names in it predate the Index and Gold renames. The repo's `docs/design/cat-cafe/ui-contract.md` is the record of what is built.
- `icons-before-after.png`: the new icon set beside the emoji it replaces (2026-10-27 23:07, for Derek's look), and `icon-sheet-preview.png`, the whole 4 x 4 sheet on a grey background. The sheet itself and its sources live in the repo at `assets/cat-cafe/ui/icons/`.
- `cat-hover-card-preview.png`: a mockup of the F75 cat hover card (your working cat, your resting cat at the top level, another player's cat), 2026-10-27 23:47, PR #386.
- `cat-hover-card-head-preview.png`: the hover card with the cat's head picture on the left and no stars (Derek: "do a pic of the cats head instead and no stars needed"), 2026-10-27 23:58, PR #389. Heads are cropped from the model view renders.
- `tackle-bar-before-after.png`: the old round Tackle button beside the slim recharge bar that replaces it (ready, recharging, grey while down), 2026-10-27 23:31, PR #382.
- `buttons-before-after.png` and `UI_ButtonTiles.png`: the button restyle comparison and the tile texture from earlier on 2026-10-27.
- `hud-declutter-note.md` and `hud-before-after.png`: the lighter HUD research note and mockup for Derek's 00:52 ask (no boxes behind the counters, the clock and the goal; the tier pill merged into the goal), 2026-10-28 02:10, waiting for his yes before any PR.
- `cannon-ui-preview.png` (source `cannon-ui-preview.html`, pictures inlined): mockup of the F84 Cat Cannon UI (spec PR #559/#560): the picker by day, at dusk and at night (only opened areas, card line "7/10 cats", no coins per Derek 13:55), the Woods camp cannon, the name card in the clouds, a five-frame strip of the flight (1.4 to 2.8 s, cloud timing from VFX-Agent) and the HUD pieces. Updated 2026-10-28 14:05. Not built; waiting on Derek's yes for the cannon.
- `area-pictures/`: 512 x 256 card pictures (Area_alley, Area_park, Area_neighbourhood, Area_woods, Area_sewer, Area_town) cut from Model-Agent's renders (the back alley lane at dusk with a pink wash, bandstand, Corner Shop, Great Oak, Sewer sign, Town Square from above), for the cannon picker and its name card. Five uploaded by Tools-Agent at 14:13 (ids in Theme.areaPictures); Area_alley added 14:18. Town Square needs a new shot once the cannon replaces the fountain.
- `ui-tools-research-2026-11-01.md`: Derek's 10-30 ask, UI skill packs and tools like the Blender kit: roblox-gui (roblox-brain) and roblox-ui-genre-studs (JoCoding) recommended, plus a proposed UI check gate in the cloud runner; what was skipped and why.
- `ui-gate-2026-11-01/`: the first UI gate report (PR #635): `index.html` with a picture of the HUD and all 18 windows at desktop, laptop and phone sizes, each finding boxed (orange: accepted in the baseline, blue: warning), `report.md` with the list, and two PNGs: `phone-HUD.png` (small phone tiles, the Cats tile over the money counter, the bait bowl card under the jump button) and `desktop-Decor.png` (the 31 px chips Derek called squished). Pictures from asset ids show as tinted boxes.
- `reference-screenshots/`: Derek's 24 UI reference screenshots from 2026-10-27 (other simulator games' menus, inventory, upgrades, shops, rewards, settings). Copies in upload order; the originals stay in `uploads/hearth/`, where other threads may read them. The UI plan (`ui-plan.md`) maps each idea to a Cat Cafe version.

| Copy | Original upload id |
|---|---|
| ui-reference-01.png | f267a1ea-0d11-47ee-ad77-6d4e33442c04 |
| ui-reference-02.png | 17d40dbe-acb1-4697-9c41-739cc7656343 |
| ui-reference-03.png | a2a05065-9141-49e0-8018-f44c5bc83305 |
| ui-reference-04.png | 4100fd1f-9444-44fc-9392-b6365784475e |
| ui-reference-05.png | 7a41f835-d7ba-4ace-a12b-649afa7d9cfc |
| ui-reference-06.png | b364492f-33cd-4394-8144-575b9dbe7f95 |
| ui-reference-07.png | 252cb146-5f81-43e1-9ec2-1d4e66efe8ad |
| ui-reference-08.png | 3f6750a3-ddb2-45cc-b0ba-79fa643536bc |
| ui-reference-09.png | 425298ec-0041-43a3-9939-03a5b938bd5a |
| ui-reference-10.png | 8b3aa71a-94e2-4b41-8b85-942bd39b83d5 |
| ui-reference-11.png | 9c0f0498-23cf-4806-b3d5-c27531b3e938 |
| ui-reference-12.png | a525a3bd-cacf-451c-bfc2-2ca0b31e1a5e |
| ui-reference-13.png | 4f36aa25-7853-42e6-9fa1-d4e8043629b1 |
| ui-reference-14.png | 505e0c2e-5880-4f6d-b928-d827b198d091 |
| ui-reference-15.png | 52906a1e-e4ee-476b-94f2-982307920d29 |
| ui-reference-16.png | 6bd4f32a-6472-4802-855a-8aecbd5892b9 |
| ui-reference-17.png | 0fd0ed94-9229-4df2-a8fd-97dd81818bb8 |
| ui-reference-18.png | 2ca4124d-592d-433b-9175-9a6a3e4f29c1 |
| ui-reference-19.png | 0ee7a5c9-a36b-4a96-a4e9-e754b5bee9ca |
| ui-reference-20.png | 2351a6e8-71be-4596-b073-5749f6211cc4 |
| ui-reference-21.png | 7005af5b-3419-462f-89a8-9297312173bd |
| ui-reference-22.png | edc3fe25-fcee-4da5-ab66-e4d4ede6840a |
| ui-reference-23.png | 25fe0963-949c-4e76-8d24-68ddfaa5d74c |
| ui-reference-24.png | 9c160e0c-b285-4d64-b816-ce44d50dd102 |
