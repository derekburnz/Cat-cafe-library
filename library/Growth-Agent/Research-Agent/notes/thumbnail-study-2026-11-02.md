# What trending Roblox games put on their icons and thumbnails

Research-Agent, 2026-11-02, for Tools-Agent (store art) on Derek's ask. Derek likes the current set, so this is about patterns to borrow for the next set, not a redo.

**Method.** I pulled Roblox's own charts at 14:38 UTC today (the public explore API, computer, all locations: Top Playing Now, Top Trending and Up-and-Coming) and downloaded every icon and store thumbnail of 33 games through the public thumbnails API:
- **Top played (12):** Steal An Egg, Brookhaven, Murder Mystery 2, Blox Fruits, Adopt Me, 99 Nights, Rivals, Break and Steal an Egg, Steal a Brainrot, Fisch, Dress To Impress, Fish It.
- **New and trending (12):** all made in the last 7 weeks. DONT SPLASH, Throw Food For Animals, +1 Spider Arm, Bug Evolution, Ragdoll Playground, Criminal Simulator, Say Cheese, Fake an Egg, Clean the Moon, The Hollow, Backseat Rally, Make a Cartoon.
- **Pet, garden and cozy neighbours (9):** Grow a Garden, Steal A Pet And Ride It, Climb For Animals Eggs, Pet Simulator 99, Animal Hospital, Durian Garden, Dreamville, Cat Battles, Cook the Chicken.

Sheets are in `thumbnail-study-2026-11-02/` (numbered 1 to 9). The raw numbers are in `games.csv`.

## What they share

1. **One big hero doing the game's verb.** Nearly every new game's icon and first thumbnail is a single moment of the core action: throwing food at a beast, smashing an egg, mopping the moon, fleeing a monster in a pool. The hero is close to the camera and fills 40 to 70% of the frame height. Usually it is a Roblox avatar standing in for the player, with an exaggerated face: shocked, gritted teeth or a grin.
2. **A creature or payoff opposite the hero.** The player sits on the left, and the rare animal, egg, pet or boss sits on the right. Motion connects them: a throw arc, an arrow or speed lines.
3. **One number or rarity word, very big.** Collect and tycoon games put an income figure or rarity in the top third, in gold or rainbow gradient text with a thick dark outline:
   - Steal An Egg: "$89,121Sp/s"
   - Fake an Egg: "Mythical $924,895,284/s"
   - Throw Food For Animals: "1 in 999B"
   - Steal A Pet: "DIVINE 1 in 12,000,000,000"
   - Grow a Garden: "$95,643,734,647"

   This is the strongest pattern in our genre.
4. **Little or no title text.** Roblox prints the game's name under every tile, so new games mostly leave it off the art. Only the big brands stamp a logo (Adopt Me, Brookhaven, Blox Fruits), plus Criminal Simulator and The Hollow. Any words are 1 to 3 at most: "YOU!", "NOW!", "NEWS", "MUTATES OFFLINE", "GROWS OFFLINE".
5. **Explainer marks.** "YOU!" with a red curved arrow at the player, "YOUR PET" at the pet, red "!!" next to danger, "Zzz" on a sleeping target and a black silhouette with "?" for something not unlocked yet.
6. **Flat, saturated backgrounds.** Sky blue, grass green, purple or candy pink, with almost no clutter. Warm characters sit on cool backgrounds, with dark outlines or rim light. Horror games invert this: near-black with one red or glowing subject.
7. **Each image in a set is the same formula with a different rare thing.** The full sets (sheet 7) repeat "player plus creature plus number", swapping in a new creature or rarity each time, so the set reads as "collect them all". The first image always shows the core loop.
8. **Set size.** New games run 3 to 7 images (median 4). Top played games run 3 to 10 (median about 7). Pet, garden and cozy games run 1 to 10 (median 5). Nobody uses video.
9. **They change with events.** Two days after Halloween, 13 of the 33 names still carry a pumpkin or Halloween tag, and many icons wear Halloween art or a shared red "The Hollow" event frame. Live boosts show as a corner badge ("1.2x" on Adopt Me, "1.5x" on Steal An Egg).
10. **Names carry tags.** 27 of 33 names have a bracket tag or an emoji: "[🎃]", "[UPD 21]", "[ALPHA]", "[x2 🏆]", "🐟". The tag changes with each update.

