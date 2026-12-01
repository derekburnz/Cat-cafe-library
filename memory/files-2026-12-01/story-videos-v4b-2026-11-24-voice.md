---
name: story-voice-voicebox-2026-11-24
description: Derek Nov 24 wants story narration from open-source Voicebox in the "In this town" trend style; the cloud blocks huggingface.co
metadata:
  type: project
---
Derek, Nov 24 13:06 and 13:09 UTC: use the repo github.com/debpalash/voicestudio (VoiceStudio, AGPL; its OmniVoice model is from k2-fsa on Hugging Face) and the popular "In this world" story voice.

Unblocked Nov 24 13:40 UTC: a new thread on the unrestricted Default environment downloaded OmniVoice and rendered 3 Voice design takes (seeds 42, 13, 21; settings and render.py in Growth-Agent/voice-test-2026-11-24/voicestudio/). Old Growth sessions still can't reach huggingface.co; re-voicing must run in a new environment session. CPU render is about 1 min per 10 s line. Derek 14:34 UTC rejected all 3 takes (not the trend voice). Found: trend voice is ElevenLabs Alex (library id yl2ZDV1MzN4HbQJbMihG; some use Adam); VoiceStudio has no Alex preset; we won't clone it. Trend reels measure F0 181 to 203 Hz and ~257 wpm (our takes were 93 to 116 Hz). Offered Derek: ElevenLabs Starter $6/mo for real Alex (recommended) or higher, faster designed voices.

Plan once the models can download: use VoiceStudio Voice design to describe a young, upbeat American male narrator. Do not clone the ElevenLabs Alex voice from clips, because that copies a real voice actor without consent.

Stopgap: 6 Kokoro male samples (am_puck, michael, eric, liam, adam, fenrir, at 1.12x) are in Growth-Agent/voice-test-2026-11-24/ for Derek to pick from.

Related: [[story-videos-v4b-2026-11-23]], [[social-video-v3-process]]

Nov 24 14:50 UTC Derek: thinks it's ElevenLabs Adam sped up, reference reel instagram.com/reel/DfSnSHxSn5p (needs login, couldn't fetch). Told him Adam is built from a real voice actor, so no cloning; offered ElevenLabs Starter for real Adam. Round 2 (higher, pitch +3 st) and round 3 Adam-style (deep, speed 1.25; D seed 17 middle-aged low) are in voicestudio/round2 and round3-adam-style. Awaiting his pick.
Nov 24 14:57 UTC Derek: target is a high-pitched kid-sounding voice (trend started by TikTok @larpniverse, Nov 13; no public source names his TTS voice). Round 4 kid takes (G female-child s3 186 Hz, H teen s7, I boy s8 +6 st) in voicestudio/round4-kid. OmniVoice male voices cap near 130 Hz; child seeds often garble (check with Whisper).
