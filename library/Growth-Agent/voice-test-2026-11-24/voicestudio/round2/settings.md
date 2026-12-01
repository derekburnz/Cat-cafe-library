# Round 2: higher, faster designed voices (Nov 24 2026)
Derek rejected round 1 (93 to 116 Hz, too deep). Target from trend measurements: about 157 Hz (ElevenLabs Alex) to 181-203 Hz (reels), about 257 wpm.
OmniVoice Voice design, speed 1.2, num_step 32, guidance 2.0, language English. OmniVoice male voices top out near 130 Hz, so B and C get +3 semitones with formant-preserving rubberband (ffmpeg rubberband=pitch=1.189:formant=preserved).
| Take | Instruct | Seed | Pitch shift | Median pitch |
|---|---|---|---|---|
| A | male, teenager, high pitch, american accent | 8 | none | 129 Hz |
| B | male, teenager, high pitch, american accent | 8 | +3 st | 156 Hz |
| C | male, young adult, high pitch, american accent | 23 | +3 st | 152 Hz |
Length 8.6 s (about 237 wpm). All 48 kHz mono, -16 LUFS. Seeds 15, 31 and 50 came out garbled; seed 4 was too deep.
