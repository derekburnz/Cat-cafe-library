---
name: park-landing-stall-models
description: #4857 Park landing stall, model side: Park set part counts, the light-build switches, PR #5011, why cats are not a win
metadata:
  type: project
  modified: 2026-11-17T01:01:00.051Z
---

#4857 Park landing stall (Gameplay-Engineer owns the issue). Sync's landing burst split: Park.Set 55%, stray cats 26%, Backdrop 12%, RescueSpots 9%. GE's #5008 (merge the stream at landing) made it worse and is closed, so cutting instances is the only lever (GE, 2026-11-17).

Model-Agent PR #5011 (2026-11-17, branch claude/park-set-lighter): CatCafe_Park_SetF85 5,746 to 4,794 instances, 124,872 to 102,788 triangles. How: `areakit.STEMS` (False = flower heads only, sat low) and `parkset.RAIL_GAP` (2.0 = half the hedge rail bars) are set only inside `parkf85.build_set`, so sets that share the builders keep the old look. Stream rail bars 1.2 apart, 7 round the end.

#5011 merged 2026-11-17; Sync's read: worst landing frame 162.6 to 140.0 ms average (-14%), 1,219 fewer instances a flight. Second pass PR #5019 (`parkset.LIGHT`: no pillar plinth and neck, no lamp tip, no stone coursing, low and tall rail bars at RAIL_GAP, flower patches 7 to 9 clusters): 4,794 to 4,535.

Groups left after that, if more is needed: Pillar 288 (42 pillars), WallStone 235, Lamp 189, WallHedge 176, Bench 168, Glasshouse 153, Bandstand 143, Pond 127.

Cats are not a win: CatService already strips Outfit_ attachments from strays; Park Commons are Snow 65, Cream 70, Brownie 65, Blue 87 instances. Cats are plain Parts, so no merge into a MeshPart without a mesh upload. Park backdrop already trimmed (trees 2 balls, firs 2 tiers).

Rebuild one set: bpy python in the session scratchpad, `build_all.py --only CatCafe_Park_SetF85 --out <temp> --docs <temp>` writes the rbx JSON in place; then copy the fbx and glb into exports and patch triangles and rbx_parts in exports/manifest.json and gates.md by hand. Renders need Cycles on CPU (no GPU for EEVEE in the cloud container).

Later passes (2026-11-17): #5019 merged at 4,603 (low and tall rail bars stay 1.0 apart: they are the walk boundary, Review-QA). Pass 3 #5023 merged at 4,401. Pass 4 #5024 at 4,183 (no gold tips on hedge rail, hedge tops every 5 studs, 2 roses a bush, glasshouse lanterns on every other post): Review-QA passed the data, arm only after Sync's Studio look.

Instance facts for any trim: a builder `ring` is one part per segment; a scaled ball exports as Part + SpecialMesh (2 instances), a plain ball is 1; a rail bar with a gold tip is 2.

#5026 (load only your own area, Derek 2026-11-17): audit script found 1,463 models, 240,275 instances, 188,037 stowed server-only; clients keep about 52,238 (walking cats 13,672, decor 6,123, doors 4,025, lawns 2,812, plot signs 2,809). Model-Agent PRs: #5028 (5 more world pieces stowed: Castle and WaterPark IndexBoard, Square_FishFountain, Town_ArcadeCabinet, Town_FeedbackStand), #5030 (only the Alley spawn folder stays Persistent), #5033 (Town backdrop lighter: plain balls). Market stalls (Mystery Market 666, Fish Market 530, Spin Wheel 523, Bellhop 420) have no cheap trim; Gameplay-Engineer takes them off Persistent (#5027). Plot_1 looking 1,350 bigger is just the tester's own Tier 10 cafe.

Other area sets, same idea (2026-11-17, each a LIGHT switch on only inside the F85 or set build_set): Woods #5036 7,552 to 6,319 (pines 3 tiers, a cone exports as 3 stacked bands; fern one blade; palisade flat tops, Review-QA: keep flat), Ruins #5037 8,810 to 7,312 (moss tuft, rubble chips), Sewer #5042 7,162 to 6,584 (light crate stack, wall dressing), Water Park #5043 7,688 to 6,920 (ring stacks, balloons, palms, plushies). Castle #5052 5,365 to 4,761 (palisade flat tops, haystack straws). Looked at and left: Neighbourhood 6,147, Desert 5,436 (both already lean, long tail), Snowy 7,207 (ridges are climbable dunes; only pines 4 to 3 tiers would save about 250). Compare script idea: count Parts by path+properties against main to prove nothing moved.
