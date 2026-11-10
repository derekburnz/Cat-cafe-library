# Carry check, every cat (#1139), Studio on LAPTOP-CPTIHNGV, 2026-11-07

Build: rojo build of main fcda9a86 (pre carry rework #1968/#1969). Single client, Studio Play, owner test mode.
Method: server calls CatService.startCarry(player, def, "rescue", nil, variant) for each of the 65 catalog cats (base coat) plus gold and rainbow coats for one cat per rarity (75 carries). Client checks 2 s in: HeldCat present and hidden locally, exactly one CarriedCat copy, copy part count, distance and offset from HumanoidRootPart, copy up vector vs root up vector. Then CatService.forceCheckIn and, 1.6 s later, no leftover copy and no HeldCat.

## Result: 74 of 75 pass
- FAIL void:rainbow (Legendary, rainbow coat): copy on the arms but upDot 0.00, so the cat is on its side; offset (-1.5, 0.7, -1.8) is also off-centre. Base and gold Void pass.
- Every other cat and coat: copy on the arms (1.9 to 2.8 studs from the root, about 1.8 in front), upright, HeldCat hidden, one copy only, nothing left after drop.
- Note: about 12 cats report a copy bounding box of 1.0 x 0.8 x 1.0 at 0.7 up (a tight loaf) while the rest are about 1.9 tall at 1.7 up (sitting). Both are on the arms; it may be a pose difference worth a look in the screenshot pass.
- Console during the run: "[Carry #1480] copy drawn up to 18 studs off the arms ... a fresh copy held still" appeared on early carries (the code's own guard caught it).

Not covered here (needs two clients or a phone profile): a second player seeing the same cat, walking/jumping/tackled while carrying, phone readability. This run is on code that #1968/#1969 replace; re-run after they merge.

## Raw output
```
[qa] studios=[{"id": "48b1ef13-fced-45e6-ad45-146ec352a509", "name": "CatCafe"}] using=48b1ef13-fced-45e6-ad45-146ec352a509

[qa] --- step 1: execute_luau progress
ALLDONE 75/75
tabby:base rarity=Common serverHeldParts=42
tuxedo:base rarity=Common serverHeldParts=37
ginger:base rarity=Common serverHeldParts=36
smoke:base rarity=Common serverHeldParts=36
binbag:base rarity=Rare serverHeldParts=64
tortie:base rarity=Rare serverHeldParts=53
taxi:base rarity=Epic serverHeldParts=82
maine_coon:base rarity=Epic serverHeldParts=59
void:base rarity=Legendary serverHeldParts=46
neon:base rarity=Mythical serverHeldParts=68
snow:base rarity=Common serverHeldParts=34
cream:base rarity=Common serverHeldParts=36
brownie:base rarity=Common serverHeldParts=42
blue:base rarity=Common serverHeldParts=34
birdwatch:base rarity=Rare serverHeldParts=77
bengal:base rarity=Rare serverHeldParts=48
ragdoll:base rarity=Epic serverHeldParts=45
duckling:base rarity=Epic serverHeldParts=55
blossom:base rarity=Legendary serverHeldParts=54
balloon:base rarity=Mythical serverHeldParts=59
biscuit:base rarity=Common serverHeldParts=36
pepper:base rarity=Common serverHeldParts=48
socks:base rarity=Common serverHeldParts=36
butter:base rarity=Common serverHeldParts=36
munchkin:base rarity=Rare serverHeldParts=98
builder:base rarity=Rare serverHeldParts=59
gardener:base rarity=Epic serverHeldParts=87
postie:base rarity=Epic serverHeldParts=49
gnome:base rarity=Legendary serverHeldParts=69
comet:base rarity=Mythical serverHeldParts=103
moss:base rarity=Common serverHeldParts=42
acorn:base rarity=Common serverHeldParts=36
bramble:base rarity=Common serverHeldParts=42
fern:base rarity=Common serverHeldParts=42
pinecone:base rarity=Rare serverHeldParts=60
forest_cat:base rarity=Rare serverHeldParts=109
toadstool:base rarity=Epic serverHeldParts=88
firefly:base rarity=Epic serverHeldParts=72
old_oak:base rarity=Legendary serverHeldParts=78
wisp:base rarity=Mythical serverHeldParts=56
rusty:base rarity=Common serverHeldParts=42
soot:base rarity=Common serverHeldParts=36
pipes:base rarity=Common serverHeldParts=42
puddle:base rarity=Common serverHeldParts=36
plumber:base rarity=Rare serverHeldParts=62
bubbles:base rarity=Rare serverHeldParts=62
gears:base rarity=Epic serverHeldParts=127
glimmer:base rarity=Epic serverHeldParts=61
bottlecap:base rarity=Legendary serverHeldParts=90
eclipse:base rarity=Mythical serverHeldParts=86
calico:base rarity=Rare serverHeldParts=46
sphynx:base rarity=Epic serverHeldParts=46
midnight:base rarity=Mythical serverHeldParts=133
siamese:base rarity=Rare serverHeldParts=66
persian:base rarity=Epic serverHeldParts=55
aurora:base rarity=Mythical serverHeldParts=63
fold:base rarity=Rare serverHeldParts=53
chonk:base rarity=Epic serverHeldParts=65
marshmallow:base rarity=Legendary serverHeldParts=82
lantern:base rarity=Rare serverHeldParts=56
bellhop_cat:base rarity=Rare serverHeldParts=110
duchess_marzipan:base rarity=Legendary serverHeldParts=67
king_croissant:base rarity=Mythical serverHeldParts=85
sprinkles:base rarity=Epic serverHeldParts=64
maple_muffin:base rarity=Legendary serverHeldParts=146
tabby:gold rarity=Common serverHeldParts=40
tabby:rainbow rarity=Common serverHeldParts=42
binbag:gold rarity=Rare serverHeldParts=62
binbag:rainbow rarity=Rare serverHeldParts=64
taxi:gold rarity=Epic serverHeldParts=80
taxi:rainbow rarity=Epic serverHeldParts=82
void:gold rarity=Legendary serverHeldParts=46
void:rainbow rarity=Legendary serverHeldParts=46
neon:gold rarity=Mythical serverHeldParts=68
neon:rainbow rarity=Mythical serverHeldParts=68

[qa] --- step 2: execute_luau report
ALLDONE FAIL no HeldCat on client
FAIL void:rainbow heldParts=46 heldHidden=true copies=1 copyParts=46 dist=2.46 rel=(-1.5,0.7,-1.8) upDot=0.00 size=(2.3,2.3,2.3) | after drop: copiesLeft=0 heldStill=false
PASS acorn:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.39 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS aurora:base heldParts=63 heldHidden=true copies=1 copyParts=63 dist=2.39 rel=(-0.0,1.7,-1.7) upDot=1.00 size=(1.6,2.1,2.3) | after drop: copiesLeft=0 heldStill=false
PASS balloon:base heldParts=59 heldHidden=true copies=1 copyParts=59 dist=2.62 rel=(-0.0,2.0,-1.7) upDot=1.00 size=(1.1,2.5,2.0) | after drop: copiesLeft=0 heldStill=false
PASS bellhop_cat:base heldParts=110 heldHidden=true copies=1 copyParts=110 dist=2.45 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.1,1.9,2.1) | after drop: copiesLeft=0 heldStill=false
PASS bengal:base heldParts=48 heldHidden=true copies=1 copyParts=48 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.1) | after drop: copiesLeft=0 heldStill=false
PASS binbag:base heldParts=64 heldHidden=true copies=1 copyParts=64 dist=2.32 rel=(0.1,1.6,-1.7) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS binbag:gold heldParts=62 heldHidden=true copies=1 copyParts=62 dist=2.39 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS binbag:rainbow heldParts=64 heldHidden=true copies=1 copyParts=64 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS birdwatch:base heldParts=77 heldHidden=true copies=1 copyParts=77 dist=2.43 rel=(-0.2,1.7,-1.8) upDot=1.00 size=(1.1,1.9,2.4) | after drop: copiesLeft=0 heldStill=false
PASS biscuit:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS blossom:base heldParts=54 heldHidden=true copies=1 copyParts=54 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.9,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS blue:base heldParts=34 heldHidden=true copies=1 copyParts=34 dist=1.89 rel=(0.1,0.6,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS bottlecap:base heldParts=90 heldHidden=true copies=1 copyParts=90 dist=2.44 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.2,2.0,2.0) | after drop: copiesLeft=0 heldStill=false
PASS bramble:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=2.41 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS brownie:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS bubbles:base heldParts=62 heldHidden=true copies=1 copyParts=62 dist=2.45 rel=(-0.3,1.8,-1.7) upDot=1.00 size=(1.1,2.1,2.5) | after drop: copiesLeft=0 heldStill=false
PASS builder:base heldParts=59 heldHidden=true copies=1 copyParts=59 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS butter:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS calico:base heldParts=46 heldHidden=true copies=1 copyParts=46 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.1,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS chonk:base heldParts=65 heldHidden=true copies=1 copyParts=65 dist=2.79 rel=(-0.0,2.2,-1.7) upDot=1.00 size=(1.2,3.0,2.6) | after drop: copiesLeft=0 heldStill=false
PASS comet:base heldParts=103 heldHidden=true copies=1 copyParts=103 dist=2.61 rel=(-0.0,2.0,-1.7) upDot=1.00 size=(1.1,2.5,2.1) | after drop: copiesLeft=0 heldStill=false
PASS cream:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS duchess_marzipan:base heldParts=67 heldHidden=true copies=1 copyParts=67 dist=2.33 rel=(0.1,1.6,-1.7) upDot=1.00 size=(1.2,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS duckling:base heldParts=55 heldHidden=true copies=1 copyParts=55 dist=2.50 rel=(-0.0,1.8,-1.8) upDot=1.00 size=(1.0,2.1,2.0) | after drop: copiesLeft=0 heldStill=false
PASS eclipse:base heldParts=86 heldHidden=true copies=1 copyParts=86 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.9,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS fern:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=2.39 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS firefly:base heldParts=72 heldHidden=true copies=1 copyParts=72 dist=2.52 rel=(0.1,1.8,-1.7) upDot=1.00 size=(1.1,2.2,2.0) | after drop: copiesLeft=0 heldStill=false
PASS fold:base heldParts=53 heldHidden=true copies=1 copyParts=53 dist=2.42 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.2,1.8,2.0) | after drop: copiesLeft=0 heldStill=false
PASS forest_cat:base heldParts=109 heldHidden=true copies=1 copyParts=109 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.2,1.0,1.2) | after drop: copiesLeft=0 heldStill=false
PASS gardener:base heldParts=87 heldHidden=true copies=1 copyParts=87 dist=2.44 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.1,1.9,2.1) | after drop: copiesLeft=0 heldStill=false
PASS gears:base heldParts=127 heldHidden=true copies=1 copyParts=127 dist=1.89 rel=(0.1,0.7,-1.8) upDot=1.00 size=(1.1,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS ginger:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.41 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS glimmer:base heldParts=61 heldHidden=true copies=1 copyParts=61 dist=2.39 rel=(0.1,1.6,-1.7) upDot=1.00 size=(1.2,2.0,2.1) | after drop: copiesLeft=0 heldStill=false
PASS gnome:base heldParts=69 heldHidden=true copies=1 copyParts=69 dist=2.53 rel=(-0.0,1.8,-1.7) upDot=1.00 size=(1.2,2.3,2.1) | after drop: copiesLeft=0 heldStill=false
PASS king_croissant:base heldParts=85 heldHidden=true copies=1 copyParts=85 dist=2.70 rel=(0.0,2.1,-1.7) upDot=1.00 size=(1.6,2.7,2.6) | after drop: copiesLeft=0 heldStill=false
PASS lantern:base heldParts=56 heldHidden=true copies=1 copyParts=56 dist=2.41 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS maine_coon:base heldParts=59 heldHidden=true copies=1 copyParts=59 dist=2.59 rel=(0.0,1.9,-1.7) upDot=1.00 size=(1.3,2.4,2.5) | after drop: copiesLeft=0 heldStill=false
PASS maple_muffin:base heldParts=146 heldHidden=true copies=1 copyParts=146 dist=1.94 rel=(0.1,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS marshmallow:base heldParts=82 heldHidden=true copies=1 copyParts=82 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.3,1.9,2.1) | after drop: copiesLeft=0 heldStill=false
PASS midnight:base heldParts=133 heldHidden=true copies=1 copyParts=133 dist=2.61 rel=(-0.0,1.9,-1.7) upDot=1.00 size=(1.0,2.5,2.0) | after drop: copiesLeft=0 heldStill=false
PASS moss:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=2.38 rel=(0.1,1.7,-1.7) upDot=1.00 size=(1.0,2.0,2.0) | after drop: copiesLeft=0 heldStill=false
PASS munchkin:base heldParts=98 heldHidden=true copies=1 copyParts=98 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS neon:base heldParts=68 heldHidden=true copies=1 copyParts=68 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS neon:gold heldParts=68 heldHidden=true copies=1 copyParts=68 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS neon:rainbow heldParts=68 heldHidden=true copies=1 copyParts=68 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS old_oak:base heldParts=78 heldHidden=true copies=1 copyParts=78 dist=2.48 rel=(0.0,1.8,-1.8) upDot=1.00 size=(1.2,2.2,2.1) | after drop: copiesLeft=0 heldStill=false
PASS pepper:base heldParts=48 heldHidden=true copies=1 copyParts=48 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS persian:base heldParts=55 heldHidden=true copies=1 copyParts=55 dist=2.50 rel=(0.2,1.8,-1.8) upDot=1.00 size=(1.3,2.2,1.9) | after drop: copiesLeft=0 heldStill=false
PASS pinecone:base heldParts=60 heldHidden=true copies=1 copyParts=60 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,2.0,2.0) | after drop: copiesLeft=0 heldStill=false
PASS pipes:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS plumber:base heldParts=62 heldHidden=true copies=1 copyParts=62 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS postie:base heldParts=49 heldHidden=true copies=1 copyParts=49 dist=2.41 rel=(-0.0,1.7,-1.7) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS puddle:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.34 rel=(0.1,1.6,-1.7) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS ragdoll:base heldParts=45 heldHidden=true copies=1 copyParts=45 dist=2.68 rel=(-0.0,2.1,-1.7) upDot=1.00 size=(1.2,2.7,2.4) | after drop: copiesLeft=0 heldStill=false
PASS rusty:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=2.33 rel=(0.1,1.6,-1.7) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS siamese:base heldParts=66 heldHidden=true copies=1 copyParts=66 dist=2.41 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.1,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS smoke:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS snow:base heldParts=34 heldHidden=true copies=1 copyParts=34 dist=2.32 rel=(0.1,1.6,-1.7) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS socks:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS soot:base heldParts=36 heldHidden=true copies=1 copyParts=36 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS sphynx:base heldParts=46 heldHidden=true copies=1 copyParts=46 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.3,1.9,1.9) | after drop: copiesLeft=0 heldStill=false
PASS sprinkles:base heldParts=64 heldHidden=true copies=1 copyParts=64 dist=2.41 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(0.9,1.9,1.8) | after drop: copiesLeft=0 heldStill=false
PASS tabby:base heldParts=42 heldHidden=true copies=1 copyParts=42 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS tabby:gold heldParts=40 heldHidden=true copies=1 copyParts=40 dist=2.42 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS tabby:rainbow heldParts=42 heldHidden=true copies=1 copyParts=42 dist=2.41 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS taxi:base heldParts=82 heldHidden=true copies=1 copyParts=82 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS taxi:gold heldParts=80 heldHidden=true copies=1 copyParts=80 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS taxi:rainbow heldParts=82 heldHidden=true copies=1 copyParts=82 dist=2.43 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS toadstool:base heldParts=88 heldHidden=true copies=1 copyParts=88 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,1.1,1.1) | after drop: copiesLeft=0 heldStill=false
PASS tortie:base heldParts=53 heldHidden=true copies=1 copyParts=53 dist=2.31 rel=(-0.0,1.6,-1.6) upDot=1.00 size=(1.3,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS tuxedo:base heldParts=37 heldHidden=true copies=1 copyParts=37 dist=1.96 rel=(-0.0,0.7,-1.8) upDot=1.00 size=(1.0,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS void:base heldParts=46 heldHidden=true copies=1 copyParts=46 dist=1.90 rel=(0.1,0.7,-1.8) upDot=1.00 size=(1.1,0.8,1.0) | after drop: copiesLeft=0 heldStill=false
PASS void:gold heldParts=46 heldHidden=true copies=1 copyParts=46 dist=2.40 rel=(-0.0,1.6,-1.8) upDot=1.00 size=(1.1,1.9,2.0) | after drop: copiesLeft=0 heldStill=false
PASS wisp:base heldParts=56 heldHidden=true copies=1 copyParts=56 dist=2.45 rel=(-0.0,1.7,-1.8) upDot=1.00 size=(1.0,2.1,2.0) | after drop: copiesLeft=0 heldStill=false

```