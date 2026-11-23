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
