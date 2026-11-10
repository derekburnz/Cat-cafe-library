# Stuck cat placements (Animation-Engineer, 2026-10-28)

Derek approved the stuck poses at 12:02 ("it's my ok for everything"). The wriggles are live in main (PR #545):
`Logic.stuckStyle(TrapType)` gives back-end-out (`stuckButt`) for trash_bin, trashcan, garbage_bag, shed,
hollow_log, drain_pipe and grate, and upside down (`stuckFlip`) for tree, gutter and bramble_bush. Where the cat sits
and which way up is the server's, so these numbers go into Layout and WorldBuilder (Gameplay-Engineer's files).

All numbers are 12-number CFrames as `Layout.stuckPoses` already uses: x, y, z, then the rotation by rows. The cat
model faces -Z with its pivot under its feet. Fitted on the current models and v3.2 sets with the preview
(`assets/cat-cafe/anim/preview/scenarios.luau`, the `stuck*` scenarios; `trapSet` reproduces `setTrap` exactly).

## 1. Prop traps: replace these four `Layout.stuckPoses` entries (prop pivot space)

```lua
-- Nose first into the bin under the open lid: back end, back legs and tail out of the top.
CatCafe_Alley_TrashBin = { 0, 2.55, -0.57, -1, 0, 0, 0, 0, 1, 0, 1, 0 },
-- Diving nose first into the bag pile, back end up and the back legs off the ground.
CatCafe_Alley_GarbageBags = { -0.4, 0, -0.45, -1, 0, 0, 0, 0.9063, 0.4226, 0, 0.4226, -0.9063 },
-- Hanging upside down under the shakeable branch, all four paws round it, facing the tip.
CatCafe_Park_RescueTree = { -2.2, 4.1, 0, 0, 0, 1, 0, -1, 0, 1, 0, 0 },
-- Nose first into the can under the lid, back end out of the top.
CatCafe_Park_TrashCan = { 0, 2.05, -0.65, -1, 0, 0, 0, 0, 1, 0, 1, 0 },
```

(Main's current TrashBin and TrashCan rotations point the nose up, not down, despite their comments.) The three
graybox stand-ins (StuckTree, StuckBox, Drainpipe) can stay as they are.

## 2. Traps built into an area set: a new table by TrapType (spot space)

A set trap has no prop, so today the cat sits upright right at the spot. Apply a pose per trap type on top of the
spot, the same way the prop poses go on the prop:

```lua
-- Where the stuck cat's pivot sits at a trap built into an area set (setTrap), in the spot's space: the spot at
-- (x, floor + y, z) turned by rotY, the set's turn plus the piece's. By TrapType.
Layout.setStuckPoses = {
	shed = { 0, 0, 0.75, -1, 0, 0, 0, 1, 0, 0, 0, -1 }, -- head first through the jammed door (+Z), back end out
	gutter = { 0, 1.25, 0.1, -1, 0, 0, 0, -1, 0, 0, 0, 1 }, -- on its back across the gutter, head over the front edge
	hollow_log = { 3.5, 0.5, 0, 0, 0, 1, 0, 1, 0, -1, 0, 0 }, -- head first into the open end (+X), back end out
	bramble_bush = { 0, 3.9, 0, 0, 0, 1, 0, -1, 0, 1, 0, 0 }, -- on its back on top of the bush, legs up
	tree = { 0.5, -0.55, 0, 0, 0, 1, 0, -1, 0, 1, 0, 0 }, -- hanging under the tree house branch, facing its tip
	grate = { 0, 0.45, -0.57, -1, 0, 0, 0, 0, 1, 0, 1, 0 }, -- nose down through the grate, back end up
	drain_pipe = { 0, 0.55, 0.5, -1, 0, 0, 0, 1, 0, 0, 0, -1 }, -- head first into the mouth (-Z side), back end out
}
```

WorldBuilder (around line 1281, the rescue spots loop), the no-prop branch:

```lua
local catAt = base
if prop ~= nil then
	place(prop, base, rescueFolder).Name = name .. "_Trap"
	local pose = Layout.stuckPoses[prop]
	if pose ~= nil then
		catAt = base * poseCFrame(pose)
	end
else
	local pose = Layout.setStuckPoses[point.trap]
	if pose ~= nil then
		catAt = base * poseCFrame(pose)
	end
end
```

Each pose fits both spots of its trap type (the two sheds, gutters, logs, brambles, grates and drain pipes are the
same piece; checked both). `tree` here only ever meets the Woods' tree house branch, because the Park's trees are
props and keep `stuckPoses`. A graybox build without the set art would put the cat by these poses with no piece
around it, the same as today's upright cat with nothing around it.

## What a player sees

Bin, can, bags, shed, log, pipe and grate: the back half sticks out, the hips wiggle, the back legs paddle and the
tail is up. Park tree and tree house branch: hanging upside down under the branch with the legs pedalling. Gutter:
upside down across the gutter, face hanging over the front edge towards the street, legs pedalling above. Bramble:
on its back on top of the bush, legs pedalling. The red "!" (VFX #427) uses the cat's bounding box top, so it still
sits over every one. Check clip: stuck-placements.mp4 in this folder.
