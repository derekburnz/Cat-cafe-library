---
name: model-agent-christmas-and-page-thumbs-2026-11-18
description: Model-Agent Nov 18: Christmas Snowglobe Village dates (cats Nov 20, teaser Nov 21, village Nov 24, launch Dec 1) and #5285 page thumbnails A/B folder
metadata:
  type: project
  modified: 2026-11-18T16:51:25.300Z
---
**Christmas Event (Derek confirmed via Design, 16:49 UTC Nov 18):** it starts Tue Dec 1 at 20:00 UTC (moved up from Dec 12) and Harvest Hollow goes in the vault. The area is "Snowglobe Village": players walk into the GiantSnowGlobe in Town Square. The spec is `/mnt/project-files/Design-Agent/christmas-2026-12-12/snowglobe-village-spec.md`, with the cat table in section 4, the 8 stall items in section 5 and the cut order inside.
- Cats: gingerbread and snowball (Common), candy_cane, tinsel and jingle (Rare), mistletoe (Epic), sugar_plum (Legendary), star_topper (Mythical).
- Stall items: Santa Hat, Reindeer Antlers, Knit Beanie, Present Pile, Snowman, Gingerbread House, Stocking Wall, Little Lit Tree.
- Model-Agent dates: cats Fri Nov 20, dark-shape teaser for Growth Sat Nov 21 (for the Mon Nov 23 group post), village, portal and stall Tue Nov 24.
- Send tag names for the globe, portal, fireplace, tree lights and stall to Motion-FX directly by about Nov 23.

**#5285 page thumbnails (Growth ask, Derek's goal is bounce under 10%):** both are in `/mnt/project-files/Model-Agent/page-thumb-2026-11-18/`.
- A is one Balloon Cat mid-catch with the real bacon's net. B is the cafe full of cats.
- Both say CATCH CUTE CATS in the menu look: Fredoka One (downloaded from fonts.gstatic; github raw is 403), cream F6EBDD letters, cocoa 3A2E2A ink.
- Script `src/thumb18.py`. Run it with THUMB_OUT, MENU_FONT, FA_EV and EV_FONTS as in [[home-thumbs-2026-11-16]], plus copies of ads.py, kit17.py and home16.py and links to cut/, cut17/ and bacon-real/.
- Growth uploads. Do not show the Cat Companion (renamed follower, #5284) in these.

**Dec 1 banner (16:53 UTC Nov 18, #5287):** the date pill now reads DEC 1 TO JAN 3. In-game poster rbxassetid://75146631114839 (replaces 121570332796448; GE swaps it) and event thumbnail 140148066051669 (for Growth), both group owned. PR #5288 adds the PNGs. Library `Model-Agent/christmas-event-2026-12-01/src/poster.py` takes the date from env XMAS_DATES.

**D1 props (Design 17:02 UTC Nov 18, after the Christmas cats):** spec and mock in `/mnt/project-files/Design-Agent/d1-hooks-2026-11-18/d1-hooks-spec.md`. CatCafe_Prop_AwayJar is a glass tip jar with the coin fill as a separate part GE can scale. CatCafe_Prop_TreatBoard has 7 paper tags (Day 1 to 7), each with a stamp spot, and Day 2 shows a fish pile. CatCafe_Prop_TomorrowGift is a red present with a gold ribbon, knee high. The Sleepover Bowl is the bait bowl in soft blue with a pillow. Send the names to GE when they are done.

**Christmas cats PR #5294 (17:20 UTC Nov 18):** all 8 built, with props from props.py. Lit parts: StarTopper _Star_Glow and _Bulbs_Glow, SugarPlum _Gem_Glow and _Wings_Glow. Jingle has a _Bell piece. cats.py gained an inner_ear field. The palette is full (128 of 128), so coats reuse existing swatches. Previews are in /mnt/project-files/Model-Agent/christmas-cats-2026-11-18/. Part names were sent to Motion-FX.

**D1 props PR #5298 (Nov 18 ~17:35 UTC):** new module assets/cat-cafe/blender/d1props.py, which has its own digit glyphs (common.GLYPHS has none) and writes text right=(-1,0,0) so it reads from the front. Models: AwayJar (_Coins pivots at the floor, scale Y), TreatBoard (_Stamp1 to _Stamp7, _Glow for day 2), TomorrowGift, Item_FoodBowl_Sleepover. Its gates.md count line clashes with #5294's: merge main after #5294 lands. Names were sent to GE.

**Teaser (17:40 UTC Nov 18):** done early, in /mnt/project-files/Model-Agent/christmas-teaser-2026-11-23/ (1200x1200 and 1920x1080), sent to Growth. Not uploaded yet; I offered a group upload. src/teaser.py uses cut-outs c_*.png from home-thumbs cut.py, with paths patched to a worktree of the christmas-cats branch. Village set, portal and stall done: see [[model-agent-snowglobe-village-2026-11-18]].

**Merged and pending (18:07 UTC Nov 18):** #5294 cats and #5298 D1 props are merged. #5318 (back door follows the cafe on a grow, #5317) passed Sync's PC check and is armed, with the last UI gate running. Gotcha: main's gates.md lists CatCafe_Camp_Castle_HoardChest twice, so the count line counts unique assets. #5239 lands only with GE's #5244.
