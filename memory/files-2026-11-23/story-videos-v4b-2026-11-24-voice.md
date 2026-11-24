---
name: story-voice-voicebox-2026-11-24
description: Derek Nov 24 wants story narration from open-source Voicebox in the "In this town" trend style; the cloud blocks huggingface.co
metadata:
  type: project
---
Derek, Nov 24 13:06 UTC: try the open-source ElevenLabs alternative (he said "voicemod"; read as Voicebox, github jamiepine/voicebox) and use the popular "In this world" story voice.

Blocker: the cloud proxy blocks huggingface.co, modelscope and hf-mirror, so Voicebox's models (Qwen3-TTS, Chatterbox) can't download. Derek was asked to add huggingface.co in Project settings, under a new cloud environment's Allowed domains. Kokoro (already in /tmp/claude-0/kokoro) still works.

Plan once the models can download: use Qwen VoiceDesign to describe a young, upbeat American male narrator. Do not clone the ElevenLabs Alex voice from clips, because that copies a real voice actor without consent.

Stopgap: 6 Kokoro male samples (am_puck, michael, eric, liam, adam, fenrir, at 1.12x) are in Growth-Agent/voice-test-2026-11-24/ for Derek to pick from.

Related: [[story-videos-v4b-2026-11-23]], [[social-video-v3-process]]
