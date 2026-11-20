# The "In this town" trend and its voice

Growth, Nov 20 2026. Short research for Derek's ask (12:49 UTC).

## Answer

- The trend's opener is **"In this town"**. "In this world" is a sister format from the same makers. Both are used, but the name of the trend, the hashtag (#inthistown) and the copy tools all say "In this town".
- The voice everyone uses is an **ElevenLabs AI voice**, a young upbeat American male, sped up about 1.1 to 1.2 times. The best public match is the stock ElevenLabs voice **"Alex, Young American Male"** (id yl2ZDV1MzN4HbQJbMihG). That match comes from someone who rebuilt the format and compared voices by measurement. The original creators have not named their voice, so treat it as "very close", not confirmed.
- Derek's own story kit already asks for an ElevenLabs narrator (voice id skghcThhrhzKre1Ny7M7, model eleven_v4). I could not find that id in public lists, so I cannot say whether it is Alex or another voice.
- **Our videos have not used either.** The cloud has no ElevenLabs key, so every story so far was read by a free stand-in voice (Kokoro "af_bella", female). That is why ours do not sound like the trend.
- **Legal:** using a stock ElevenLabs library voice in our own videos is allowed on any paid plan, which includes a commercial licence (Starter is about 6 US dollars a month, 30,000 credits, plenty for our stories). Do not clone the voice from another creator's video, and do not use the trend's music ("Numbers" by TEMPOREX is copyrighted; we already use our own Cat Cafe music). I could not read ElevenLabs' free plan terms, so assume the free plan is not cleared for a game's marketing.

## The format

- Sentence 1 is one odd rule: "In this town, every lie shows on your wrist."
- Then the cost of the rule, 3 or 4 absurd examples, one unlucky kid ("And me?"), "Until one night...", a twist, and it ends on a cliffhanger. No "like and follow" line.
- One narrator reads everything. No character voices.
- Pace is fast: about 4 words a second. Short ones run 30 to 60 seconds, the big ones 80 to 120 seconds.
- Captions are 1 to 3 words at a time, yellow or white with a heavy black outline.
- Makers: the format comes from @rblxanimates (Instagram; "Blox City" and "In this town"). TikTok has @inthistownrblx. No single creator owns it, and there are now free Claude and Blender kits that copy it.

## Plan to switch

1. Derek gets an ElevenLabs Starter plan and adds its key to the cloud environment as ELEVENLABS_API_KEY (never in chat).
2. I make one 10 second test line in both voices (the kit's own id and Alex), same script, and Derek picks by ear.
3. From the next new story on: the picked voice at about 1.12 times speed, opener "In this town", our own music.
4. This weekend's three videos are already built on the old voice and "In this world". Re-voicing changes the timing, so each one needs a full re-render (about 2 hours each). Derek's call whether to redo them or let them run.

"In this town" also fits the game: the town in the game is Cat Cafe Town.

## What I am not sure of

- Whether the big channels use Alex or a voice that only sounds like it. Only an ear test settles it.
- I could not open TikTok, X or YouTube pages from here, so the voice claim rests on one public rebuild kit plus Derek's kit, not on the creators' own words.
- ElevenLabs' free plan terms (page did not load cleanly).

## Sources

- Rebuild kit that names the voice and settings: https://github.com/Harishisonline/rblx-animates-skill
- The Alex voice listing: https://json2video.com/ai-voices/elevenlabs/voices/yl2ZDV1MzN4HbQJbMihG/
- Format guides: https://ovra.pro/roblox/ , https://ovideo.io/resources/roblox-story-video-generator , https://www.tryzyvo.com/in-this-town-story-video-maker
- Trend round-up: https://www.aprasi.com/blogs/trending-topics/10-best-in-this-town-roblox-stories-ranked-and-explained
- Second free kit (uses "In this world"): https://github.com/nocodehack/nocodehack-roblox-engine
- ElevenLabs pricing: https://elevenlabs.io/pricing

## Free route (added Nov 20 13:06 UTC, Derek: no paid ElevenLabs)

- Free repos that remake the format exist, but none ships the trend voice itself. laSenu/roblox-in-this-town (MIT) uses "a free local text-to-speech voice"; Harishisonline/rblx-animates-skill (MIT) needs paid ElevenLabs; nocodehack/nocodehack-roblox-engine uses Roblox style blips by default with ElevenLabs as a paid extra. A repo that copied the exact voice would be a clone of a paid voice, which we should not use.
- So the free way is a free voice we run ourselves. We already run one: Kokoro (open source, Apache 2.0 licence, commercial use allowed, no account, no cost). Until now I used its female voice. It has young American male voices that are much closer to the trend.
- Test file: free-voice-test-A-to-D.mp4 (same line four times). A = am_puck (upbeat, 121 Hz), B = am_michael (117 Hz, a little slower), C = am_fenrir (excitable, 142 Hz), D = am_eric (youngest sounding, 163 Hz). All at trend pace, about 4 to 4.6 words a second, with the same polish the remake kits use (silence trim, light speed up, presence lift, loudness -14).
- Not used: Microsoft Edge voices (free to call, but not licensed for a game's marketing), XTTS (non-commercial licence), TikTok and CapCut in-app voices (only by hand on a phone, and tied to their apps).
- Other free option that needs a free Google key from Derek: Google AI Studio voices (Puck "upbeat", Fenrir "excitable"). Only worth it if none of A to D is close enough.

## Identical voice (added Nov 20 13:45 UTC, Derek: "for the voice we want it identical")

- Derek's reference: instagram.com/reel/Df1kubCJ-o0 by thedrizzleshow ("In this town, everybody is out partying. Except me"). Measured in the page, first 24 s: narrator pitch mostly 140 to 200 Hz, middle about 170 Hz. Closest free voice by that measure is D (Kokoro am_eric, 163 Hz). Close, not identical.
- Identical means the same ElevenLabs voice. There is no free and legal way to get it:
  - ElevenLabs free plan: "does not include a commercial license and cannot be used for any commercial purpose", and anything shared needs "elevenlabs.io" in the title. Game promo videos are commercial use.
  - Cloning the voice from the reel with an open model would copy a paid voice and someone's work without permission. Not doing that.
- Cheapest legal identical: ElevenLabs Starter, 1 US dollar for the first month then 6 a month (sale page, ends Dec 1), commercial licence included, cancel any time. Our stories are about 350 characters each, so the plan covers far more than we post.
- Still to confirm by ear: that the reel's voice is "Alex, Young American Male". Free preview: https://json2video.com/ai-voices/elevenlabs/voices/yl2ZDV1MzN4HbQJbMihG/
- Built and on hold (voice D, "In this town", Moonstag end card): story-videos-v3/story-2-they-laughed-v5.mp4 and story-3-it-chose-me-v5.mp4. Buffer still holds the v4 videos.
- Re-voicing needs no re-render: story-kit-v3/src/revoice.py fits each new line into the old line's time slot, then assemble2.sh. The same route works for an ElevenLabs voice.

## Nov 20 13:42 UTC: Derek holds the voice

Derek: "for now leave the voices as is while I think about it". No re-voicing. The Friday, Saturday and Sunday videos post with the current voice. The voice D v5 files stay unused until he picks.
