# Snowy Mountain cats: model check (Model-Agent, 2026-11-13)

Roster: Derek's approved cats draft 2 (18:54 UTC), as in Design-Agent/notes/tier8-snowy-mountain.md section 4.
Result: all ten can be built on today's kit. No new palette swatches (the palette is full and none are needed).
Model names `CatCafe_Cat_<Name>` with the draft ids: Flurry, Mitten, HotChocolate, Spruce, SnowBoots, Ski,
SnowLeopard, Ice, WhiteTiger, Blizzard. None clash with the 88 cats in cats.py ROSTER.

## Clashes found and how each is kept apart
- **Flurry vs Snow** (fur_white, sky-blue earmuffs): Flurry goes on `pearl` with `fur_silver` sprinkle specks (the
  ticking) and amber eyes, and wears a snowflake hair clip, so the two whites never read alike.
- **Spruce vs Brownie** (fur_brown with choco stripes, already a brown tabby): Spruce goes on `bronze` with
  `fur_seal` stripes, cream muzzle, green eyes, and a pine-green knit beanie with a spruce sprig.
- **Hot Chocolate Cat vs Firefly** (choco): Hot Chocolate goes on `hair_brown` (cocoa), unused as a coat.
- **Mitten vs Socks** (fur_ink with white paws) and the Munchkin (fur_grey): Mitten takes `metal` (blue grey) with
  `socks="fur_white"` and a white muzzle.

## The ten, as built specs
| Cat | Coat (cats.py) | Props (props.py) | New code |
|---|---|---|---|
| Flurry (C, barista) | pearl, sprinkles fur_silver, eyes eye_amber | Head: snowflake clip | prop only |
| Mitten (C, waiter) | metal, socks fur_white, muzzle fur_white, eyes eye_green | Head: knitted mitten clip (one red mitten on a string) | prop only |
| Hot Chocolate Cat (C, greeter) | hair_brown, muzzle fur_cream, eyes eye_amber | Head: two marshmallow tufts (milk); Tail piece: a red mug tip with cream foam | prop and `Tail_` piece (as Comet, Ivy) |
| Spruce (C, entertainer) | bronze stripes fur_seal, muzzle fur_cream, eyes eye_green | Head: green beanie with sprig | prop only |
| Snow Boots Cat (R, greeter) | caramel_wood, muzzle fur_cream, eyes eye_blue | Head: red bobble hat; four boots | **boots**: a new leg feature (`boots=(boot, cuff)`, dark_wood with milk fur cuffs) drawn into each leg mesh like `socks`, so they ride the leg hinges |
| Ski Cat (R, waiter) | fur_orange_dark, muzzle fur_white, eyes eye_green | Head: ski goggles pushed up (the Dune's sand_goggles shape, shirt_blue strap, pastel_sky lens); Tail piece: red and white striped scarf | `Tail_` piece |
| Snow Leopard Cat (E, entertainer) | fish_belly, spots fur_charcoal, tail_thick, eyes eye_green | Back: a rope coil with a little summit flag | **rosettes**: `spots` drawn as a dark ring round a `fur_smoke_light` centre (small change in `_coat_extras`) |
| Ice Cat (E, barista) | glass, second pastel_sky, third fish_blue, gradient, socks fish_belly (frosted paws), sparkle, eyes fish_blue | Back: a row of ice-crystal spikes (the Eclipse's `_spines` shape, no glow) | prop only; the shine is the existing sparkle specks, still under Reduce Motion |
| White Tiger Cat (L, waiter) | offwhite, stripes fur_black, eyes eye_blue, scale 1.2, body_scale (1.1, 1.0, 1.05) | Back: red winter cape with milk fur trim (the velvet_cape shape) | prop only |
| Blizzard Cat (M, greeter) | `fur_silver` gradient to fish_belly, third pastel_sky, glow_eyes fish_blue, sparkle, scale 1.25, tail_thick | Head: a tilted ring of snowflakes (the Nebula's orbit_ring shape, `_Glow`); Prop2 Back: a snowflake trail (star_trail shape) | prop only. The frost trail while walking is a ParticleEmitter: Motion-FX-Agent's lane |

Blizzard shares `fur_silver` with the Maine Coon, but its gradient to icy blue, its size and its glowing ring keep
them apart.

## Rules checked
- Gold twins: all ten get `_Gold` twins (none are exclusive). Rainbow works as for any cat.
- No neck props: Ski Cat's scarf is on the tail. Nothing cold or painful on any cat (no shivering, no red noses).
- Budgets: the props are the size of the Desert and Ruins ones; each cat stays under the per-cat tri budget the
  gate checks. Held role items (cup, tray, microphone) fit as on every cat; Snow Boots' boots stay inside the S
  body's leg length.
- Reduce Motion: the Blizzard ring and the Ice Cat sparkle are static geometry; only the Effects trail moves.

## What it needs from others
- Design-Agent: nothing more. If you want a different prop on Mitten, Snow Leopard or White Tiger, say so; the
  ones above are my picks so each cat has a prop like the Desert and Ruins cats.
- Motion-FX-Agent: Blizzard's frost trail (optional, later).
- Model-Agent next: build the ten in cats.py and props.py, then the four new station spots (barista_5,
  greeter_4, waiter_7, entertainer_4) with stations_fit.py.
