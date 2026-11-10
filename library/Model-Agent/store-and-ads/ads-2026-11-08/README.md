# Ad renders, 2026-11-08 (Model-Agent, for the #2422 ad set)

Derek2 asked (2026-11-08) for the stuck-cats placeholder in slot 7 to become the 1 IN 5,000+ render, and for the
waiter cat to read clearly instead of looking like food on its head.

| File | Slot | What changed |
|---|---|---|
| `Ad_07_RainbowMythical.png` | 7, replaces `Ad_07_RescueCats.png` | Set 3 K's layout and purple rays. Wisp (the Woods Mythical, the one with the horn) wears the F99 rainbow coat (six bands, glow, rainbow rim), mid-pounce. Text: "1 IN 5,000+" in the coat's hues, "RAINBOW MYTHICAL!", and the stacked CATCH A CAT CAFE logo. The claim: every area's wild odds give Mythical 1.2% (Catalog areas, #1452) and `RainbowChanceNet` is 1.5%, so a net stray is a rainbow Mythical about 1 in 5,556. |
| `Ad_01_CatsAtWork.png` | 1, replaces the current one | The same set 2 G cafe, re-rendered with the waiter on its work body holding the tray out in its paw, with a slice of cake and a cup on it (poses `work_waiter`, the way a waiter stands at work in the game). The cat is bigger and turned toward the seated customer. Same CATCH A CAT CAFE title, tagline and the two labels, with the waiter arrow now on the tray. |

`before_after.jpg` shows old and new for both. `ads-phone-size-2.png` shows them at 200 px wide. Both are 1920 x 1080 and under 2 MB.

Made with `render_ads.py` (Blender, it builds on Tools-Agent's `store-render-scripts/store/render_store3.py` chain:
copy both files next to those scripts, then run `render_ads.py myth` and `render_ads.py orders2` with the W_* values
in the README history: W_LOC=-1.5,-3.4 W_ROT=-55 W_SCALE=1.3 W_CAM=-1.0,-12.6,2.6 W_LOOK=-0.9,0.0,1.85) and
`compose_ads.py` (Pillow; LuckiestGuy, LilitaOne and Fredoka Bold from Google Fonts, OFL, in `../fonts`).
Nothing is uploaded.

## Second round (Derek2, 2026-11-08 15:03)

| File | Slot | What changed |
|---|---|---|
| `Ad_01_CatsAtWork_raw.png` | 1, no text | Derek2: "hold it on their head its cute". The F90 walking waiter (Ginger) carries the tray on its head, the way waiters walk in the game. It's bigger and walks at the seated customer, and the camera is higher, so the tray top, the Rainbow Cake slice and the cup all show. `Ad_01_CatsAtWork.png` (the tray in its paw) is superseded. Monetization-Agent adds the labels. |
| `Ad_05_DecorateCafe.png` and `_raw.png` | 5 | Derek2: the decor "on their own in boxes it looks weird". One cafe room with crate decor from the Catalog: Cat Tree Tower, Blossom Tree, Retro Jukebox, Ice Cream Counter, Hanging Plants, Potted Lemon Tree, Bathtub Sofa, Mushroom Lamp, Cosy Knit Cushion and Duck Fountain, plus the shop's Neon Sign and Rug. Cats lounge (Ragdoll in the tub, Blossom on the cushion, Snow on the rug) and a customer sits at a table. The texted one has "DECORATE YOUR CAFE!", "Make it cozy. Make it yours." and the stacked logo on the plain wall. |

`before_after_2.jpg` shows both against the current set. Renders: `render_ads.py decor` (D_CAM=0,-19.5,5.6 D_LOOK=0,0,3.0) and
`render_ads.py orders3` (W_LOC=-1.1,-3.6 W_ROT=-50 W_SCALE=1.35 W_CAM=-1.0,-12.6,4.6 W_LOOK=-0.9,0.0,1.9).

## Rule: big hero subject (Derek2, 2026-11-08)
Ads and thumbnails show tiny in the Roblox feed and tinier on phone. Make the key subject (the cat or character, the headline number) big and fill the frame, and check each picture at phone-tile size (about 150 px wide) before handing it over. His example: scaling up only the character took a thumbnail from about 5.2k to 7.5k plays.
