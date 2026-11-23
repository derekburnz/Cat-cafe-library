---
name: badge-cleanup-5160
description: Nov 17 badge cleanup (#5160, PR #5161): six first-step badges retired, five new ones, badges.sh disable action, what is left on Roblox
metadata:
  type: project
  modified: 2026-11-17T23:46:54.063Z
---

Derek Nov 17 ~23:36 UTC: cut badge bloat, remove First Catch, Home Sweet Home, Fixing Up, Liftoff, Welcome to the Cafe, Grand Opening, add new ones, then reorder.

Code (PR #5161, Closes #5160): six keys removed from Badges.LIST and Config.Badges (ids in a Config comment: welcome 3335628834714920, firstCatch 965821038770402, grandOpening 1259873901887390, firstHome 3818992250915779, firstUpgrade 708647132528539, firstFlight 771736196964132). New keys at id 0: summitCafe (T8), funfairCafe (T9), royalCafe (T10), secretFind, catMaster (100 cats). Badges.EARLY = cozyCafe only. badges.sh/badges.yml gain `disable id,id` (PATCH legacy-badges enabled false; key scope untested).

After merge: badges workflow disable with the six ids (fallback Growth in Creator Hub); Model-Agent makes the five icons; badges create with the five keys (free 5 a day); ids into Config; Growth reorders in Creator Hub (tiers, catching, collecting, social). Related: [[gameplay-engineer-2026-11-17-pm]].
