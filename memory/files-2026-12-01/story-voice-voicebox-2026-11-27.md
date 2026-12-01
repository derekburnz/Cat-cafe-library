---
name: story-voice-voicebox-2026-11-27
description: Nov 27 Adam vs Alex check for the "In this town" trend voice, plus takeaways from Derek's 3 YouTube tutorials
metadata:
  type: project
---
Nov 27 23:30 UTC. Measured F0 (crude autocorrelation): Adam preview 115 Hz; Adam +3 st "Alien" 137; +5 st 152; +7 st 167; Alex preview ~200; larpniverse newest reel ~158 (under music); older trend reels 181 to 203.
Crealix AI tutorial (YouTube FeDvB0Pcytk) says these channels use ElevenLabs Adam plus an "Alien" Voice FX (higher, wobbly). The rblx-animates kit on GitHub writes that FX as ffmpeg asetrate=44100*1.1892,aresample=44100,atempo=0.8409,vibrato=f=5.5:d=0.08 (+3 st). The RandomAI video (uIqUz_-RrlQ) says: any voice sped up and pitched up in ffmpeg. fwjelaa (OeJweDDKgQg) uses fish.audio's "Roblox Rant" community voice (skip it: it's a community clone).
Samples are in Growth-Agent/voice-test-2026-11-27/. ElevenLabs Free = 10k credits/mo, non-commercial; Starter $6/mo ($5 yearly) is commercial; Creator $8.25/mo first year in the Black Friday sale until Dec 1. Adam is a premade voice, so it works on Free; Alex is a Voice Library voice and needs a paid key over the API.
Related: [[story-voice-voicebox-2026-11-24]]
Nov 27 23:45 UTC: Derek's reference is larpniverse partying video 7707635922652630285 (median about 153 Hz, noisy). Kit change: story-kit-v3/src/kokoro_voice.py now takes --voice --pitch (semitones) --wobble (vibrato depth); voice_run.py (ElevenLabs path) takes --pitch --wobble too. Kokoro am_adam +3 with wobble 0.08 = 150 Hz, the closest. Party-line samples are in voice-test-2026-11-27/party-line/. ElevenLabs Adam itself needs Derek's account: he generates the line on the free plan, or he adds ELEVENLABS_API_KEY as an environment secret for tools/eleven.py.
Nov 30 00:43 UTC: Derek asked for a slightly higher voice, so it is now +4 st (kokoro_voice.py default 4.0). Older voice.wav files get +1 st with asetrate+atempo, which keeps the timing.
Nov 28 23:45 UTC: DEREK PICKED the Kokoro am_adam +3 st wobble 0.08 sample ("pretty much is the correct one"). It is now the kokoro_voice.py default. Snow globe launch and rainbow coat were re-voiced and re-rendered (Growth-Agent/story-videos-xmas-2026-11-26/*-adam.mp4, repo commit 5796395c) and swapped into all 6 Buffer posts (Sun Nov 29 12 PM, Mon Nov 30 4 PM ET). Bella backups are in videos/<slug>/audio_bella_bak.
