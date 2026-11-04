---
name: cat-cafe-world-layout-v2
description: Cat Cafe world layout v2 (Alleyway behind the cafes, PR #75), area gates, catching v0.4 (#71), cafe life attributes (#85), shells and dressing (#88), client Moments (#91); the contract threads build against
metadata:
  type: project
  modified: 2026-10-27T03:16:58.561Z
---

Derek (2026-10-26 23:03): top priority is a clean, playable game: sketch-like cafes (Cozy Cream), lively cafes, empty plots not dull, Alleyway closer and bigger, Roblox UI conventions, misses must matter, no floating cats (fixed #58).

Layout v2 (PR #75; numbers in Config.World and Layout). Studs, y 0 = floor top. Plot origins |x| 34: sidewalk to 14, garden 14..19, front wall 19..20, back wall 48..49, patio yard 49..59 (fence gate gap plot-local x -11..-5), back alleys |x| 59..89 z -101.5..88, Alley Square x -89..89 z 88..152, walls 10 high, placeholder arches at (0, 87.5) and (+-74, 87.5). Back door plot-local x -8, 6 wide, open from Tier 1 on owned plots; check-in at either door. Woods x -107..-41 and Sewer x 41..107 at z -166..-102, Neighbourhood x -45..45 z 152.5..208.5. 24 alley spawn points; Epic+ spawn only on Square points (#86); tutorial Common waits behind the beginner's cafe. WorldBuilder.clampToArea(info, pos, margin, from) keeps strays on their piece. Area gates (agreed with the asset-artist 2026-10-27): at opening centres Park (0, -101) and Neighbourhood (0, 151.5) 24 wide, Woods and Sewer (+-74, -101) 30 wide; arch models with a ForceField part named Bars under the gate; setGateOpen toggles only Bars.

Catching v0.4 (#71) then v0.5 F40 (PR #130, 2026-10-27): first Miss ends the catch; no paws, unlimited tries; HissAt then the stray sprints Catalog fleeStuds 12/16/20/26/32 at StrayFleeSpeed 26 (roam-rect clamp, raycast stops short of props), rests StrayRestSeconds 1.5, FleeingUntil attribute, GrabBegin "It's running!"; the misser waits StraySelfRetrySeconds 1 more (selfRetryAt[userId], S44). PerfectCharmBonus 4, doubled all-Perfect. CatchSchedule(strayId, circles, windows); CatchResult(strayId, grades, success, charmGain). Server toasts only the forfeit; UI shows the rest via showGrades (S39, #91). NormalWalkSpeed 20, CarryWalkSpeed 16.

Attributes (#85): cafe cat models carry Uid, CatId, Slot (spot id or nap_n), Napping, Rarity, Shiny, Rate, OwnerUserId, tag WorkingCat; up to 4 resting cats nap at NapSpots/1..4. Plots carry OwnerName, TierName, Rate; door anchor tag CafeDoor; remote PlotOpened(position, plotIndex) to all. Client customers carry Order and Served.

Shells (#88): asset-artist ships CatCafe_Plot_Cafe_<Mint|Blush|Butter|Lilac> (by (index-1)%4, placed as "Shell", roof child <asset>_Roof faded while the owner is inside), CatCafe_Plot_Interior, CatCafe_Plot_ForRent, CatCafe_Plot_Tier1..5. Code parts are the fallback. Sign SurfaceGui on SignBoard. WorldBuilder.setDressing(plot, tier): ForRent at tier 0, Tier1..N cumulative.

Alley kit placement (#102, open 2026-10-27): kit arches, 6 building backs per back alley outer wall plus Square pieces (Layout alleyDressing), gates turned 180 deg where the area lies toward -Z, AreaInfo.roam keeps strays 5 studs off dressed walls (rects stay the floors and zones), Sewer manhole at (0, 124) under World.Gates tagged AreaGate whose ManholePrompt TravelService answers like Travel("sewer").

Client Moments (#91 merged, src/client/Moments.luau): Signals the controllers fire and Audio and Effects only listen to (CatchStart, CircleGrade, CatchSuccess, CatchFail, PawLost, Purrfect, CatFound, CheckIn, RankUp, AreaUnlock, Announce, more added on request).

**Why:** several threads build the same world; these names are the contract between them.
**How to apply:** check the live code before trusting the numbers; see [[cat-cafe-v03-build]], [[cat-cafe-ui-state]], [[cat-cafe-pr-stack]], [[cat-cafe-bait-dealer]], [[cat-cafe-night-income]].
