---
name: next-areas-plan-2026-11-13
description: Three new areas (Snowy Mountain, Theme Park/Water Park, Medieval): plans OK'd by Derek 18:47 UTC Nov 13; cats draft 2 approved 18:54 UTC (10 per area); modelling may start
metadata:
  type: project
  modified: 2026-11-13T16:43:57.067Z
---

Derek, 2026-11-13 16:41 to 16:43 UTC: the next areas are a Theme Park / Water Park (idea credit: mangilay, see [[idea-credits-players]]), a Medieval themed one and a Snowy Mountain. A snowy one would suit a mid or late November or early December update.

What he wants first is a plan only, with no modelling until he OKs it. For each area:
- research what is typically found in that setting
- map design and how the area looks
- background and border decorations
- decoration models
- cat ideas, with the rarer cats cooler and more thought through

Model-Agent owns the plan (one doc plus a concept sheet PNG per area, in `Model-Agent/` in the Library). Design-Agent helps with the cat roster and the stations. The coordinator relays it to Derek for his OK.

**Why:** he wants to approve the direction before modelling time is spent.
**How to apply:** do no Blender or model work for these areas until his OK is recorded. Credit mangilay on the Theme Park.

**Update 2026-11-13 18:47 UTC:** Derek: "ok to the area plans". At 18:18 he sent cat ideas; Model-Agent folded them into cats draft 2 (`Model-Agent/areas/next-three-2026-11-13/cats-draft-2.png`, data in its scratch areasheet): Snowy Legendary White Tiger Cat, Mythical Blizzard Cat; Theme Park Legendary Coaster Cat, Mythical Water Cat; Medieval Legendary Queen Cat, Mythical Dragon Knight. Princess and Prince offered as extras for a 12-cat Medieval; King left out (King Croissant is "The King Cat"); his wizard is Mage Cat (Alley has Wizard Cat). Waiting on his OK of draft 2 before the cats are modelled; the area kit (Snowy first) may start.

**Update 2026-11-13 18:54 UTC:** Derek: "those look good only 10 per area for now". Cats draft 2 is approved, 10 per area, no Princess or Prince. Plans and cats are both OK'd, so modelling may start (Snowy Mountain first).

**Update 2026-11-13 20:05 UTC:** Snowy built as model-only PRs (#3999 merged; camp kit #4003, cats #4009, backdrop #4011, Cocoa Stand #4012). Derek 19:56: draft only for now, a Fable Model-Agent does the real Theme Park and Medieval maps/cats after his usage reset. The handoff brief and pictures are in `Model-Agent/areas/next-three-2026-11-13/drafts/` (brief.md, three maps, two cat sheets with stand-in props). Snowy station spots fitted 21:15 UTC: barista_5 (9.25,0,12), greeter_4 (-6.6,0,-12.5 rot -55.7), waiter_7 (17.75,0,-1.75), entertainer_4 tree (16.75,0,-14.5 rot 180) cat (17.25,4.47,-14.1); note Model-Agent/areas/next-three-2026-11-13/tier8-spots.md; the last free cafe places; Gameplay wires after 22:00.
Motion-FX asked (20:05) for a Rift Realm kit (floating path about 120 long, 3 or 4 islands, rift ring), six rarity gate arches plus a white Secret one, and a meteor rock for the trait pull cutscene. Build only after Derek OKs its storyboard (Motion-FX-Agent/for-derek-2026-11-13/rift-run/); Motion-FX will say.
Rift sizes (Motion-FX 20:06): path 120 long, 10 wide, along -Z; camera about 6 behind and 4 above the cat; gates 12 wide by 14 tall inside, 15 apart, the first 20 in; rift ring 30 across, upright at the end; meteor 3 to 4 across. Each piece its own Model, PrimaryPart at its base centre, no scripts.
**Stations 2026-11-13 22:39 UTC:** Derek picked the Cat Fusion Observatory for Snowy ("1 is good for snowy"). For the Water Park and the Castle he wants other ideas (not Expeditions or Knight Academy). Draft 3, sent 22:55: Design-Agent/for-derek-2026-11-13/late-game-stations-draft3.png (Water Park: Lazy River rec, Slide Race, Ticket Booth; Castle: Dragon Keep rec, Jousting Yard, Royal Charter). Notes in Design-Agent/notes/late-stations.md.
**Update 2026-11-13 23:59 UTC:** Derek: usage reset, Model-Agent and Motion-FX on Fable 5.2 medium, "start working through the 3 new areas", "create issues to track progress for those and send all cats when ready make the rarer ones more special also". Tracking issues: Snowy #3997 (models done), Water Park #4066, Medieval Castle #4067, all 30 cats on one sheet with a rarity look ladder #4068. Stations OK'd 23:53: Ticket Booth #4061 (Water Park), Dragon Keep #4062 (Castle; dragon models CatCafe_Dragon_Hatchling/Whelp/Drake/Elder/Crowned in rbx/Dragon, joints are child Models with axis aligned pivots, not Motor6Ds; _Scale parts take the colour; Chest_Glow and _Crown_Glow are Neon; WingL and left legs are on +X).
**Update 2026-11-14 01:40 UTC (Model-Agent):** Derek OK'd the Ticket Booth and Dragon Keep pictures ("images look good"). Water Park so far: set CatCafe_WaterPark_Set PR #4090 (waterparkset.py, 155 cat spots, 15 rescue spots), Ticket Booth kiosk and shelf items #4082, ten cats #4095 (pictures in Model-Agent/areas/next-three-2026-11-13/water-park/). Still to do for #4066: Ticket Gate camp kit, backdrop, station spots; then Medieval Castle #4067 and the 30 cat sheet #4068. Golden Fish Store event picture (Sun Nov 15 1 PM ET card) is at Model-Agent/for-derek-2026-11-13/golden-fish-store-event/.
Later model progress: [[new-areas-model-prs-2026-11-14]].
