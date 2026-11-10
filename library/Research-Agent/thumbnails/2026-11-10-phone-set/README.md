# Phone-first thumbnails (#2917): research and the proposed set

Research-Agent, 2026-11-10, on Derek2's ask: "swap the game thumbnails to new pictures made to fit phone players view so make the objects really big and easy to see and do research on what does well and does well in ads".

## The answer
- Swap all 5 live thumbnails for the 5 below.
- Turn on personalization (Creator Hub > Places > Thumbnails > Home Page tab, once 2 or more are switched on). Roblox then shows each player the one that works best for them.
- Leave the set alone for at least 7 days before judging it.

Previews:
- `preview-live-vs-new-phone-size.png` compares the live set with the new one at phone size and at 150 px.
- The 5 upload files are `CatCafe_Thumb_1` to `_5` (1920x1080, all under 1 MB).

| # | File | Hook | Why it's in |
|---|---|---|---|
| 1 | CatCafe_Thumb_1_RarityOdds.png | 1 IN 77,777, Rainbow Mythical | Rarity was our best ad hook (2.0% CTR, campaign 1). It replaces the out-of-date "1 IN 200". |
| 2 | CatCafe_Thumb_2_NewCats.png | 20 NEW CATS, Desert Sphinx, NEW! badge | New content. It is true since v462 and v475. |
| 3 | CatCafe_Thumb_3_SecretCat.png | FIND IT!, a black silhouette with "?" | The mystery hook. It matches the Index silhouettes (Steal a Superpower and Steal An Egg do the same). |
| 4 | CatCafe_Thumb_4_CafeMoney.png | +$67,420, Ruins Mythical with coins | The money number, the strongest pattern in tycoons. It replaces "+$6,075/s", which didn't match its cat. |
| 5 | CatCafe_Thumb_5_Makeover.png | MAKEOVER!, before and after | Tonight's update. Swap it for a catch-action shot when that is ready (see below). |

## What does well (charts read 2026-11-10 01:55 UTC, phone)
`research-trending-collect-games-phone-size.png` shows the first thumbnail of 15 top pet, collect and simulator games next to ours, at 300 px. Throw Food For Animals, Net a Fish, Steal An Egg, Break and Steal an Egg, Steal a Brainrot, Fish It, Pet Simulator 99, Grow a Garden, Steal A Pet And Ride It, Collect All Pets and others all follow the same rules:

1. **The hero fills 60 to 90% of the frame height**, close to the camera, with at most 3 things in the picture. At 150 px you can still tell what the creature is.
2. **One number or rarity line in the top third:** "$89,121Sp/s", "$997,151,167/s", "1 IN 200", "$999,999,999B". It is gold, rainbow or white, with a thick dark outline.
3. **Flat, saturated, cool backgrounds** (sky blue, purple) behind a warm or bright subject. There is almost no scenery.
4. **The core verb is shown.** The first image of most of the top games has a player avatar mid-action toward the creature: throwing, netting, lifting, fishing. Red "!!" and "YOU!" arrows explain it.
5. **No title text.** Roblox prints the name under the tile.

Our live set breaks rules 1 and 3 in 4 of 5 images: small cats in full scenes, warm on warm in the Cafe shot, and Blast Off has no cat. The new set follows rules 1 to 3 and 5. **What's still missing is rule 4.** Only image 1 shows the player, and they're small.

## What does well in our ads
- **Campaign 1** (78,010 impressions, 1,306 clicks, CTR by ad, best-guess names): 1 in 5,000+ Rainbow Mythical 2.0%, Mythical! 1.9%, +$6,075/s 1.9%, Logo cat 1.6%, Barista 1.6%, 50 cats grid 1.5%, Decorate 1.5%, Earn offline 1.4%, Golden cats 1.4%, Rainbow purple 1.2%.
- **So:** rarity and money hooks with one big cat beat the cozy and cafe scenes by about a third. The new set leads with rarity and money for that reason.
- **Campaign 2** is the same 5 images plus Backpack, and has been serving since Nov 9 22:00 UTC. Its first read by ad name comes about Nov 10 22:00 UTC. If one image beats 2.0% there, it goes first, and the weakest gets swapped out.

## Next
1. Derek approves, then uploads the 5 and turns on personalization. Derek uploads them himself.
2. **A core-loop catch shot** for rule 4. Model-Agent renders the player swinging the net at a big Mythical mid-leap, with "CATCH IT!" and "!!", the cat at 70% of the height and the player at 50%, on a sky-blue background. It replaces image 5 once the makeover news is old (about 1 week).
3. Read qualified play-through weekly against the genre bar (50th percentile 1.19, 90th 2.12). Home and Search bring 0 players today.

## Rules for any future thumbnail
- A Legendary or Mythical cat is the hero, filling at least 60% of the height.
- Use 1 to 3 words, readable at 150 px.
- Keep the background flat and cool.
- Only true numbers.
- Check it at 150 px and in grayscale before uploading.

## Final set (2026-11-10 02:55 UTC, after Derek2's review)
Derek2 said the first set looked the same ("all the backgrounds just swapping the cat"). He asked for a mix of catching, several cool cats, a backpack shot and a cafe flex, and to keep the 1 IN 200 ("the 1/200 is fine").

The final 5 are in `upload/`, with the steps in `upload/HOW-TO-UPLOAD.md`. Each has its own real location, and Model-Agent rendered 2 to 5 (scripts in library/Model-Agent/thumbs-2917):

| # | File | Where | Hook |
|---|---|---|---|
| 1 | 1 Rainbow 1 in 200 | Park | 1 IN 200 RAINBOW CAT (the live one, kept) |
| 2 | 2 Catch it | Alleyway | CATCH IT!: the player nets Jazz Cat (Mythical) mid-leap |
| 3 | 3 Cool cats | Sunken Pyramid | 20 NEW CATS!: Sphinx, Jade Guardian, Golem, Pharaoh |
| 4 | 4 Backpack | Park | BACKPACK!: Wisp (Mythical) peeking out, close-up |
| 5 | 5 Your cafe | Cafe | YOUR CAFE!: Comet waiter with Rainbow Cake, Blossom barista, decor |

The preview is `preview-new-set-phone-size.png`. The first flat set is kept in `first-flat-set/` for ads.
