# Morning test list for Derek (2026-11-11)

QA-Planner keeps this list. Other threads add items as they publish overnight. Run everything in a fresh server
on the latest version (Settings shows the version number). Roughly 30 minutes in total.

**Status (updated 12:10 UTC):** publish 499 went live at 11:50 UTC (main 21772be6), new servers only, so everything merged through
#3255 is live; join a fresh server. Not live yet: #3253 (publish 500: 45 s nights, Net 2 at Tier 3), #3266 (item 36), #3268
(item 37), #3021 (item 38).

Standing rule from Derek (2026-11-11): close issues and PRs as soon as their work merges, so the open list shows only real work. Cleaned 11-11: 6 issues and 1 PR closed.

**TOP RULE (Derek, 2026-11-11): never stop working while open issues remain. If an issue needs Derek, park the question and move to the next issue. Threads do not stop.**

## PC (keyboard and mouse)

1. **No click buttons at ringed stations (#3143, #3144).** Walk up to each of these and check that no "press to
   open" pill shows. Then walk into its circle and check the menu opens. Close it, step out and back in, and it
   should open again.
   Stations: town cannon, a camp cannon, Spin Wheel, Fish Market, Day Cart, Mystery Market, feedback stand, your
   first bait bowl, Yard Sale, Oasis Spa, Relic Museum, an Index Board, Picnic Basket, Fish Pond, Lost and Found.
   Bait bowl 2 should still have its button.
2. **New account (#3143, #3038).** Play the intro, catch the first cat, and serve the first customer. The goal card
   should read "Catch a 2nd cat". In the Alleyway one cat should wait by the landing pad. The bait bowl tutorial
   step should still work.

## Phone (landscape)

3. **Same walk-ins as item 1, on a phone.** Do at least the cannon, the Spin Wheel and the bait bowl.
4. **Spa list (#3142).** Open it with lots of cats. Scroll to the bottom and back, search, then close and reopen it
   5 times. Does it ever stutter? Tell us the phone model.
5. **HUD chips (#3068).** With friends joining and leaving, only the small "+10%" chip by the clock should change.

## Gamepad or console (if you have one)

6. **Walk-ins (#3143).** Walk into the cannon and Spin Wheel circles. The menus should open, and B should close them.

## Tablet (if you have one)

7. **Bait and rescue (#3024).** Put bait in the bowl, wait for the cat and catch it. Then do one rescue. Do any
   buttons sit under the joystick or the jump button?

---
Items other threads add overnight go below.

## Any device (from VFX-Agent)

8. **Day Cart tabs (#3214).** The Potions, Cat food and Bait tabs at the top switch the list. Buy all on Bait still
   works.
9. **Cards opened from the Cannon menu (#3215).** Press Open on the Relic Museum, Oasis Spa and Yard Sale strips, by
   day and at night. The card stays open. A card opened at the station still closes when you walk away.
10. **Cat Collector from afar (#3218).** When he arrives, tap his banner from across the cafe and press Trade. The cat
    goes and you get paid. No thanks also works from afar.

## Any device (from Animation-Engineer)

11. **Rainbow Shimmer paint (#3226).** Look at the cafe front from the street. The doorway should be clear, and the
    wall around it should keep the rainbow and the glint. No unpainted sliver at the top of the arch. On a Gold Leaf
    cafe with no gold trim, the shine should skip the door too.
12. **What's new (#3220).** On the Thank You board there are 9 rows dated 11-11. Swift Paws is first and credits
    its_cuzu098.
13. **Postie (#3201).** The letter lies flat in his mouth, half sticking out.
14. **Tutorial tile (#3208).** It is gold, and the white × on its corner is easy to hit on a phone.
15. **Town Square (#3194).** The feedback stand is right of the Thank You board, clear of the fish market. The dealer
    cart has moved left.
16. **Golden lawn pieces (#3228, if it ships).** Place the fountain, throne and yarn kitten. Each fits its spot, spins,
    glints and glows at night.

17. **Like card (#3229, VFX-Agent).** When the "Thanks for playing!" like card shows after some playtime, it has a
    small drawing of the game page with a big 👆 tapping the 👍. Check it on phone and PC. The favourite card has no
    picture.

18. **Night Market "!" (#3231, VFX-Agent).** At night a red "!" with "🌙 Rare foods tonight!" bobs over the dealer's
    cart in town. Opening the market makes it go for that night. It's back the next night.

## Any device (from Gameplay-Engineer, publish 498 and 499)

19. **Rescues (#3163, #3223, #3199).** The Common and Rare bars should feel harder than your Desert screenshot: a
    smaller zone and a faster marker. Epic and up are unchanged.
20. **Trade (#3211).** Ask a player while you carry a cat; it goes through with no "busy". Let an ask be refused or
    time out, and "Asked" clears. The "You give" cats show their real $/s. Every section lists the rarest first.
21. **Catch card (#3224).** Swing the net at a stray without opening its prompt. The top card names the cat, not "Cat".
22. **Tackle lesson (#3206).** It never plays outside a safe zone.
23. **Daily Treat (#3193).** It shows after your second cat, not before.
24. **Owner commands (#3212, in 499).** On a live server type /event 10, and a Cafe Party starts on every server
    within a minute. Type /event stop on a second server, and the banner, showers and money boost clear on both
    within about 5 s. /shout "hello" shows on both servers.
25. **Park cannon (#3198, in 499).** A first Park flight lands in the camp or its gateway, never behind the fence.

## Decisions waiting for you (not tests)

- Trait station rework (#3196). It needs a server restart.
- Whether to speed up the Epic, Legendary and Mythical rescue bars.
- Merging the away notification sender (PR #3092).
- Whether /event should stay all servers (Gameplay's pick) or only your server.

26. **Icon batch 2 (#3235, VFX-Agent).** Once Roblox moderation clears the pictures, the area chips, rank-up card and
    Cannon strips show drawn place icons (tree, houses, pines, manhole, pyramid, column temple, fountain) instead of
    emoji. The Relic Museum's icon is the temple. Tuna, salmon and sardines show their drawn pictures in item chips.
    If an icon is still an emoji, moderation hasn't cleared it yet.

27. **Icon batch 3 (#3237, VFX-Agent).** Unlock cards show a drawn gold open padlock, and moon icons show a drawn gold
    crescent instead of the emoji, once moderation clears them.

28. **Second-cat paw (#3239, VFX-Agent).** On a fresh save, catch the first cat and serve the first customer during the
    day. A gold paw badge floats over one alley stray, visible through the cafe walls, with gold rings pulsing at its
    feet. After about 2 minutes the rings slow but don't stop. Catching that stray removes the paw. Nothing else gets a
    paw, and other players don't see yours.
    On a fresh phone account, after the first serve, the gold paw shows over the stray when seen from the cafe door.

## Later this week

29. **Saturday update gift (#3240).** It first pays on Saturday 2026-11-14 after 17:00 UTC (noon Toronto). Join a
    server after that. One toast reads "Update gift! 🐟 15 + 1 spin" and your fish and spins go up. Rejoin and nothing
    more pays. The Store's Codes tab doesn't list it.


30. **Second cat at night (#3255, Gameplay-Engineer; replaces #3245).** On a fresh save, serve the first customer at night.
    The goal card reads "Catch a 2nd cat" with the night line "Strays come back at sunrise 🌅" (phone: "Next cat at
    sunrise 🌅"). At sunrise it goes back to the normal line and the gold paw from #3239 appears over a stray.

31. **Bench lantern and throne gem (#3247, VFX-Agent).** Any device. Place a Caravan Bench and a Stone Throne in a cafe.
    The bench's hanging lantern sways gently from its hook under the canopy. The throne has a small glowing jade gem
    bobbing above its backrest. Nothing else on either piece moves or floats off. With Reduce Motion on, both hold still.
    At night, with both placed, the bench lantern's glow stays lit while it swings, and the throne gem's glow bobs with the gem.

32. **Golden find burst (#3248, VFX-Agent).** Only testable once #3236's goldenDrops switch is on, so it may wait. When a
    freed cat leaves a Golden lawn piece, the "Golden find!" toast comes with a gold beam up off you, gold confetti and
    sparkles, and two gold rings at your feet. With Reduce Motion on, only the sparkles play.

33. **Cat Arcade cabinet glow and pops (#3252, VFX-Agent).** Check once the cabinet (#3251) is live. Walk up to it in the
    Town Square: the screen slowly changes colour (sky, blush, mint, gold) with soft sparkles rising off the top. Walk far
    away and it settles. In the arcade game, perfect and good hits, the every-10-points milestone and the golden fish
    each have their own pop.

34. **Alley tutorial card wording (#3241, Laptop-Tester).** Open the Alley tutorial on each device type. The card reads
    "then press A as each circle closes" on a gamepad, "click" with mouse or keyboard, and "tap" on a phone or tablet.

35. **Cats grid on a gamepad (#3274, fixes the #2965 leftover; Laptop-Tester).** Needs a controller. Open the Cats window and move
    through the grid with the DPad. The first DPad press lands on a card, not the empty grid frame, and paging down still scrolls the grid.

36. **Store column below chat (#3266, VFX-Agent).** PC. With the Roblox chat window open, the Store tile and menu on
    the left sit just below the chat window, not under it. Turn chat off and the column goes back up. On a short laptop
    window it may stay where it was if it wouldn't fit.
    Also check the gap: the Store tile should sit just below the chat window, not a topbar height (about 36 to 58 px)
    too high or too low. That would mean the chat window and the HUD measure from different places.

37. **Wider early catch bands (#3268).** Any device. On a fresh save, catches 2 to 5 have visibly wider bands than
    normal. From catch 6 on they are back to normal.

38. **Golem carry pose (#3021, #3018).** Any device. Catch the Golem (or use a dev save that owns it) and carry it. It
    rides in the arms at a normal cat's size, and its box body no longer pokes through the arms. Check gold and the
    sit and work poses at the cafe too.

39. **Rummage Bin and golden "Rare find" (publish 499, Gameplay-Engineer).** At the Alleyway camp, use the Rummage Bin: it
    works with no restart. A Golden piece shows "Rare find". (Golden drops stay off until the goldenDrops switch is on.)

40. **Arcade milestones and Party Guest badge (publish 499).** In the Cat Arcade, the milestones pay 5 then 8 fish once a
    day, also across servers. Catching a cat during a Cafe Party earns the Cafe Party Guest badge.

41. **Publish 500 (#3253), when it ships.** A night lasts about 45 s. At Tier 2, Net 2 shows "Needs Tier 3". A player who
    already owns Net 2 keeps it.

Decision for Derek: switch goldenDrops on once old servers are gone (Gameplay-Engineer's call to make with you).

42. **Ruins water (#3282, VFX-Agent).** Any device. In the Ruins, the waterfall by the cat colossus and the fountain show
    falling streaks, mist at the base and ripple rings. With Reduce Motion on, the rings are gone.

43. **Sparkles on the second-cat trail (#3286, VFX-Agent).** Any device. On a fresh save, after the first customer is
    served, the gold dotted trail to the second cat has rising sparkles along it. With Low performance on, the sparkles
    are gone.

44. **Museum room glow (#3316).** Any device. With a finished Relic Museum room, rejoin and walk to the museum. That room's
    name glows gold within about 2 seconds.

45. **Cat Collector tag face (#3322).** Any device. When the Cat Collector visits, the tag over him shows the wanted
    cat's face in a ring of its rarity colour, not a blank white circle.

46. **Owner arcade best (#3327).** On the live game, play the arcade on an owner account and beat the cabinet's best. The
    cabinet prompt and result card keep showing the other player's best, or no best at all. The owner's own "your best"
    still updates.

47. **Cannon camera (#3331, closes #3328).** After the next publish, fire the cannon. The camera comes down at your normal
    distance, with no zoom-in during the fall and no push-in at the landing.

48. **Use all potions (#3337, closes #3326).** After the next publish, open the Bag's Potions tab with a few potions. A
    "Use all potions" button sits under the Potions tab. Press it: the card lists what it will drink. Press Drink all:
    one toast, every timer runs, the leftovers stay in the bag. With full timers the button is gone.
