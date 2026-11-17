---
name: cat-cafe-themed-cats
description: Design side of Derek's 2026-10-27 themed cats and gold naming: favorite roles per themed cat, where the spec lives, and what still has to follow (Gavin Q12, catalog spec, data-model code names after #181)
metadata:
  type: project
---

**Area-themed roster v0.13 (Derek 2026-10-27 23:59, F78, data-model 3d, PR #393 merged 00:12):** a themed cat must be something you could meet in its area. New ids replace, same rarity and role slot: alley binbag Garbage Bag (for calico Pirate), taxi Taxi (for sphynx DJ), neon Jazz (for midnight Wizard); park birdwatch Birdwatcher (for siamese Nerd), duckling Duckling (for persian Fancy), balloon Balloon (for aurora Astro); neighbourhood builder Construction (for fold Painter), gardener Gardener (for chonk Chef), gnome Gnome (for marshmallow Super); sewer plumber Plumber (for lantern Miner). Woods unchanged. Replaced cats have area "spare": never spawn, owned copies stay; Index area tracks use the current ten. Handed to Model-Agent, Gameplay-Engineer, VFX-Agent, UI-Engineer. The role list below is the pre-v0.13 roster.

Asset side (models, props, PropSlot, gold coats, code rename #181): [[cat-cafe-cat-looks]]. This file is the design side.

Spec: data-model section 3 (names, favoriteRole, descriptions, prop rule), section 4 (gold naming note), features F46, decisions.md "themed cats" and "gold cats". PRs #180 (gold in docs) and #185 (themed cats plus Gavin Q7 to Q21) merged 2026-10-27 14:25 UTC (main 9a6da80). The engineer's catalog change is #201. The themed sheet for Q12 is /mnt/project-files/Design-Agent/round3-pictures/Q12-themed-cats.png, drawn on the old body; the asset thread refits the props once Derek picks a new stray body.

Favorite roles chosen by the designer (ids unchanged): Alleyway Pirate waiter, Rocker entertainer, DJ greeter, Bandit barista, Ninja waiter, Wizard barista; Park Nerd barista, Explorer entertainer, Sleepy greeter, Fancy waiter, Fairy barista, Astro entertainer. Commons stay plain breeds with their old names and roles. Each area keeps two or three cats per role.

Still to follow: Gavin may rename them (round 3 Q12, picture is the asset thread's themed sheet). QA's tests/specs/Catalog.spec.luau hardcodes the old names and must move with the engineer's Catalog.luau change. The data-model follows the engineer's gold identifiers since PR #198. Neighbourhood, Woods and Sewer themed cats drafted 2026-10-27 (PR #220, data-model 3c, areas-and-stations.md Part A; ids and roles unchanged, Gavin Q22): Neighbourhood Skater, Painter, Chef, Mail (cap, not satchel, N130), Super, Ice Cream; Woods Scout, Lumberjack, Mushroom, Firefly, Antler, Unicorn; Sewer Miner, Bubble, Steampunk, Diver, King, Dragon. No neck props.

Derek 2026-10-27 23:59 asked for area-fitting themed cats (garbage bag, construction worker, taxi driver); replaced cats go to the spare pool, kept not deleted. Build notes: [[cat-cafe-themed-props]].

**Why:** the engineer and UI build names and roles from data-model; a later designer thread should not re-derive the role spread.
**How to apply:** change a themed cat's name or role in data-model section 3 first and log it; keep the per-area role spread. Related: [[cat-cafe-design]], [[game-ideas-doc]].

Derek 2026-10-27 18:39, on the four themed cat sheets (all 30 cats on the new bodies with props, /mnt/project-files/Model-Agent/themed-cats/): "these models are amazing! keep it up and also keep up the making it so the cats can still be each job without the outfits impeding too much". Approved; Model-Agent's held model PR can go ahead. Standing rule: every themed cat must still read as staff in all four jobs, so a prop replaces at most one role outfit piece (Head prop drops the role hat, Back prop drops the Entertainer cape, Face props clash with nothing).
