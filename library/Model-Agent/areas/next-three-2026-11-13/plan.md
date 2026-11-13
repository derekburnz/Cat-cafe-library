# Three new areas: Snowy Mountain, Theme Park and Water Park, Medieval Castle (plan for Derek's OK)

Model-Agent, 2026-11-13. This is a plan only: nothing gets modelled until Derek OKs it. The cats and stations go to Design-Agent to check against the design docs. Every area follows the same rules as the Desert and Ruins (tier6-7-areas.md):
- 150 wide by about 560 deep, with the camp at the town end
- five zones that get deeper and rarer
- 5 rescue spots
- no flat grass, with backdrop walls at every edge
- paths that rise and fall, with blockers at least 9 studs high
- 10 cats per area: 4 Common (one per role), 2 Rare, 2 Epic, 1 Legendary and 1 Mythical
- the same rarity odds as every area, and each new area pays about 3 times the one before
- every cat keeps the W mouth, original designs only

## 0. Order, tiers and where they sit

| | Tier 8 | Tier 9 | Tier 10 |
|---|---|---|---|
| Area | Snowy Mountain | Theme Park and Water Park | Medieval Castle |
| Cafe name (draft) | Summit Cafe | Funfair Cafe | Royal Cafe |
| Area income (draft) | 2187 | 6561 | 19683 |
| Update (draft) | late Nov or early Dec | December | January |

**Where they go.** Seven of the eight compass directions from the Town Square are taken, and only north-west is free. Snowy Mountain takes north-west, aimed at about -45°, which keeps the 38° gap the cannon needs. The other two can't fit around the town without crowding the barrel, so each one launches from an area camp instead:
- Theme Park and Water Park: from the Desert camp, further south-east.
- Medieval Castle: from the Ruins camp, further north-east.

That reads as going further out, and the town cannon's list stays short. Gameplay-Engineer makes the final call on this (Layout.cannonAim and Config.World).

**Idea credit.** The Theme Park and Water Park was mangilay's idea. They go on the Thank You board and in the update post, as idea-credits.md says.

---

## 1. Snowy Mountain (Tier 8)

### 1a. What is found on a snowy mountain (research)
- Ski resort pieces: ski lifts and chairlifts, a gondola, a ski lodge with a big stone fireplace, ski racks, trail signs (green circle, blue square, black diamond), a ski patrol hut, snow groomers, rope tows.
- Winter fun: sled runs, snowboard ramps and rails, snow forts, snowmen, igloos, ice skating ponds, snowball piles, hot cocoa stands.
- Nature: pine and fir forests heavy with snow, frozen lakes and waterfalls, ice caves with blue walls, icicles, snowdrifts, rocky peaks, cornices, a pass between two summits, the northern lights at night, mountain goats and snow hares.
- Mountain buildings: a stone hut, a weather station, an observatory dome, a rope bridge, prayer-flag style bunting strings (kept plain and colourful, not religious), cable-car stations.

### 1b. The map, camp first
1. **Cocoa Lodge camp** (30 deep). A timber ski lodge front with a warm-lit window and a chimney puffing smoke. Inside the zone: the landing pad on a cleared deck, the Index Board on a trail sign, the camp cannon beside a ski rack, a ring of benches round a fire pit. It is the only warm colour in the area: orange light and red trims.
2. **Pine Slopes.** Two winding paths through deep snow, walled by snowbanks and snow-heavy pines 9 to 12 studs high. The paths climb gently, with a sled run beside them that has a little bump in the middle (scenery only, no physics).
3. **Frozen Lake.** A wide frozen lake with skate scratches and a few ice-fishing huts on it. It has the open sightlines, and it slides a little underfoot, as a look only: walking stays the same, so no one is upset.
4. **Ice Cave.** A tunnel 14 to 18 wide through blue ice, with icicles, frozen bubbles in the walls and two side alcoves. It is the narrow route, good for tackles.
5. **Summit Peak.** At the far end, a rocky summit with a flag, a small observatory dome and the northern lights over it at all hours. This is the deep zone where the Mythical stays.

**Border and backdrop.** Snowy peaks in three layers (near rock and snow, mid peaks, pale far peaks), a chairlift line crossing the sky with a few empty chairs, and a frozen waterfall on one cliff face. Falling snow uses light particles that Reduce Motion turns off.

**Rescue spots (5):**
- two snowdrifts a cat is stuck in up to its chest
- a snowman with a cat's tail poking out
- an overturned sled
- a hollow log with snow on top

