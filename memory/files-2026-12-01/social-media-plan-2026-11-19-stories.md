---
name: social-media-plan-2026-11-19-stories
description: Nov 19 story video drafts (3), side UI rule for recordings, Moments posted by Derek in app, Buffer only on Derek's say
metadata:
  type: project
---
Nov 19 00:40 UTC: Growth cut 3 story videos (25 to 28 s, af_bella) from Sync's clips with a copy of Motion-FX story.py that adds a per-beat `crop` to cut the side UI out. Files: /mnt/project-files/Growth-Agent/story-videos-2026-11-19/ and PC short-video\ready\story-1/2/3. Awaiting Derek's pick.

Derek Nov 19 00:29 UTC (standing): before every recording hide the side UI with its arrow button. Story archetypes he wants: broke, last money on bowl food, new cat, best cat in the server, others jealous.
Derek Nov 19 00:30 UTC (standing): Roblox Moments he posts himself in the Roblox app once we pick; agents draft videos and push to Buffer ONLY when Derek says to.
Related: [[social-media-plan-2026-11-18]]

Nov 19 01:35 UTC: Derek OK'd all 3 on all 3 platforms. Buffer queue (Toronto time): story 1 Thu Nov 19 4 PM, story 2 Fri Nov 20 4 PM, story 3 Sat Nov 21 11 AM, each on YT Short, TikTok, IG Reel. YouTube description has the game link (roblox.com/games/119569792798199), Gaming category; IG says "(link in bio)"; TikTok game name only (no link under 1k). Derek rule Nov 19 01:27 UTC (standing, all future posts): EVERY description on EVERY platform gets BOTH the game name (Catch A Cat Cafe) and the game link https://www.roblox.com/games/119569792798199, even where the link is not clickable (IG, TikTok). All 9 queued posts updated 01:40 UTC. Derek posts all 3 to Roblox Moments himself.
Buffer video upload trick: fetch the mp4 from raw.githubusercontent (public Cat-Cafe repo, branch claude/project-thread-ifk2r6, docs/growth/social/...) in the Buffer tab, set it on input[type=file] via DataTransfer, dispatch change.

Page video slot (Nov 19 03:35 UTC): Creator Hub Videos page holds one video, 3 uploads a month. Its CSP blocks fetch from GitHub and a DataTransfer onto its file input does nothing, so Derek has to pick the file himself (Downloads\catch a cat cafe\short-video\ready\page-video.mp4).

- Live game icon (matched to Creator Hub Nov 19): Model-Agent/home-thumbs-2026-11-17/drafts/CatCafe_GameIcon_J1_HoldExcalipurr_Blue_1024.png. v3 Play Now end cards must use it (Derek Nov 19).
- Nov 19 device split (onboarding v9): early leaks (bowl hint 10%, cannon 8%) hit all devices; touch-only leaks at first stray and tier 2 to Park. PNG in Growth-Agent/reads-2026-11-19/. Stats PNG script: Growth-Agent/stats-2026-11-19/src/stats_1250utc.py.
- Ads Manager moved (seen Nov 19): use create.roblox.com/advertise/manage; ads.roblox.com/adsmanager returns an error page.
- Bowl hint #5443 (GE: hint missed by joins in a new server's first seconds): baseline loss 10.0% first_move to bowl_hint_seen (last day to 11:00 UTC Nov 19). Switched on 13:33 UTC Nov 19 (new servers only); reads scheduled 19:40 UTC Nov 19 and 13:40 UTC Nov 20; a server-age split needs a custom field from GE.
- Ads: Derek runs the campaigns himself (Nov 19 13:02 UTC). Growth does not manage or schedule ads reads; report ads numbers only when he asks.
- Videos rule (Derek Nov 19 13:06 UTC): his avatar is never the main subject of a shot; first person is fine. Page video exception (13:58): his front-view safezone run with the cat in his arms and the companion running beside him; clear tips, mystery gifts, cat collector and tutorial before cafe shots. Game page video is always real gameplay recorded in Studio; social v3 videos use Derek's roblox-story-kit (Downloads\catch a cat cafe\roblox-story-kit, reviewed and runs in the cloud on CPU Cycles with a STORY_CYCLES patch; copy in /tmp/rs is ephemeral).

- Page video v3 FINAL (Derek OK 19:30 UTC Nov 19): Growth-Agent/page-video-2026-11-19/page-video-v3-FINAL.mp4 (draft 7), Derek uploads it himself. Trait reroll v3 draft1 sent 17:35 UTC, awaiting Derek. The cloud container restarts between turns, so long Blender renders run as 585 s foreground chunks (render.py skips finished shots).
