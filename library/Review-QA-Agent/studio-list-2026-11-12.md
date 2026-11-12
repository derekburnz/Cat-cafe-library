# Studio sitting, Thursday 2026-11-12 (one sitting, about 20 minutes)

Everything here is on main (141c1e7e or later). Sync main with Rojo, press Play, then paste lines into the command bar (View > Command Bar) with the server view selected. Say "looks good" or what is off for each number. Must be done before 20:00 UTC (3 PM Toronto) for the launch.

Setup line, paste once:

    local D = game.ServerStorage.CatCafeDebug; D:Invoke("flag","arcade",true); D:Invoke("flag","mouseDash",true); D:Invoke("flag","circleStreak",false); D:Invoke("flag","traits",true); D:Invoke("setFish", nil, 300)

## Launch features (must pass)

1. Town Square: fly in on the cannon. Stations sit in four corners with clear space, every one faces the cannon, nothing overlaps. Landing does not move the camera.
2. Circles: step on the circle in front of three stations (Spin Wheel, Day Cart, Codes Cat). Each opens or claims by itself, one station only, and the circle is clearly bigger than before.
3. Arcade: the cabinet is there and opens Mouse Dash, not Circle Streak. Play one run. The score, the daily prize row and the leaderboard all update.
4. Mystic Pool: walk to the pool station, open it, roll a trait on a cat. The golden fish price is taken once and the cat shows the trait.
5. Money bag: paste `game.ServerStorage.CatCafeDebug:Invoke("richTip", nil, 60)`. A rich customer comes and leaves a bag, picking it up pays once.
5b. Rare Cats chat tab (added 12:45 UTC, you turned it on for launch; needs main with #3539): paste `game.ServerStorage.CatCafeDebug:Invoke("flag","rareCatsTab",true)`, wait 5 seconds, open the chat. There are two tabs, General and Rare Cats. Then paste `game.ServerStorage.CatCafeDebug:Invoke("spawnStray", "nebula", "park")` and catch it: the line shows in both tabs. Typing in Rare Cats sends nothing. This tab has never been seen in Studio, so it is the one new launch item that needs your eyes.

## Built overnight (nice to see, not launch blockers)

6. Rummage Bin: at the Alleyway camp it stands off to the side of the entrance with a "!" over it. The bar needs 5 hits. A win shows the "You found:" card with what you got.
7. Camp stations: at each camp no bench, crate or plant stands inside a station circle.
8. Oasis Spa (Desert camp): the cat list has a Sort toggle, Rarity first by default, Level on a tap.
9. Tackle shield: a new player's shield reads 15 minutes.
10. Day Cart top shelf: paste `game.ServerStorage.CatCafeDebug:Invoke("flag","cartTier6",true)`. At Tier 6 the cart shows Honey Cream, Comet Treat, Big Lucky, Big Gold Rush and Mega Money in the billions. Below Tier 6 they show as locked rows reading "Opens at Tier 6" and cannot be bought (as built, confirmed by Gameplay-Engineer 2026-11-12 14:30 UTC).
11. Secret cats: paste `game.ServerStorage.CatCafeDebug:Invoke("flag","secretCats",true)`. Nothing to see until one spawns (1 in 100 of a Mythical), so this one is only a check that nothing breaks. Looks are in Model-Agent/for-derek-2026-11-11/secret-cats-draft-3470.png. Nebula and Glitch are being redone (your note of 12:14 UTC), so judge only that nothing breaks; the switch stays off live.

## Helper lines for steps 6 to 11

    local D = game.ServerStorage.CatCafeDebug; D:Invoke("setTier", nil, 6); D:Invoke("setCoins", nil, 50e9)
    game.ServerStorage.CatCafeDebug:Invoke("spawnStray", "nebula", "park")

The first makes the test save Tier 6 with 50B coins (for the Day Cart shelf). The second puts a Secret cat (Nebula) in the Park after `secretCats` is on; "glitch" and "cafe_ghost" work the same way.

What to look for at each step, in more detail: Design-Agent/for-derek-2026-11-12/studio-walk-checklist.md (30 short steps; its step 23 is the spawnStray line above).

## Not in this sitting

- Mystic Pool first visit cutscene (#3490): not on main, held until after launch.
- No opening cutscene on a first join (#3513, #3162): after launch, on a fresh account: you can move at once, the first tutorial card shows within 2 seconds, the camera is behind you, the ? tile replays the cutscene. Checklist in the newest comment on #3162.
- Top player join line: needs a top 10 player joining, cannot be shown in Studio alone.
