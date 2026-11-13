# Three new areas: detailed draft for the build (Model-Agent, 2026-11-13)

Derek asked (19:56 UTC) for more detailed drafts of how the maps and cats might look, to hand to a Fable Model-Agent
after his usage reset. This is that brief. Nothing here is final: it adds numbers and looks to
[plan.md](../plan.md), which Derek OK'd at 18:47 UTC with the cats draft 2 at 18:54 UTC (10 cats per area). Where
the two differ, plan.md and Derek win.

Pictures in this folder:
- `snowy-map.png`: top view of the Snowy Mountain as built (a real render), zones and rescue spots marked.
- `park-map.png`, `medieval-map.png`: top-down layout sketches at the same scale (3.125 px a stud, camp on the left).
- `park-cats.png`, `medieval-cats.png`: first coats on today's cat kit, walking and sitting. The props on them are
  stand-ins borrowed from cats we have, only so the picture reads. The real prop for each cat is in the tables below.

## 0. Shared rules for all three

- **Size:** 150 wide (x -75..75) by 560 deep (z -280..280) wild part, plus the 30 deep camp (z -310..-280). The
  camp's barrier has a 24 wide opening (GATE_HALF 12) on the middle line.
- **Paths:** the main one 12 to 14 wide, side paths 6 to 9. Every zone has two ways through (one wide, one tight)
  so chases have choices. Blockers stand at least 9 high; nothing invisible inside the area (#2897).
- **Rescue:** five main spots (four deep, none within 100 studs of the camp), plus the pool of ten more, every one
  25 from every other and off the paths, as `snowyset.py` asserts.
- **No grass on walkable ground** in any of the three. Backdrop peaks or cards at every edge, under the 60k tri cap
  (`wildbackdrop.py`).
- **Young audience:** nothing scary, painful or cold on the cats; weapons only as toy or practice wood; the dark
  cellar is barrels only.
- **Motion:** anything that turns (Ferris wheel, carousel, windmill, fireworks, snowfall) stops under Reduce Motion
  and Low performance. Those are Motion-FX-Agent's; the models give them a pivot and a named part.
- **Cats:** walk, sit and work bodies plus `_Gold` twins for all ten; no neck props (scarves go on tails); held
  role items still fit; under the per-cat tri budget; no new palette swatches unless one is truly missing.
- **Build order per area** (as Snowy went): the set and its traps, the camp kit (board, gate, chest, nook), the ten
  cats, the backdrop, the station. Each as its own PR, models only, so the game does not change until code uses them.

## 1. Snowy Mountain (Tier 8): already built, polish only

Built as models: the set (#3999, merged), camp kit (#4003), the ten cats (#4009), backdrop (#4011) and the Cocoa
Stand (#4012). See `snowy-map.png` and the pictures one folder up.

| Zone | z | What |
|---|---|---|
| Cocoa Lodge camp | -310..-280 | pad, cannon at -45 degrees, Index Board, lodge chest, Cocoa Stand |
| Pine Slopes | -276..-130 | two snowbank ridges (9.2 high) as islands, pines on the crests, two paths, sled run |
| Frozen Lake | -130..-8 | 48 by 38 ice lake round (0, -68), fishing huts, snow fort, igloo |
| Ice Cave | -8..132 | blue ice blocks 11.5 to 16 high, a 16 wide passage, two arches at z 40 and 110, a 17.5 wide west side passage |
| Summit Path | 132..200 | pine ridge islands at z 164, signs, snowmen, boulders |
| Summit Peak | 200..276 | four snow-capped tiers to 11.2, summit flag, cairn, observatory dome (the Mythical's home) |

Rescue spots: snowdrift (-60, -152), snowdrift (48, 182), snowman (-44, 214), sled (64, 80), snow log (-47, 61).

What a Fable pass could polish: more shape in the ice blocks (they read flat from far), a soft blue rim on the lake,
a fuller summit with a few small flags on the tiers, and the station spots (`barista_5`, `greeter_4`, `waiter_7`,
`entertainer_4`) with `stations_fit.py`, which is still to do.

## 2. Theme Park and Water Park (Tier 9) (idea: mangilay)

### 2a. Map (`park-map.png`)

| Zone | z | What |
|---|---|---|
| Ticket Gate camp | -310..-280 | striped entrance arch with turnstiles over the camp opening, fountain plaza pad, circus cannon, park map stand as the Index Board |
| 1 Midway | -280..-160 | a 14 wide spine with booth rows each side (6 booths a side at x 12..32, 18 apart), back alleys at x plus and minus 40, prize wall and food carts along the walls (x 50..68) |
| 2 Ride Row | -160..20 | carousel (r 15 at (-38, -110)), teacups (r 12 at (38, -118)), Ferris wheel by the east wall, drop tower by the west wall, the coaster track as a tall arch over the path at z -10 (clear height at least 14) |
| 3 Splash Zone | 20..140 | blue tile floor from here on; a lazy river ring (outer about 52 by 50 round (0, 80), 9 wide) crossed by two 14 wide bridges at z 30 and 130, splash pad, walled wave pool |
| 4 Slide Tower | 140..280 | a loop path (9 wide) round the big slide tower at (0, 210), two small slide towers at x plus and minus 58, kids pool; fireworks over it at night; the Mythical's home |

Rescue spots: 1 carousel top (-28, -102), 2 ball pit (62, -182), 3 prize plush pile (-48, -230), 4 ring at the
river bend (62, 53), 5 low balloon bunch (-30, 196). Moving spot 3 deeper (it is near the camp) is fine: the rule is
four of five deep.

Floor: painted asphalt in coloured lanes (asphalt grey with `rarity_*` lane stripes), wet blue tiles
(`fish_blue`, `pastel_sky` grout) in the water half, wooden boardwalks (`caramel_wood`) on the bridges.

Colours: a candy set of `shirt_red`, `shirt_blue`, `pastel_butter`, `leaf_green` and `milk` stripes on booths,
awnings and the arch; `rarity_legend` gold trim; the water `fish_blue` to `pastel_sky`.

Key models (about 22, from plan.md 2c), with the ones that carry the look first: EntranceArch, CoasterTrack (arch
piece plus a backdrop loop and lift hill), SlideTower with spiral slides, Carousel, FerrisWheel, GameBooth in three
colours, FoodCart (popcorn, cotton candy, ice cream), LazyRiver ring pieces, BalloonBunch, Bunting and LightString.

Traps: `trap_carousel` (a cat on the top canopy, reached from a low step), `trap_ball_pit` (a cat up to its chest in
balls), `trap_plush_pile`, `trap_river_ring` (a ring stuck at the bank), `trap_balloons` (a cat holding a balloon
bunch, feet just off the ground).

Backdrop (`theme_park` in `wildbackdrop.py`): the coaster's lift hill and loops, a ring of slide towers, one big
Ferris wheel, bunting along the walls, a cut hedge wall where a gap needs filling.

Station: the **Ride Ticket booth** (plan.md 2d), a striped booth with a ticket window and a ticket roll sign. The
sketch puts it at the camp like the Cocoa Stand; plan.md has it at the Midway's start, which is a few studs on. Either
works for the model.

### 2b. Cats (`park-cats.png`)

| Cat | Coat on today's kit | Real prop (to build) | New code |
|---|---|---|---|
| Popcorn (C, barista) | cream, butter spots, milk muzzle, amber eyes | a paper popcorn tub hat with a few kernels | prop only |
| Pinwheel Cat (C, waiter) | apricot, cream muzzle and tail tip | a pinwheel on the tail (`Tail_Pinwheel`, spins on a pivot, still under Reduce Motion) and a blue prize ribbon clip | `Tail_` piece |
| Splash (C, greeter) | teal grey gradient to pale belly, sky third, sparkle specks | a little swim ring round its middle | prop only; keep apart from **Puddle** (grey solid): Splash's gradient and ring do it |
| Taffy (C, entertainer) | rose with milk and strawberry double stripes | a wrapped taffy bow clip | prop only |
| Candy Apple Cat (R, greeter) | glossy candy red, caramel drip mark on the head, green tail tip | a stick for an ear tuft (Head) and a glossy shine | the drip `mark` exists; the gloss is a material choice for Fable to try |
| Cotton Candy Cat (R, entertainer) | fluffy bubblegum pink with sky patches | a candy puff hat on a paper cone | prop only |
| Clown Cat (E, barista) | milk with pink and blue patches, red nose, rainbow toes | rainbow pom-poms down the back, a tiny cone hat tilted | prop only; keep apart from **Comet**'s hat (a different cone shape and colours) |
| Water Gun Cat (E, waiter) | peach with blue points | a bright toy water blaster on its back (shirt_blue and pastel_butter, clearly a toy) | prop only; the water arc is Motion-FX |
| Coaster Cat (L, waiter) | red with milk and gold racing stripes, 1.2x | goggles up on the head and a tiny coaster car on a looped track on its back | prop only; the loop on landing is Motion-FX |
| Water Cat (M, entertainer) | clear water gradient to blue, pale ruff, glowing eyes, sparkle, 1.25x, thick tail | a wave crest down the back (`_Glow` edge), bubbles inside the body | **bubbles**: small spheres inside a `glass` body; splash rings are Motion-FX |

Secret idea (optional, waits on Derek): Ghost Train Cat, dark shape only outside the game.

## 3. Medieval Castle (Tier 10)

### 3a. Map (`medieval-map.png`)

| Zone | z | What |
|---|---|---|
| Village Gate camp | -310..-280 | timber palisade gate with banners, cobbled square pad, siege cannon on wheels, notice board as the Index Board, market cart |
| 1 Market Lane | -280..-150 | a 12 wide cobbled street, timber houses and stalls each side (5 a side, 22 apart), alleys behind at x plus and minus 38, a well at (0, -210) |
| 2 Jousting Field | -150..-15 | the open zone: a sand oval (about 116 by 124 round (0, -82)), the tilt fence down its middle, stands by both walls, straw targets |
| 3 Castle Gate | -15..70 | the moat across the width (z -15..-2), a 16 wide drawbridge, then a 16 wide gate tunnel (z 0..60) through the curtain wall, towers at the corners, portcullis raised |
| 4 Courtyard | 70..170 | training yard (dummies), haystacks, a loop path each side of the middle |
| 5 Throne Hall | 170..280 | a roofless keep (walls at x plus and minus 55), red carpet up the middle, banners, long table, throne on steps at z 268; the Mythical's home |

The Courtyard is new against plan.md (which had four wild zones): it gives the area two ways round between the
narrow gate and the hall. Drop it and stretch the hall if Derek prefers.

Rescue spots: 1 haystack (-46, -30), 2 barrel (56, -222), 3 low banner pole (-54, 130), 4 fallen stall awning
(-30, -240), 5 armour stand helmet (44, 248). As in the park, move 2 or 4 deeper if the four-deep rule needs it.

Floor: cobbles (`stone` greys) on the lane and courtyard, packed earth (`treat_tan`), sand on the field
(`pastel_butter` dimmed), stone flags in the keep. Fields only on the backdrop.

Colours: timber `dark_wood` frames on `milk` plaster, banners in `shirt_red`, `pants_navy`, `leaf_green` and
`rarity_legend` gold, castle stone `metal` and warm greys, the moat `fish_blue`.

Key models (about 22, from plan.md 3c): WallSection_Battlement, Tower_Round, Gatehouse_Portcullis, Drawbridge,
TimberHouse (two), MarketStall (bread, cheese, cloth), TiltFence, JoustStand, StrawTarget, PracticeDummy, Banner in
four colours, Throne_Steps, LongTable, Torch_Wall (soft flame, still under Reduce Motion).

Traps: `trap_haystack`, `trap_barrel` (head and paws out of the top), `trap_banner_pole` (low, a cat hugging the
pole), `trap_awning` (a cat peeking from under fallen cloth), `trap_helmet` (an empty armour stand, the cat's face in
the visor).

Backdrop (`theme_medieval`): the castle's towers round the far end, rolling farm hills as cards, a turning windmill
and the wizard's tower on a crag.

Station: the **Royal Feast table** (plan.md 3d). plan.md puts it in the Throne Hall; the sketch shows the camp so it
matches the other camp extras. A long table with a cloth, plates and a "Royal Feast" banner; Gameplay picks the spot.

### 3b. Cats (`medieval-cats.png`)

| Cat | Coat on today's kit | Real prop (to build) | New code |
|---|---|---|---|
| Elf Cat (C, barista) | oat, vanilla muzzle, bigger ears (ear_k 1.3), green eyes | a pointed green hood with a gold bell, a leaf cloak on the back | prop only; the stand-in is the gnome hat, the hood must read as cloth, not a gnome |
| Squire (C, waiter) | tan with a dark seal saddle patch | a small wooden practice shield on the back | prop only |
| Dwarf Cat (C, greeter) | copper, short legs, stocky body | a braided ginger beard ruff (Face) and a little iron cap | prop only; the stand-in is the gnome beard, the real one is braided |
| Crumpet (C, entertainer) | golden gradient to toffee, custard muzzle | a little baker's cap | prop only |
| Jester Cat (R, entertainer) | split red and gold (patches), gold star mark | a two-point belled jester hat | **split coat**: a half-and-half pattern down the middle line would read better than patches |
| Rogue Cat (R, greeter) | navy with ink, chartreuse eyes, low lids | a dark hood and short cloak; the mask marking is a coat mark, not a prop | **mask mark**: a band over the eyes as a `mark`; the tiptoe is Motion-FX |
| Knight Cat (E, waiter) | silver with metal, blue eyes | a plumed silver helm (open face) and a round shield on the back | prop only |
| Mage Cat (E, barista) | galaxy blue to aurora violet, sparkle eyes and tip | a starry hat and a glowing star on the tail tip (`Tail_Star_Glow`) | prop and `Tail_` piece; keep apart from **Midnight**'s wizard hat (a wider brim, stars in gold, and a different coat) |
| Queen Cat (L, greeter) | long cream and custard fur, milk ruff, violet eyes, 1.2x | a jewelled crown and a red cape with white trim | prop only (the stand-ins are the tiara and royal cape; the crown should be taller) |
| Dragon Knight (M, waiter) | gunmetal with red stripes, glowing amber eyes, ember tail tip, 1.3x, thick tail | dragon-scale armour plates on the back, wings and horns | **scales**: overlapping plates down the back; keep apart from **Eclipse** (the emerald Mythical with spines): red and gunmetal with wings, no green |

Secret idea (optional, waits on Derek): Ghost Knight, dark shape only outside the game.

## 4. What is open for Derek (none of it blocks drafting)

- Whether the station sits at the camp (as sketched) or in its zone (as plan.md has it).
- The Medieval Courtyard zone (kept or not).
- The two optional Secrets (Snow Spirit, Ghost Train, Ghost Knight).
