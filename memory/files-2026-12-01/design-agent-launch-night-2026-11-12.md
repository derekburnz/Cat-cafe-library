---
name: design-agent-launch-night-2026-11-12
description: Design-Agent after the 22:00 UTC launch: builds it took on, Picnic Treats, pool at spawn, trait card, Epic tier due, local check tools
metadata:
  type: project
---

Derek 22:11 UTC: all hands on fixes for the update; 22:33 UTC: keep grinding through issues and PRs not part of the events. Design-Agent now also builds client UI when asked by the coordinator.

- PR #3716 (Design-Agent): Mystic Pool ring 8 to 6.5 studs (WalkUp.POOL_RADIUS) and SAFE ZONE words off rings (#3706); cafe rest banner built (#3701: CafeRestZone attribute, RestBannerLogic, RestBanner, Toasts:pin). Needs a Studio look for the world part.
- #3715 (Gameplay-Engineer builds): Mystic Pool moves to spawn with a restart at 9:30 PM Toronto (02:30 UTC Nov 13). Design-Agent's Park station draft "Picnic Treats": basket model reused, free pick every 4 h holding 1, player chooses Money, Swift or Lucky Potion. Pick: pool opens to everyone past the tutorial; free Trait Token every 12 h stays with the pool.
- #3717: cat detail card shows the trait (with Cats menu rework #3647).
- Trait odds since #3712: Common 35, Uncommon 30, Rare 20, Legendary 10, Mythic 5; Mythic colour #FF5E7E. Derek wants an Epic tier and new traits: Design-Agent owes Epic numbers and 2 or 3 Epic traits in trait-station.md by Friday 2026-11-13 14:00 UTC (Gameplay proposes 30/25/18/12/10/5).
- Mouse Dash rules changed tonight (empty tap costs a heart, 2 minute clock): mouse-dash.md needs a touch when Gameplay sends numbers. new-activities.md line 21 needs BinFirstEase speed 1 (PR #3705).
- #3700 pick a cat menu: Gameplay asked Design-Agent to build it.

**How to apply:** local checks without Studio live in games/cat-cafe/tools/cloudcheck: `node analyze.mjs --tests`, `node run-tests.mjs --filter X`, `node uigate.mjs --profile smallphone --scene Name --out dir` (writes SVGs to look at). StyLua is not installed here: StyLua sorts requires alphabetically and wraps at 100 columns; Motion-FX-Agent can run it. This thread has one branch, so wait for a PR to merge before starting the next, or put related fixes in one PR.

Later that night (about 23:20 UTC): badge order settled by Design-Agent under Derek's "go with your recommendations" (#3618, `docs/design/cat-cafe/badges-order.md`): 28 badges, 6 new (Home Sweet Home, Fixing Up, Liftoff, Corner Cafe, Sunstone Cafe, Wonder Cafe), made over two days inside the free 5 a day; icons from Model-Agent, code from Gameplay. #3647 closed (Cats menu sort was already live, PR #3649). #3722 (slow start-up) claimed by Design-Agent: the Cat Index tiles build 4 a frame from 3 s after start instead of during start. CI queue ran 40 minutes or more per PR that night; one branch per thread means work piles into the next PR while one waits.

Nov 13 about 01:50 UTC (#3694 achievements): PR #3749 merged slice 1 (59 achievements). PR #3767 (prizes by line) passed review, auto-merge on. Next PRs queued on local branches: wn-refresh-1113 (ten What's New rows, #2718) and ach-s3 (section 3: ten flag-gated achievements, 69 total, six new stats counters with no save version bump; plus chat titles for Cat Legend, Steady Hands, Devoted, Week Champion, Gold Rush via ChatTags.ACHIEVEMENT_TITLES). a_pet25 waits for the petCats server build. CI's StyLua checks only src, not tests.
