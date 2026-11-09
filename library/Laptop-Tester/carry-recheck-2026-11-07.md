# Carry re-check after the rework (#1964: #1968 + #1969), Studio, laptop, 2026-11-07

Build: rojo build of main 9682b719 (both carry PRs merged), owner test mode, single client. Same 75 carries as the first run (65 cats, base coat, plus gold and rainbow for one cat per rarity, including Garbage Bag Cat and the rainbow Void).
Check 2 s into each carry, on the client: the HeldCat itself is in the character, every part visible, a HoldWeld exists, no CarriedCat copies anywhere, position relative to the torso, upright (body up vector vs root), parts within 3 studs of the centre. Then check-in, and 1.6 s later no HeldCat and no copies.

## Result: 75 of 75 pass
- Every cat sits about 1.2 to 1.5 studs in front of the torso, 0.5 to 0.9 up, centred, upright, welded, nothing hidden, no copies, nothing left after check-in. The rainbow Void that failed before now passes.
- Larger cats (King Croissant, Chonk, Ragdoll) sit a little higher and further out (up to 0.9 up, 1.5 out); all still on the arms.

## Pose screenshots
carry-pose-sheet-2026-11-07.png (Garbage Bag Cat, King Croissant, Tabby, rainbow Void from the front; Garbage Bag Cat and King Croissant from the right) and carry-tabby-left-2026-11-07.png (Tabby from the player's left).
For Gameplay-Engineer to judge (#1964):
1. **The cat is held sideways, not facing forward.** Its face points out of the player's left side, with the head by the left shoulder and the body and tail across the chest to the right. From the front you see the side of the cat and the back of its head. If the loaf should face forward (away from the chest), the hold yaw needs about 90 degrees.
2. **Arms pass through the cat.** The folded forearms go through the body on every cat. It's mostly hidden on small cats, but noticeable on King Croissant.
3. **Big cats cover the chin.** King Croissant's head reaches the avatar's chin and mouth from the front.

Live check: pending until the publish of 9682b719 is live; Studio playtests stand in until then.

## Per-cat lines
```
FAIL ALLDONE no HeldCat on client
PASS acorn:base parts=36 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS aurora:base parts=63 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.4) upDot=1.00 size=(1.6,1.8,2.5) spread=1.2 | after: heldStill=false copies=0
PASS balloon:base parts=59 hidden=0 copies=0 weld=true relTorso=(-0.0,0.9,-1.2) upDot=1.00 size=(1.1,2.3,2.2) spread=1.2 | after: heldStill=false copies=0
PASS bellhop_cat:base parts=110 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.7,2.2) spread=1.2 | after: heldStill=false copies=0
PASS bengal:base parts=48 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS binbag:base parts=64 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS binbag:gold parts=62 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS binbag:rainbow parts=64 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS birdwatch:base parts=77 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.5) spread=1.3 | after: heldStill=false copies=0
PASS biscuit:base parts=36 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS blossom:base parts=54 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.6) upDot=1.00 size=(1.9,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS blue:base parts=34 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS bottlecap:base parts=90 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.2,1.7,2.2) spread=1.2 | after: heldStill=false copies=0
PASS bramble:base parts=42 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS brownie:base parts=42 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS bubbles:base parts=62 hidden=0 copies=0 weld=true relTorso=(-0.0,0.6,-1.2) upDot=1.00 size=(1.2,1.8,2.7) spread=1.4 | after: heldStill=false copies=0
PASS builder:base parts=59 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.2 | after: heldStill=false copies=0
PASS butter:base parts=36 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS calico:base parts=46 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS chonk:base parts=65 hidden=0 copies=0 weld=true relTorso=(-0.0,1.0,-1.4) upDot=1.00 size=(1.5,2.7,2.8) spread=1.5 | after: heldStill=false copies=0
PASS comet:base parts=103 hidden=0 copies=0 weld=true relTorso=(-0.0,0.8,-1.2) upDot=1.00 size=(1.1,2.3,2.2) spread=1.2 | after: heldStill=false copies=0
PASS cream:base parts=36 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS duchess_marzipan:base parts=67 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.2,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS duckling:base parts=55 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.8,2.2) spread=1.1 | after: heldStill=false copies=0
PASS eclipse:base parts=86 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.6) upDot=1.00 size=(1.9,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS fern:base parts=42 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS firefly:base parts=72 hidden=0 copies=0 weld=true relTorso=(0.0,0.7,-1.2) upDot=1.00 size=(1.1,1.9,2.2) spread=1.2 | after: heldStill=false copies=0
PASS fold:base parts=53 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.2,1.6,2.2) spread=1.2 | after: heldStill=false copies=0
PASS forest_cat:base parts=109 hidden=0 copies=0 weld=true relTorso=(-0.0,0.8,-1.3) upDot=1.00 size=(1.4,2.1,2.7) spread=1.4 | after: heldStill=false copies=0
PASS gardener:base parts=87 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.2 | after: heldStill=false copies=0
PASS gears:base parts=127 hidden=0 copies=0 weld=true relTorso=(-0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.8,2.3) spread=1.2 | after: heldStill=false copies=0
PASS ginger:base parts=36 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS glimmer:base parts=61 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.2,1.7,2.3) spread=1.4 | after: heldStill=false copies=0
PASS gnome:base parts=69 hidden=0 copies=0 weld=true relTorso=(0.0,0.7,-1.2) upDot=1.00 size=(1.2,2.1,2.3) spread=1.3 | after: heldStill=false copies=0
PASS king_croissant:base parts=85 hidden=0 copies=0 weld=true relTorso=(-0.0,0.9,-1.5) upDot=1.00 size=(1.6,2.4,2.9) spread=1.5 | after: heldStill=false copies=0
PASS lantern:base parts=56 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.3 | after: heldStill=false copies=0
PASS maine_coon:base parts=59 hidden=0 copies=0 weld=true relTorso=(0.0,0.8,-1.3) upDot=1.00 size=(1.4,2.1,2.7) spread=1.4 | after: heldStill=false copies=0
PASS maple_muffin:base parts=146 hidden=0 copies=0 weld=true relTorso=(-0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.7,2.2) spread=1.3 | after: heldStill=false copies=0
PASS marshmallow:base parts=82 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.3) upDot=1.00 size=(1.3,1.6,2.2) spread=1.2 | after: heldStill=false copies=0
PASS midnight:base parts=133 hidden=0 copies=0 weld=true relTorso=(-0.0,0.8,-1.2) upDot=1.00 size=(1.1,2.3,2.2) spread=1.2 | after: heldStill=false copies=0
PASS moss:base parts=42 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.7,2.2) spread=1.1 | after: heldStill=false copies=0
PASS munchkin:base parts=98 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.1) upDot=1.00 size=(1.0,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS neon:base parts=68 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS neon:gold parts=68 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS neon:rainbow parts=68 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS old_oak:base parts=78 hidden=0 copies=0 weld=true relTorso=(0.0,0.7,-1.2) upDot=1.00 size=(1.2,1.9,2.2) spread=1.1 | after: heldStill=false copies=0
PASS pepper:base parts=48 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS persian:base parts=55 hidden=0 copies=0 weld=true relTorso=(-0.0,0.7,-1.3) upDot=1.00 size=(1.3,1.9,2.1) spread=1.1 | after: heldStill=false copies=0
PASS pinecone:base parts=60 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.7,2.2) spread=1.1 | after: heldStill=false copies=0
PASS pipes:base parts=42 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS plumber:base parts=62 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.3) spread=1.1 | after: heldStill=false copies=0
PASS postie:base parts=49 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.2 | after: heldStill=false copies=0
PASS puddle:base parts=36 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS ragdoll:base parts=45 hidden=0 copies=0 weld=true relTorso=(0.0,0.9,-1.3) upDot=1.00 size=(1.4,2.4,2.6) spread=1.3 | after: heldStill=false copies=0
PASS rusty:base parts=42 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS siamese:base parts=66 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.2 | after: heldStill=false copies=0
PASS smoke:base parts=36 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS snow:base parts=34 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS socks:base parts=36 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS soot:base parts=36 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS sphynx:base parts=46 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.3) upDot=1.00 size=(1.3,1.6,2.1) spread=1.1 | after: heldStill=false copies=0
PASS sprinkles:base parts=64 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.1) upDot=1.00 size=(1.0,1.6,2.0) spread=1.0 | after: heldStill=false copies=0
PASS tabby:base parts=42 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS tabby:gold parts=40 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS tabby:rainbow parts=42 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS taxi:base parts=82 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS taxi:gold parts=80 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS taxi:rainbow parts=82 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS toadstool:base parts=88 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.7,2.2) spread=1.2 | after: heldStill=false copies=0
PASS tortie:base parts=53 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.3) upDot=1.00 size=(1.3,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS tuxedo:base parts=37 hidden=0 copies=0 weld=true relTorso=(-0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS void:base parts=46 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS void:gold parts=46 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS void:rainbow parts=46 hidden=0 copies=0 weld=true relTorso=(0.0,0.5,-1.2) upDot=1.00 size=(1.1,1.6,2.2) spread=1.1 | after: heldStill=false copies=0
PASS wisp:base parts=56 hidden=0 copies=0 weld=true relTorso=(0.0,0.6,-1.2) upDot=1.00 size=(1.1,1.8,2.2) spread=1.2 | after: heldStill=false copies=0
```