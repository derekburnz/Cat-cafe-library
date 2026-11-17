---
name: cat-cafe-design
description: Cat cafe design v0.3 to v0.5 (2026-10-26 Gavin round 1, Derek's playtest, 2026-10-27 Gavin round 2): core mechanics, numbers and where the docs live, so threads build from the docs instead of re-asking
metadata:
  type: project
  modified: 2026-10-27T08:05:16.186Z
---

Design docs live in the repo derekburnz/purr-pot under docs/design/cat-cafe/ (source of truth; the old /mnt/project-files/cat-cafe/ mirror was removed 2026-10-27): gdd.md, world-and-feel.md (world, cafe look, For Rent plots, UI patterns), data-model.md (every number, profile, remotes, Config constants), features.md (build order F22 onward, asset and UI lists, QA loop), questions-for-gavin.md (current round), feedback/ (Gavin's answers word for word per round). ui-contract.md is the UI thread's.

v0.3 (PR #27, #31): 5 min day and night; 5 areas by tier (Alleyway T1, Park, Neighbourhood, Woods, Sewer), 10 area-unique cats each (4 Common, 2 Rare, 2 Epic, 1 Legendary, 1 Mythical); net = closing circles judged on the server; rescue = area traps, 10% shiny; bait bowl ready after 600 s (runs offline); carry 1 cat; roles Barista, Waiter, Greeter, Entertainer (favoriteRole 1.5x); tiers 1 to 5 spend coins; shiny 1.5x tips; night income 0.6x; rich customers by day; night food dealer; no trading; audience everyone.

v0.4 (PR #62, Derek's playtest): any Miss ends the catch, all Good or Perfect always catches; +4 charm per Perfect (doubled for Purrfect, none while flags.autoPress, none on a Dropped re-catch). Alleyway = back alleys plus Alley Square (24 spawns, Epic+ in the Square), travel buttons P0, walk 20 / carry 16. Cafes per the sketch, lively, For Rent plots; UI from Grow a Garden, Pet Sim 99, Steal a Brainrot, Bee Swarm, Fisch.

v0.5 (2026-10-27, Gavin round 2, PR #122): patience paws removed; after a Miss the stray sprints fleeStuds 12/16/20/26/32 by rarity at 26 studs/s, rests 1.5 s, unlimited tries, GrabBegin refused while fleeing. Bump becomes Shove: anyone can shove anyone inside a catching area they have unlocked (10 stud knockback, 8 s cooldown, 20 s same target); not during a catch or rescue lock; shoving a carrier keeps the 50% knock-loose and its protections. Shiny gets its own coat per cat; net and bait shiny 5%. Dealer: one stock for every player and server per 10 min window, single weights row, each player buys each slot once. Night: cafe Closed, no customers, cats nap, 60%; night owls removed. Bait bowl on the back step facing the Alleyway. Ranking up spends coins (confirmed). Name stays "Cat Cafe" placeholder. Rich customer roll needs at least one table (N81). v0.5.1 (PR #128, reviewer S44, S45, N84 to N86): the player who missed waits 1 s after the stray stops while others try at once; a shoved player is immune to any shove for 4 s; sprint ends inside roam rects; lock holders cannot shove; a dropped stray stays put during its 8 s owner window.

Round 3 Q1 to Q6 answered 19:20 (v0.8) and the short night (v0.9): [[cat-cafe-v08-night]]; the rest is round 4. Derek's 12:07 round: hold E 0.5 s (CatchHoldSeconds) on Catch and Rescue prompts, circles on Space, DropCat (Drop button or G), SAFE ZONE stripes, no tier labels over slots (Roles section in Upgrades); docs in PR #174.

**Why:** other threads build against these numbers; changing them means updating data-model.md first and logging in docs/decisions.md.
**How to apply:** answer balance or schema questions from data-model.md; check feedback/ and questions-for-gavin.md before asking Gavin anything.

Gold name and themed cats: [[cat-cafe-themed-cats]].

Related: [[game-ideas-doc]], [[cat-cafe-cat-stats]], [[cat-cafe-pr-stack]]
