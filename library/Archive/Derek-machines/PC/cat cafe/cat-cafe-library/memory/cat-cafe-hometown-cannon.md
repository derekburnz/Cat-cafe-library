---
name: cat-cafe-hometown-cannon
description: Hometown hub and Cat Cannon (Derek 2026-10-28 13:39 to 13:42), F84 and F85, spec in hometown-cannon.md, decided by Derek 14:05; 14:09 all five areas incl. the Alleyway moved out
metadata:
  type: project
  modified: 2026-10-28T13:48:10.052Z
---

Derek 2026-10-28 13:39 to 13:42 (in Model-Agent's thread): a separate hometown with the cafes and markets, a cannon in the middle that fires you to an area with a cloud cutscene hiding the teleport (same server); a small safe camp at each area's start where a carried cat counts as caught, with a cannon back (Derek leans to cannons for all transport); still block teleporting home while holding a cat; areas bigger, rectangular, longer paths, rescues deep, so carriers get tackled more.

Spec by Design-Agent, docs/design/cat-cafe/hometown-cannon.md (PR #559, proposed, 13:55):
- F84: the four wild areas move 2000 studs out with current sets; the town's gates close; the Cat Cannon replaces the fountain; LaunchCannon(cannonId, destination), 3 s flight (boom 0.5, clouds 1.4 to 2.4, server move at 1.9, land 3.0); camps CampDepth 30 with landing pad, check-in on entry, camp cannon (Town Square first), Index Board, respawn; Home and Alley refused while carrying, 1.6 s cloud hop from wild areas; Areas button becomes Cannon; night sweep by cloud hop; no launch in the 15 s dusk warning; no save change.
- F85: long rectangles, Park 120 x 340, Neighbourhood 180 x 460, Woods 160 x 520, Sewer 120 x 600; carry home 27 / 36 / 41 / 47 s; three quarters of traps in the far half.
- Alleyway stays behind the cafes (recommended); option on Derek's card to make it a fifth cannon area.
- Revised 14:00 (PR #560) from QA, VFX and UI notes: 17 landing spots per pad (town pad at the cannon's foot), sweep skips Launching or CloudHopAt characters, camp safe edge = fence line = check-in rect, drops within 2 studs of a camp move out, CloudHopAt/CloudHopTo, CampCheckIn event, Muzzle/Fuse/Drop attachments, tunnel tints from paw path colours; picker lists only open areas (Derek's #358 call), card line "Coins x1.5 · 7/10 cats".

**Why:** one flight for every trip is less to build than cannons plus portals; long exposed carries give the tackles Derek wants without changing the tackle.

**Decided 2026-10-28 14:05:** Derek "looks good finish up with current updates and push most recent version to roblox" after the coordinator pointed him at the card; option 0, Alleyway stays behind the cafes. Holds released in all threads 14:07; positions sent to Tutorial-Agent. Follow-ups #564 (card line "7/10 cats" without coins, cloud glide, Animation-Engineer owns the launcher camera, F84 camps reuse old gates at their width, Seat and _Turret) merged; #566 folds F84 into data-model v0.13.17 (sections 9, 10c, 13, 15, 16, 17).

**Corrected 14:09 to 14:10:** Derek "no alleyway should move also all locations should move", "cannon should be in town square", Areas button becomes Cannon and teleports you to the cannon's front. So the Alleyway is a fifth cannon area at (-1400, -1400) (two lanes as one set, camp north); back alleys become cafe back yards (bait bowl stays); town is all safe; Alley button and Travel alley gone; Cannon button jumps to the nearest cannon's front (town or own camp), refused while carrying; cannon opens at Tier 1 with a first-flight hint. All in #566 (v0.13.17).

**How to apply:** F84 is go; F85 long sets follow one area at a time. Spec questions go to Design-Agent.

Related: [[cat-cafe-town-layout-v3]], [[cat-cafe-bigger-areas]], [[cat-cafe-tackle]].
