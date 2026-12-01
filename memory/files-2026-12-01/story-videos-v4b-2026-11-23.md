---
name: story-videos-v4b-2026-11-23
description: Nov 23 story video polish (Moon Shadow, Picnic Party, Sunrise Rush): Derek's notes, fixes, Buffer slots, how files reach Buffer
metadata:
  type: project
---
Derek Nov 23 02:23 UTC on the v4 drafts: good ideas, but videos are for people who never played (no "what's the rarest cat you caught" lines); use the hook toolbox (story kit PLAYBOOK section 3: result-first hook line, weird thing on screen in 2 s, reaction close-up by 4 s, then "You see, in this town" rule); nets faced the wrong way; catch animations were weak; the stream jump did not jump and the stream looked like a road; use cooler later game cats, not the same ones every time (secret cat model fine). He said polish all 3 and schedule them in Buffer, Moon Shadow (secret cat) tomorrow.

Fixes live in story kit rbx/v4b.py (copy in Growth-Agent/story-videos-v4b/src): hold_net/net_pose (net grip at origin, pole -Y, hoop opens +Z; pole elevation = arm - tilt), swing_poses + scoop (windup, slam, cat into bag, show), leap (real cat jump), stream + splash (water channel with banks, rocks, reeds, foam), bag_cat. Cats now: Moon uses Wisp; Picnic uses Duckling, Gardener, Birdwatch (the Rare); Sunrise uses Neon (Mythical #FF5E7E), Taxi (Epic), Pipes/Puddle/Soot.

Buffer (all 3 channels, Toronto time): Moon Shadow Mon Nov 23 4 PM; Picnic Party Tue Nov 24 4 PM; Sunrise Rush Wed Nov 25 4 PM. Files reach Buffer from the public Cat-Cafe repo branch claude/project-thread-npg2gn, docs/growth/social/story-videos-v4b/ (fetch raw in the Buffer tab, set on input[type=file] with DataTransfer).
Render trap: a wait loop using pgrep -f "<text>" matches its own bash command line and waits forever; wait on a PID with kill -0.
Related: [[social-video-v3-process]]

Nov 23 12:25 UTC Derek: nets still upside down; open each video with "In this town" or "In this world", never "You see". Fix (v4c): the story kit net must be rolled 180 deg about its pole (v4b.py NET_ROLL, rotation_mode YXZ) so the hoop opens forward and the bag trails back; rest pose is the game's over-the-shoulder hold (ready 40/-85). Derek 13:59 UTC: the pole went through the arm; grip now at (-0.62, 0, -1.3) on the arm pivot (outer side of the fist). The scripts now open "In this town, ...". Moon Shadow v4c is in all 3 Buffer posts (Nov 23 4 PM) from Cat-Cafe docs/growth/social/story-videos-v4c/. Finals are in Growth-Agent/story-videos-v4c/. To swap a Buffer video: open the post's edit, hover the thumbnail, click its X, set the file input, then Save.
Derek Nov 23 15:12 UTC: the net should sit inside the hand, angled forward, with the mesh trailing behind. Shirts "changing colour" were people walking into tree shadow and going black. Fix:
- The grip is at (0, -0.1, -1.3) on the arm pivot (inside the fist).
- ready = (25, -30) and low = (15, -22): the pole points forward and up, and roll 180 is kept.
- woods2's moonfill is 1.3 with no shadow.
Nov 23 19:20 UTC: Derek OK'd the look ("new video looks good"). All three v4c videos are in Buffer at 4 PM ET on all 3 apps: Moon Shadow Nov 23, Picnic Party Nov 24, Sunrise Rush Nov 25. Finals and sources are in Growth-Agent/story-videos-v4c/. Sunrise uses a neutral shadowless fill sun plus a camera-side fill in the hook shots so orange dawn light and the Mythical glow don't turn the pink shirt red. For every future story: give characters a neutral shadowless fill so their clothes keep their colour.
Nov 26 00:40 UTC: Christmas weekend videos made with the same kit (sources in /tmp/claude-0/rs/videos/snow_globe and rainbow_coat; CATCAFE_BLENDER must point to a main checkout for the Christmas models). Finals: Growth-Agent/story-videos-xmas-2026-11-26/ (snow-globe-teaser Fri 4 PM, snow-globe-launch Sat 12 PM, rainbow-coat Sun 11 AM ET). The day line is voiced over the end card so one render serves both snow globe cuts (scr/assemble_sg.sh). Sent to Derek; Buffer only after his OK.
Nov 26 12:25 UTC: Derek OK'd (12:09 UTC); all three are in Buffer on all 3 apps (9 posts): teaser Fri Nov 27 4 PM, launch Sat Nov 28 12 PM, rainbow coat Sun Nov 29 11 AM ET. Files hosted at Cat-Cafe docs/growth/social/story-videos-xmas/ (branch claude/project-thread-npg2gn).
