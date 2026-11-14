---
name: cat-cafe-catch-controls
description: Derek's 2026-10-27 12:07 round as built by the engineer: hold E to catch, Space presses, Drop cat, SAFE ZONE markings, role labels removed, and the cat uid Guard fix
metadata:
  type: project
---

Derek 2026-10-27 12:07 asked for: hold E to start a catch, circles pop up and Space hits them, missing exits with no cat; a Drop cat button; alleys sectioned off from the cafes with the cafe side safe; floating role labels gone (a Roles section in Upgrades instead); a teleport to cafe button. Split: engineer server and controller, UI thread the screens.

- Uid blocker (laptop Studio run on 775b25c): caught cats could not be placed, sold or renamed because Guard.id refused the hyphen in uids ("fa3848f6-e97"). Fixed in PR #169 (merged, main 7ce682f): Guard.id takes [%l%d_%-], uid maker is CatStats.uidFromGuid, tests/specs/Guard.spec. Saves need no migration. QA adds a "QA edges" block to that spec.
- Catching controls: PR #162 (merged 2026-10-27). Config.CatchHoldSeconds 0.5 on the stray and rescue prompts (hold E). Remote DropCat() up, RateLimiter 1/s: inside a catching area the cat is knocked loose at the feet (Shove.newDrop shover 0, no drop_outcome telemetry); elsewhere it runs back to its own area. UIController forwards UI.events.dropCat (loose lookup) to DropCat. A miss already ended the catch with no cat on main since v0.4.
- UI side: PR #168 merged (Drop button on the carry banner plus G key, My Cafe button firing travel "home", hold fill on the catch card, Space presses). After #162 merges, UI drops baitBowl and showCircles' 4th arg, and changes showGrades to (strayId, grades, success, charmGain) together with the UIController call.
- Role labels: PR #166 (merged) removes the "opens at Tier" BillboardGuis over locked cafe slots.
- SAFE ZONE: PR #171 (merged), WorldBuilder.buildSafeZoneMarks (folder SafeZone): red stripes on both back alleys' inner edge, across the Alley Square arch and the Park gate; SAFE ZONE painted on the cafe side. The shove rule itself (Shove.refusal outside areas) was already in place. Park stripe sits on the Park floor just inside its near wall (S54). SurfaceGui text orientation reasoned correct by the reviewer, not yet seen in Studio.
- UnequipAll: PR #175 (merged). Remote UnequipAll() no args, RateLimiter 1 per 2 s, EquipBest.restAll(profile) clears the caller's spotIds, one refreshPlot and sync; UIController forwards UI.events.unequipAll (loose lookup) for the UI's Pet Sim style inventory.
- Merging: main has an `automerge` label (skill merge-and-publish). Label via MCP issue_write; it merges main in and merges on green. Calling update-branch yourself at the same moment makes it post "Automerge stopped" and drop the label: just re-add it.
- Role outfits F25: PR #159 merged after vfx #164 (see [[cat-cafe-v05-build]]). UI #177 drops baitBowl and the _retiredPaws args and edits the showGrades call.
- Teleport home already existed (Travel "home"); it refuses while carrying.
- Rojo 7.7.1 pin merged in #161 (41d6e00), done by the laptop thread.

**Why:** several threads (UI, QA, reviewer, designer) depend on these contracts; a later thread should not have to reread the PRs.

**How to apply:** check PR state on GitHub before relying on a row; update as each PR merges. Related: [[cat-cafe-v05-build]], [[cat-cafe-ui-state]].
