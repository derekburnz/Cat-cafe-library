---
name: cat-cafe-cat-bodies
description: Cat bodies A (walk), B (sit) and S (work, Derek 11-02), the S server-poses/client-idles contract, Entertainer pose options
metadata:
  type: project
  modified: 2026-11-02T21:43:21.084Z
---

Derek's picks 2026-10-27: A walks, B sits (paw pose is a paw lick, manifest `lick`; loaf and sleep are code poses of A). Moving pieces are separate Models pivoted at hinges named <Cat>_<Piece> (LegF1/LegF2/LegB1/LegB2, Eye1/Eye2, EarL/EarR); pose values live in the manifest. W mouth is the default on every cat. Bodies A and B merged in #259.

Working pose 2026-11-02 12:02 UTC: Derek picked S (chibi standing worker holding the role prop). Model-Agent #826 built 120 _Work models (arms _LegF1 left, _LegF2 right, pivoted at the shoulders; _Held_Barista/_Held_Entertainer in LegF2, _Held_Waiter in LegF1, greeter none). The SERVER poses them (GE #833, CatDress.WORK_ARMS from manifest cat_poses.work_<role> angles_roblox_deg) because far cats get no Effects. Client (Animation-Engineer #832, merged): Pose.kindOf "work", Logic.workIdle on top (arm and held swings under 15 degrees), no pom-pom on S, standing doze, CafeWalk rears up from S.

Mouths hidden on B and S (Derek 19:34): the exporter's unfight pass pushed the muzzle over nose and mouth; Model-Agent fixing on branch assets/cat-mouths.

Entertainer (Derek 19:34: mic at hip with the other paw waving "looks off"): Derek picked A at 20:07 (LegF2 18,84,30 mic under chin; LegF1 9.9,-1,-5.9 paw down swinging 10 degrees on the beat). Clip /mnt/project-files/Animation-Engineer/entertainer-mic-options.mp4. All merged 11-02 21:14 to 21:35: #901 (mic rebuilt, 15 degree lean, handle shortened to 0.23 so the ball sits 0.057 under the head; the nod needs that room), #903 (WORK_ARMS), #898 (idle). Live in version 166 (21:37). Mouth fix is on main too. Still open: an in-game look at an Entertainer.

**Why:** these bodies replace the cat mesh for all 20 cats plus gold.
**How to apply:** keep Body/Head/Tail, floor pivot, Outfit_ attachments and Scale; any arm-pose change needs Model-Agent's manifest plus cape clip sweep, GE's WORK_ARMS and Animation's workIdle together. See [[cat-cafe-cat-looks]].
