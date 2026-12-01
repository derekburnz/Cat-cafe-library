# VoiceStudio narrator takes, Nov 24 2026

Engine: VoiceStudio (github.com/debpalash/voicestudio, AGPL), OmniVoice model k2-fsa/OmniVoice (snapshot 3fc979d1), Voice design mode (no cloning, no reference audio), run on CPU.
Line: "In this town, a Secret cat with glowing antlers only comes out under a full moon. Last night, it ran right past me in the dark woods! And it was three times faster than me!"
Common settings: language English, speed 1.1, num_step 32, guidance_scale 2.0, t_shift 0.1, denoise on, postprocess on. Seed sets random, numpy and torch before generate. Length 9.4 s each.
The .m4a files are loudness matched to -16 LUFS for phone video; the .wav files are the raw renders.

| Take | Instruct | Seed | Median pitch | Note |
|---|---|---|---|---|
| 1 | male, young adult, moderate pitch, american accent | 42 | 116 Hz | brightest and most lively (widest pitch swing) |
| 2 | male, teenager, moderate pitch, american accent | 13 | 101 Hz | youngest sounding |
| 3 | male, young adult, moderate pitch, american accent | 21 | 93 Hz | warmer, a bit deeper |

All three transcribe word for word with Whisper (base.en). Rejected candidates: seed 11 high pitch (garbled), seed 1 (garbled), seeds 5 and 9 (too deep for the style), seeds 3 and 7 (close to take 1).
To re-voice: same instruct, seed, speed and settings with the new script text. Voice design picks a voice from the seed, so a longer script may shift slightly; render a short test first.

## Full scripts (rendered Nov 24 in take 1, the recommended pick)
Folders moon_shadow, picnic_party, sunrise_rush, snow_globe, cannon_commute, rainbow_coat each hold voice.wav (48 kHz mono, -16 LUFS), words.json (Whisper small.en word timings, checked against the script) and script.txt.
Method: render_scripts.py uses the take's raw wav as the voice reference, so every script uses the same voice. Same speed 1.1, num_step 32, guidance 2.0, seed 42.
Lengths: moon_shadow 26.1 s, picnic_party 24.5 s, sunrise_rush 22.9 s, snow_globe 12.6 s, cannon_commute 7.8 s, rainbow_coat 8.8 s.
If Derek picks take 2 or 3, re-run with that take's wav (about 20 min on CPU).
