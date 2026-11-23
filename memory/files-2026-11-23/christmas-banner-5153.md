---
name: christmas-banner-5153
description: Christmas Event banner (#5153, Nov 17 2026): files, asset ids, how it was built
metadata:
  type: project
---
Derek asked Nov 17 23:21 UTC for a new Christmas Event banner. Made by Model-Agent the same night.

- Library: `Model-Agent/christmas-event-2026-12-12/` (1920x1080, 1200x1200, 1024x576 poster, src/scene.py + poster.py + spec.txt, README with rebuild steps). Copies in /mnt/project-files/Model-Agent/christmas-event-2026-12-12/.
- Event page thumbnail: rbxassetid://121192223336984, set by Growth on event 3056428113926947439 at 23:32 UTC.
- In-game poster: rbxassetid://94241918927083, sent to Gameplay-Engineer for Config.UpdateEvents.
- Game repo PR #5156 (pictures only) adds both PNGs under assets/cat-cafe/ui/update-posters/ and closes #5153.
- Scene: real rbx models (StoneFireplace, FiresideRug, GiantSnowGlobe; cats HotChocolate, Elf, SnowBoots sitting, Flurry standing) plus a procedural tree, gifts and floor. Text "CHRISTMAS EVENT", "Holiday update", "DEC 12 TO JAN 3".

**How to apply:** reuse scene.py (cut4-based, needs a bpy venv) for later Christmas art so it matches.

**Hype switch (Derek 23:59 UTC Nov 17, issue #5174):** hype Christmas, not Harvest Hollow (Harvest opens Nov 25 quietly, no ads, no @everyone, no tease). Description NEXT line is Christmas since 00:05 UTC Nov 18. GE drops Harvest from Config.UpdateEvents and adds poster 94241918927083 to the Christmas entry.
- Next group post lines (Christmas tease, cat follower with player credit kept out of the public repo): Growth-Agent/group-posts-next/next-post-lines.md.
- Nov 18: event "Cat Follower & Bug Fixes" 3875130236888810070 (Derek ask 09:58 UTC), public, moved 13:52 UTC to 16:00 UTC Nov 18 to 16:00 UTC Nov 25 (follower not confirmed live at 13:50). GE confirmed 15:34 (v947). Group post with notify went out 16:32 UTC (image fetched from rbxcdn 768x432 thumbnail of 94906450788793 into file input via DataTransfer). Detail page first thumbnail 91972994327579 added 16:37 UTC (assetdelivery v2 blob, upscaled canvas, set via input React onChange), made in Creator Hub (names over ~25 chars are refused). Picture v2 rbxassetid://94906450788793 (13:00 UTC Nov 18, old 109376511130113 retired), group post picture v2 1200x1200 rbxassetid://120804959963520, in-game poster 98774231410598 (PR #5213). Group post 14:00 UTC (send_later).
- Nov 18 16:49 UTC: Christmas Roblox Event 3056428113926947439 moved to Dec 1 20:00 UTC to Jan 3; Harvest event 2956295611862876771 set private; description NEXT line says Tue Dec 1; pack Growth-Agent/christmas-2026-12-01/.
