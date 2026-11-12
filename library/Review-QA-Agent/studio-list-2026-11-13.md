# Studio sitting, Friday 2026-11-13 (one sitting, about 15 minutes)

DRAFT written 2026-11-12. The paste lines for the new switches are filled in when the Friday work is on main; the steps stay the same. Sync main with Rojo, press Play, paste lines into the command bar (View > Command Bar) with the server view selected. Say "looks good" or what is off for each number. Must be done before 20:00 UTC (3 PM Toronto) on Friday.

Setup line, paste once:

    local D = game.ServerStorage.CatCafeDebug; D:Invoke("flag","secretCats",true); D:Invoke("setFish", nil, 1000)

(The Speed Shoes switch name is added here once it exists.)

## Must pass for Friday

1. Speed Shoes, buy: open the Mystery Market. Speed Shoes is the featured item with the sale price and the base price 500 crossed out. Backpack shows 400 with no sale tag. Buy the shoes: the fish are taken once and the button turns to Owned.
2. Speed Shoes, feel: catch a cat and carry it. You are clearly faster than before. Drink a Swift Potion while carrying: faster again (the boosts stack), but always a touch slower than walking with no cat. Mint puffs trail at your heels only while you carry and move. Put the cat down: your speed is normal and the puffs stop. Get tackled while carrying: your speed is normal after the drop.
3. Speed Shoes, look: the shoes show on your character and match the picture you OK'd. They sit on the feet on a tall and a small avatar, do not sink into the floor while walking, and look right with one cat and with two in the Backpack.
4. Crate gift: three golden crates arrive once with a banner. They are on your crate shelf and open as normal. Rejoin: no second gift.
5. Secret cats: paste the three lines below one at a time. Each cat shows up in the Park with its new look, the name tag sits just over its head, and you can catch and carry it.

        game.ServerStorage.CatCafeDebug:Invoke("spawnStray", "nebula", "park")
        game.ServerStorage.CatCafeDebug:Invoke("spawnStray", "glitch", "park")
        game.ServerStorage.CatCafeDebug:Invoke("spawnStray", "cafe_ghost", "park")

5b. Secret cat glow: each Secret cat in step 5 has its special glow in the Park, the glow does not show through walls, and it stays on while you carry the cat and after you check it in at the cafe.

5c. Secret cat roaming: a wild Secret cat moves fast around a small patch and stays inside its area. From another area you get one banner and one chat line "A Secret cat is roaming the Park!". The catch is clearly harder than a Mythical (8 circles).

## Nice to see

6. Carry a Secret cat to the cafe and check it in: it sits and works like any cat and its props stay on.
7. Party: the 2x money tag shows on the HUD and tips count double.
8. What's New board: the Friday rows are at the top.
9. Secret cats banner (if it is wired): three black cat shapes with a "?" on each, no colours or names. Tapping the banner on the shapes closes it.

## Not in this sitting

- The restart, the 3 minute gift timer and the live switches: these run on the live game at 22:00 UTC.
