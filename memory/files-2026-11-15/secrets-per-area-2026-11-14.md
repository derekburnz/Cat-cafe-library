---
name: secrets-per-area-2026-11-14
description: Derek 15:02 UTC Nov 14: one Secret cat per area (10), Secret Index tab, issue #4221; plus Design-Agent part 2 admin server progress
metadata:
  type: project
  modified: 2026-11-14T15:08:03.632Z
---

- Derek 15:02 UTC Nov 14: one Secret per area, 10 total, separate Secret tab in the Index. Issue #4221 (labels design, gameplay, ui, model). Follow-up after Sunday, never delays it.
- Roster (Model-Agent, drafting the 7 new; names stay out of the public repo until each ships): Alleyway Cafe Ghost, Park Lucky Clover, Neighbourhood Glitch, Woods Moonstag, Sewer Ooze, Desert Djinn, Ruins Phoenix, Snowy Mountain Nebula, Water Park Abyss, Castle Excalipurr.
- Rules: odds unchanged (rolled Mythical turns Secret 1 in 100); wild and rescue give the area's own; bait picks among the tier's open areas' Secrets; Secret rolls only once its model exists; owned Secrets kept. Gameplay-Engineer does the server (`secretArea`, Catching.secret by area); Design-Agent does the Index tab and switches Secret Hunt to the area's Secret.
- Tab: 4th tab "Secret", one card per area, found real look, unfound black shape "???", locked "Tier N", missing model "Coming soon", header "3 / 10 found" (showing the total is pending Derek; recommended).
- Spec and picture: Design-Agent/secret-per-area-2026-11-14/.
- Derek 15:12 UTC: the 10 Secrets are their own update event, Sat Nov 21 20:00 UTC (Growth plan: Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md, tab copy secret-tab-copy.md). Secret tab due Wed Nov 18. Switch `secretAreas` (Catching.SECRET_AREAS_FLAG); GE's server PR #4222 gives CatDef.secretArea and Catching.baitAreas. Every event teases the next: branch claude/next-event-tease (local 59b231882) re-shows the Notify Me card within 2 min of a party/admin end; Growth sends the Secrets Roblox Event id for Config.UpdateEvents before Sunday.
- #4210 Spin fix 73f68d95d pushed, Review-QA PASS; arm after #4204 merges and retarget to main.
- Part 2 admin server (wt-ae2, claude/admin-events-2, unpushed until after 22:00 UTC): Secret Hunt committed 8254a248f (CatService huntTick, HuntCat attribute, secretFound, 100 fish to all on last find, telemetry secret_hunt_found). Fish Fountain and Crate Drop committed 19d23db52 (AdminDropService; AdminFish and AdminCrate attributes, LandsAt). Switch the hunt to the area's own Secret once #4222 merges.

**Why:** later threads continue without re-asking Derek.
**How to apply:** build the tab after GE's server PR; keep the dark-shape rule for anything outside the game.

Related: [[secret-cats-dark-shape-rule]], [[design-agent-2026-11-14-afternoon]], [[admin-events-lane]]
- #4227 (spawn pop-ups one by one plus area bubbles): Design-Agent's client half on claude/area-rare-bubbles (local c45ed324b, 5decfb4cc, push after 22:00 UTC). Reads ReplicatedStorage attribute "AreaRares" = JSON {areaId={m=,s=}} (RareBubbleLogic); GE's server must write that name and shape. Pictures: Design-Agent/spawn-popups-2026-11-14/cannon-area-bubbles-phone.png and -pc.png. Growth told: UpdateEvents gets devices Nov 18 then Secrets Nov 21 once ids arrive; Design-Agent takes the Thanksgiving spec once Derek picks.
- Notify Me list (Config.UpdateEvents), branch claude/next-events-list (local, push at 22:00 UTC Nov 14, merge first): Sun Nov 15 id 3176510604057903700 "3 NEW WORLDS", Wed Nov 18 devices 6810389993696133776, Sat Nov 21 Secrets 8700676156604678758. The ask card fits about 50 characters on a phone (gate scene EventAskLong). #4224 console hint strip on claude/gamepad-hints (on GE's #4226). Bubbles now on GE's shared/AreaRares (#4228).
- Harvest Hollow (limited area, Wed Nov 25 to Sun Dec 6, Growth's plan, waits on Derek's OK): Design-Agent spec draft at Design-Agent/harvest-hollow-2026-11-14/harvest-hollow-spec.md (Stall 480 pumpkins total, Feast Pie start goal 30,000). PR bodies for all of Design-Agent's 8 local branches drafted in its scratchpad (lost if the session ends: rewrite from commit messages).