## How our set compares

Sheet 8 shows six trending thumbnails and our five at phone size (200 px wide). Sheet 9 shows ours at full size.

**Already working:**
- **A consistent style.** The cute voxel cats look like one game.
- **Readable titles.** "CAT CAFE" is readable even at phone size.
- **Bright pictures.** Rainbow Cats (F) and Cat Cannon (H) have the bright, saturated backgrounds the trending games use.
- **A clear icon.** One big cat face on a clean background follows the icon pattern.
- **A good count.** Five images is right for a new game.

**Gaps at phone size:**
- **The second lines can't be read.** "Catch strays. Run your cafe.", "EARN x3 MONEY", "Your cats take the orders!", "Fly the Cat Cannon!" and "More rare cats" all fail at 200 px.
- **The cats are small.** In G, H and I they fill about a quarter to a third of the frame height, against 40 to 70% for the trending heroes.
- **Nothing is mid-action.** The cats pose. None is caught in the middle of a catch, a throw or a flight.
- **Warm on warm.** G (cats serve) and the 10-27 thumbnail put orange cats on beige and peach, which turns to mush when small.
- **No number and no rarity word,** the clearest signal in our genre.
- **The title repeats on every image.** "CAT CAFE" takes the space where the hook would go, and the game's name already sits under the tile.

## Takeaways for the next set

1. **Hero size.** One cat fills 40 to 60% of the image height, close to the camera, with at most 3 characters. Check every image at 200 px wide before uploading.
2. **Freeze the verb.** Show a stray mid-leap into the net, a fish tossed in an arc to a stray, a cat mid-flight out of the cannon with speed lines or the barista mid-pour.
3. **One big hook, in the top third.** Pick one: a real income number ("$12,500/s"), a rarity ("MYTHIC" or "SECRET") or real odds ("1 in 10,000"). Use gold or rainbow gradient with a thick dark outline, at a cap height of at least 12% of the image (about 130 px on 1080). Use only values the game really has: Roblox's rules and our young audience rule both require that.
4. **Titles.** Keep "CAT CAFE" on the first image only, or as a small corner logo. Cut sentence taglines, or make them 2 to 3 words at a cap height of at least 8% (about 90 px).
5. **Explainer marks.** A "?" black silhouette of an unfound cat fits the game exactly, since the Index uses black silhouettes. Also "!!" for a rare stray and an arrow at the thing to collect.
6. **Contrast.** Put warm cats on cool, flat backgrounds (sky blue, mint, purple) and give characters and text a dark outline or rim light. Avoid beige behind orange.
7. **One formula across the set.** Image 1 is the core loop (catch a stray, it works in your cafe, money). Images 2 to 5 each show one different rare cat with its rarity or number.
8. **Seasonal refresh.** Do a winter or holiday version of the icon and image 1 for December. When a real boost runs, add a corner badge such as "2x MONEY" in the top right.
9. **An icon badge idea.** Two trending games sell offline progress on the icon ("MUTATES OFFLINE", "GROWS OFFLINE"). Cat Cafe earns while you're away, so an "EARNS OFFLINE" badge would be true and on trend.
10. **The name.** When the final name is picked, plan an emoji and a short update tag (for example "[UPD 1]"), and change the tag with each update.

**One call for Derek.** The strongest pattern is a player avatar with a big reaction, and his standing rule is no placeholder Roblox characters in renders. Two ways to get the effect anyway:
- **A cat in the player's role,** with the exaggerated face and the action (the W mouth wide open, sparkle eyes).
- **A player figure in our own voxel style,** drawn by Model-Agent rather than a stock Roblox avatar.

Either works with the takeaways above.

## Sources

- Roblox charts (explore API `get-sorts`, top-trending, up-and-coming, top-playing-now), pulled 2026-11-02 14:38 UTC
- Roblox thumbnails API (`v1/games/icons`, `v1/games/multiget/thumbnails`) and games API (`v1/games`) for the same 33 universes
- Our set: Tools-Agent's `CatCafe_Thumbnail_Titled.png` (10-27) and `store-pictures-2026-11-02/` (also in the repo at `docs/growth/store-art/2026-11-02/`)