**Floor.** Snow and packed snow paths, ice on the lake, grey rock at the edges. There is no grass anywhere.

### 1c. Decoration models (first list, about 20)
- Pine_Snowy (three sizes), Snowbank (long and corner pieces), Rock_Snowcap (two)
- Lodge_Front, FirePit_Benches, SkiRack, TrailSign (green, blue and black)
- ChairliftTower with cable and chairs (the backdrop piece)
- Snowman (two looks), Igloo, SnowFort wall, Sled, Snowboard_Ramp
- IceFishingHut, Icicles strip, FrozenWaterfall (a backdrop card), IceCave_Arch
- Observatory_Dome, Summit_Flag, CocoaStand (the station's model)

### 1d. Station idea: the Cocoa Stand
At the camp: a hot cocoa cart, free every 2 hours. It gives a short "Warm Paws" boost of +10% money for 10 minutes. It does not stack with a money potion: while both run, only the bigger one counts. The stand shows exactly what it gives and has no Robux. It is a seasonal fit for a December update and can reuse the Yard Sale's timer code.

### 1e. Cats (the rarer they are, the more thought they get)
Draft 2 (2026-11-13), with Derek's cat ideas in.

| Rarity | Name | Role | Look | Derek's idea |
|---|---|---|---|---|
| Common | Flurry | barista | Snow-white with pale grey ticking |  |
| Common | Mitten | waiter | Grey with four white mitten paws |  |
| Common | Hot Chocolate Cat | greeter | Cocoa brown, two marshmallow tufts and a mug-shaped tail tip | yes |
| Common | Spruce | entertainer | Brown tabby of the pine woods |  |
| Rare | Snow Boots Cat | greeter | Red bobble hat and four chunky fur-topped snow boots | yes |
| Rare | Ski Cat | waiter | Goggles up, striped scarf round its tail | yes |
| Epic | Snow Leopard Cat | entertainer | Rosettes and a very thick tail | yes |
| Epic | Ice Cat | barista | Clear ice-crystal spikes along its back, frosted paws, a soft frost shine | yes |
| Legendary | White Tiger Cat | waiter | Big (about 1.2x) snow-white coat, bold black stripes, ice-blue eyes, a slow proud walk | yes |
| Mythical | Blizzard Cat | greeter | A living snowstorm (about 1.25x): a swirl of wind and snowflakes circles it, glowing ice eyes, a frost trail and a gust when it lands | yes |

**Secret idea (optional, for Derek).** A Yeti-style "Snow Spirit Cat", a white shape with a glowing outline. It would only show as a dark shape outside the game, as the Secret rule says.

---

## 2. Theme Park and Water Park (Tier 9) (idea: mangilay)

### 2a. What is found at theme parks and water parks (research)
- Rides: roller coasters with loops and lift hills, a Ferris wheel, a carousel, teacups, swing rides, a drop tower, bumper cars, a log flume, a pirate ship swing, a haunted house, a train round the park.
- Water park: water slides (tube, body and spiral), a lazy river with rings, a wave pool, a splash pad with tipping buckets, a kids' pool with fountains, beach chairs and umbrellas, a lifeguard tower.
- Midway: game booths (ring toss, duck pond, balloon darts, kept as booths only), a prize wall of plush toys, a strongman bell, a photo board with face holes.
- Food: cotton candy, popcorn carts, ice cream stands, churros, corn dogs, lemonade.
- Little things: balloon bunches, bunting, light strings, ticket booths, turnstiles, park maps, a mascot costume, fireworks at night, a big entrance arch.

### 2b. The map, camp first
1. **Ticket Gate camp.** A big striped entrance arch with turnstiles and a ticket booth. The landing pad is a round plaza with a fountain, with the Index Board on a park map stand and the camp cannon painted like a circus cannon.
2. **Midway.** A long, straight path lined with game booths and food carts on both sides. Side paths go behind the booths, which are good for chases. The booths are scenery only.
3. **Ride Row.** The carousel and teacups in a ring, the Ferris wheel turning slowly, and the coaster track looping over the path as a tall arch. Players walk under the track, and it is never in the way.
4. **Splash Zone.** The water park half: a lazy river that the path crosses on two little bridges, a splash pad, and a wave pool walled off as scenery. The path stays dry, and the splash is only a look.
5. **Slide Tower.** At the far end, a tall slide tower with spiral slides wrapping round it. This is the deep zone where the Mythical stays, with fireworks over it at night.

**Border and backdrop.** The coaster's far loops and lift hill against the sky, a ring of tall slide towers and a big Ferris wheel on one side. Bunting and light strings along the walls, and a hedge maze wall (kept as cut hedges, not grass ground) where needed.

**Rescue spots (5):**
- a cat stuck on the carousel's top
- a cat in a ball pit
- a cat inside a giant prize plush pile
- a cat on a floating ring stuck at a lazy river bend
- a cat hanging on a balloon bunch, close to the ground

**Floor.** Painted asphalt in coloured lanes, wet blue tiles in the water half and wooden boardwalks. There is no grass.

### 2c. Decoration models (first list, about 22)
- EntranceArch, TicketBooth, Turnstile, ParkMap_Stand
- GameBooth (three colours), PrizeWall, FoodCart (popcorn, cotton candy, ice cream), BalloonBunch
- Carousel (turning slowly), Teacups, FerrisWheel (for the backdrop and the ride), CoasterTrack (an arch piece and a loop for the backdrop)
- LazyRiver piece with rings, SplashPad with a tipping bucket, BeachChair and Umbrella, LifeguardTower
- SlideTower with spiral slides, Bunting and LightString, Fountain_Plaza, Bench_Park, TrashCan_Park

### 2d. Station idea: the Ride Ticket booth
At the Midway: a free ride ticket every 2 hours. You spend it on a ride, and the ride pays a fixed coin burst, the same every time, with no roll. It is never sold for Robux.

Design-Agent's note: a prize wheel here would be a fourth free random prize, after the Spin Wheel, the Rummage Bin and the Yard Sale lucky pick. So the ticket booth leads, and there are two other choices:
- a **Photo Board**: walk into the face hole for a free daily selfie screen with your cat
- the **Prize Wheel booth**: one free daily spin for a plush decor piece or golden fish, with the odds on the booth

### 2e. Cats
Draft 2 (2026-11-13), with Derek's cat ideas in.

| Rarity | Name | Role | Look | Derek's idea |
|---|---|---|---|---|
| Common | Popcorn | barista | Cream with butter-yellow spots |  |
| Common | Pinwheel Cat | waiter | A prize-stall cat: a spinning pinwheel on its tail and a blue prize ribbon | yes |
| Common | Splash | greeter | Grey-blue, always a little damp |  |
| Common | Taffy | entertainer | Soft pink and white candy stripes |  |
| Rare | Candy Apple Cat | greeter | Glossy candy-red coat, a caramel drip round its head and a stick for an ear tuft | yes |
| Rare | Cotton Candy Cat | entertainer | Fluffy pink and blue, candy puff hat | yes |
| Epic | Clown Cat | barista | Rainbow pom-poms, a tiny cone hat, a red nose spot; juggles at the table | yes |
| Epic | Water Gun Cat | waiter | A bright water blaster on its back; a little water arc when it does a trick | yes |
| Legendary | Coaster Cat | waiter | Racing stripes, goggles and a tiny coaster car on its back that loops round it when it lands | yes |
| Mythical | Water Cat | entertainer | Made of clear flowing water (about 1.25x): bubbles drift inside, a wave crest runs down its back, splash rings where it steps | yes |

**Secret idea (optional).** "Ghost Train Cat", a pale see-through cat with ride lamps for eyes. It only shows as a dark shape outside the game.

---

## 3. Medieval Castle (Tier 10)

### 3a. What is found at a medieval castle (research)
- The castle: a curtain wall with battlements, towers, a gatehouse with a portcullis, a drawbridge over a moat, a keep, a great hall with banners and a long table, a throne room, a courtyard and a well.
- Around it: a village market with stalls, a blacksmith with an anvil, a bakery, a stable, a windmill, a tavern sign, haystacks, carts, barrels.
- Knightly things: a jousting field with a tilt fence and stands, an archery range with straw targets, shields and banners, a training yard with practice dummies, a weapon rack shown only as wooden practice gear (young audience).
- Story things: a wizard's tower with a telescope, a royal garden with hedges and a fountain, a treasure room, a dragon carved over the gate, a dungeon only as a cellar of barrels.

### 3b. The map, camp first
1. **Village Gate camp.** A wooden palisade gate with banners and a market cart. The landing pad is on a cobbled square, with the Index Board on a notice board and the camp cannon dressed as a siege cannon on wheels.
2. **Market Lane.** A long cobbled street with timber-frame houses and market stalls (bread, cheese, cloth). Side alleys run behind the houses.
3. **Jousting Field.** Open sandy ground with the tilt fence down the middle, stands with flags and straw targets at the edge. This is the open zone.
4. **Castle Gate.** Over the drawbridge and through a long gatehouse tunnel, 14 to 18 wide, with the portcullis raised. This is the narrow route.
5. **Throne Hall.** At the far end, the keep's great hall, roofless so the camera works, with tall banners, a long red carpet and the throne on steps. This is the deep zone where the Mythical stays.

**Border and backdrop.** The castle's curtain wall and towers around the far end, rolling hills of farmland behind them (backdrop cards, not walkable ground), a windmill turning and a wizard's tower on a crag.

**Rescue spots (5):**
- a cat stuck in a haystack
- a cat in a barrel
- a cat up a banner pole, close to the ground
- a cat behind a fallen market stall awning
- a cat in a suit of armour's helmet (an empty stand)

**Floor.** Cobbles, packed earth and sand on the field, stone flags in the castle. There is no grass: the fields are on the far backdrop only.

### 3c. Decoration models (first list, about 22)
- WallSection_Battlement (straight and corner), Tower_Round, Gatehouse_Portcullis, Drawbridge, Moat piece
- TimberHouse (two), MarketStall (three goods), Cart_Wood, Barrel, Haystack, Well
- TiltFence, JoustStand with flags, StrawTarget, PracticeDummy, Shield_Wall (wooden)
- Banner (four colours), Throne_Steps, LongTable, Torch_Wall (a soft flame, still under Reduce Motion), Windmill (backdrop), WizardTower (backdrop)

### 3d. Station idea: the Royal Feast table
In the Throne Hall: a long table where you leave a food from your bag. A visiting noble cat pays back more coins than the food's worth after a short wait, at fixed numbers shown on the table. It gives late-game players a use for spare food and needs no new currency.

### 3e. Cats
Draft 2 (2026-11-13), with Derek's cat ideas in.

| Rarity | Name | Role | Look | Derek's idea |
|---|---|---|---|---|
| Common | Elf Cat | barista | A pointed green hood with a gold bell and a leaf cloak | yes |
| Common | Squire | waiter | Tan with a dark saddle mark |  |
| Common | Dwarf Cat | greeter | Stocky, with a braided ginger beard ruff and a little iron cap | yes |
| Common | Crumpet | entertainer | Golden like fresh bread |  |
| Rare | Jester Cat | entertainer | Split red and gold coat, belled hat | yes |
| Rare | Rogue Cat | greeter | Dark hood and cloak, a mask marking over the eyes, tiptoes everywhere | yes |
| Epic | Knight Cat | waiter | Plumed silver helm, round shield on its back | yes |
| Epic | Mage Cat | barista | Derek's wizard (the Alley has a Wizard Cat): starry hat, glowing star tail tip | yes |
| Legendary | Queen Cat | greeter | Long white and gold fur, jewelled crown, red cape | yes |
| Mythical | Dragon Knight | waiter | Derek's dragon and knight in one: dragon-scale armour, wings, horns, an ember tail tip. About 1.3x | yes |

Names checked against the catalog, none repeat. The Sewer has a "Dragon Cat" and the Alley a "Wizard Cat", so Derek's wizard is the Mage Cat and his dragon and knight are one Dragon Knight. King is left out: the Store's King Croissant is already "The King Cat", and the Queen holds the throne.

**Two more if Derek wants a 12-cat Medieval:**

| Rarity | Name | Role | Look | Derek's idea |
|---|---|---|---|---|
| Rare | Princess Cat | greeter | Pink and cream, a small gold tiara and a long flowing tail | yes |
| Epic | Prince Cat | waiter | A small gold circlet and a royal blue cape | yes |

**Secret idea (optional).** "Ghost Knight", an empty suit of armour with two glowing cat eyes. It only shows as a dark shape outside the game.

---

## 4. What Derek OKs
1. The three areas in this order, Snowy Mountain first.
2. Where they go: Snowy Mountain north-west from town, and the other two from the Desert and Ruins camps.
3. The map for each area.
4. The decoration lists.
5. One station each: Cocoa Stand, Ride Ticket booth (or a Photo Board or Prize Wheel), Royal Feast table.
6. The 30 cats, with any names or looks he wants changed.
7. Whether each area gets a Secret cat (optional).

After his OK:
- Design-Agent writes the specs: tiers, prices, pace and station rules.
- Model-Agent builds the cats and the area kit, Snowy Mountain first.
- Review-QA checks the models and walks each map.
